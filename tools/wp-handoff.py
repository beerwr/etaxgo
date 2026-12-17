#!/usr/bin/env python3
"""Thrive / WordPress handoff generator for any eTaxGo page.

Reads website/pages/<page>/{th,en}.html and writes website/pages/<page>/wp/
{style.css, script.js, th/index.html, en/index.html}. Settings per page live in
tools/wp-pages.json. Never hand-edit the wp/ files: change the page, re-run this.

    python3 tools/wp-handoff.py <page-folder>        e.g. etaxgo-home
    python3 tools/wp-handoff.py --all

Rules: docs/guides/wordpress-handoff.md. Ported from empeo's per-page wp.py scripts
(the reference copy is tools/_wp-reference-empeo-freeplan.py); what it does:
- ONE wrapper (`wrapper`, e.g. .eh-page) with lang="th|en"; every selector scoped under it.
- :root / body -> wrapper; html rules dropped; body overflow-x:hidden -> overflow-x:clip on the wrapper.
- The <body> classes (e.g. `site pg-home`) go on the wrapper, and a selector that starts with one of them
  is scoped as a compound (`.site .hero` -> `<wrapper>.site .hero`), so page-scoped rules still match.
- `.js X` (the standalone page puts .js on <html>) -> `<wrapper>.js X`; script.js adds .js to the wrapper.
- No @font-face: font-family follows font-weight (400 gofive-text, 500 gofive-medium, 600/700/800 gofive-bold),
  unless the rule names a family other than Gofive: that one is kept.
  Weight tokens (var(--fw-semibold) etc.) resolve to their number first.
- !important on typography + margin/padding; layout/visual stay plain.
- Keyframes are namespaced `<prefix>-`.
- Elements listed in `strip` (loader, navbar, footer…) are removed from markup and CSS.
- script.js runs every inline <script> (except the `.js` one-liner and loader scripts) once, scoped to
  the wrapper (`document.querySelector*` -> `page.querySelector*`), and never inside the Thrive editor.
- Asset paths stay relative for local preview; deploy swaps them for WordPress upload URLs.

wp-pages.json entry:
  "etaxgo-home": { "wrapper": ".eh-page", "prefix": "eh", "langs": ["th", "en"],
                   "strip": ["#loader", "nav.site-nav", "footer.site-footer"] }
"""
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.abspath(os.path.join(TOOLS, '..', 'website', 'pages'))
FAM = {'400': 'gofive-text', '500': 'gofive-medium', '600': 'gofive-bold', '700': 'gofive-bold', '800': 'gofive-bold'}
IMPORTANT = ('color', 'font-family', 'font-size', 'font-weight', 'line-height', 'text-align', 'text-decoration',
             'margin', 'margin-top', 'margin-right', 'margin-bottom', 'margin-left',
             'padding', 'padding-top', 'padding-right', 'padding-bottom', 'padding-left',
             'margin-block', 'margin-inline', 'padding-block', 'padding-inline', 'font')  # logical + shorthand keep the source cascade under the reset


FW_TOKENS = {'var(--fw-regular)': '400', 'var(--fw-medium)': '500', 'var(--fw-semibold)': '600', 'var(--fw-bold)': '700',
             'normal': '400', 'bold': '700'}  # tokens.css weight tokens, so var() weights get the right Thrive family


def fam(w):
  w = FW_TOKENS.get(str(w).strip(), str(w).strip())
  return f"{FAM.get(w, 'gofive-text')}, 'Sarabun', sans-serif"


def parse(css):
  out, i, n = [], 0, len(css)
  while i < n:
    j = css.find('{', i)
    if j < 0: break
    pre = css[i:j].strip()
    depth, k = 1, j + 1
    while depth and k < n:
      depth += {'{': 1, '}': -1}.get(css[k], 0); k += 1
    body = css[j + 1:k - 1]
    out.append(('at', pre, parse(body)) if pre.startswith(('@media', '@supports')) else ('rule', pre, body))
    i = k
  return out


def split_top(s, ch):
  parts, depth, cur = [], 0, ''
  for c in s:
    depth += {'(': 1, ')': -1}.get(c, 0)
    if c == ch and depth == 0: parts.append(cur); cur = ''
    else: cur += c
  parts.append(cur)
  return [p.strip() for p in parts if p.strip()]


class Gen:
  def __init__(self, page, cfg):
    self.page, self.cfg = page, cfg
    self.W = cfg['wrapper']
    self.P = cfg['prefix']
    self.strip = cfg.get('strip', [])
    self.keyframes = []
    self.body_cls = []

  # ── CSS ──
  def stripped_selector(self, s):
    for sel in self.strip:
      tag, _, rest = sel.partition('.') if not sel.startswith(('#', '.')) else ('', '', sel)
      token = ('.' + rest) if tag and rest else (sel if not tag else None)
      if token and re.search(re.escape(token) + r'(?![\w-])', s): return True
      if tag and not rest and re.search(rf'(^|[\s>+~]){tag}(?![\w-])', s): return True
    return False

  def scope(self, sel):
    W, out = self.W, []
    for s in split_top(sel, ','):
      if self.stripped_selector(s): continue
      if s == 'html' or s.startswith('html'): continue
      if s.startswith('.js '): out.append(f'{W}.js {s[4:]}'); continue
      if s.startswith(':root'): out.append(W + s[len(':root'):]); continue
      if s == 'body': out.append(W); continue
      if s.startswith('body '): out.append(f'{W} {s[5:]}'); continue
      m = self.body_re.match(s) if self.body_cls else None
      if m: out.append(f'{W}{m.group(1)}{m.group(2)}'); continue
      out.append(f'{W} {s}')
    return ', '.join(out)

  def decls(self, body, sel):
    out, weight, own = [], None, False
    for d in split_top(body, ';'):
      if ':' not in d: continue
      p, v = d.split(':', 1); p, v = p.strip(), v.strip()
      imp = v.endswith('!important'); v = v.replace('!important', '').strip()
      if p == 'font-family' and ('var(--font' in v or 'Gofive' in v): continue
      if p == 'overflow-x' and v == 'hidden' and sel == self.W: v = 'clip'
      if p == 'font-family' and v != 'inherit': own = True  # the rule names its own family: keep it
      if p == 'font-weight': weight = v
      if p in ('animation', 'animation-name'):
        for k in self.keyframes: v = re.sub(rf'(?<![\w-]){k}(?![\w-])', f'{self.P}-{k}', v)
      out.append(f'{p}:{v}' + (' !important' if (imp or p in IMPORTANT) else ''))
    if weight and not own: out.append(f'font-family:{fam(weight)} !important')
    return '; '.join(out)

  def emit(self, nodes, ind=''):
    out = []
    for kind, pre, body in nodes:
      if kind == 'at':
        inner = self.emit(body, ind + '  ')
        if inner.strip(): out.append(f'{ind}{pre} {{\n{inner}\n{ind}}}')
      elif pre.startswith('@font-face'):
        continue
      elif pre.startswith('@property'):   # registered custom properties are global: keep as written
        out.append(f'{ind}{pre} {{{body}}}')
      elif pre.startswith('@keyframes'):
        name = pre.split()[1]
        if name in self.keyframes: out.append(f'{ind}@keyframes {self.P}-{name} {{{body}}}')
      else:
        sel = self.scope(pre)
        if sel: out.append(f'{ind}{sel} {{ {self.decls(body, sel)} }}')
    return '\n'.join(out)

  def head(self):
    W = self.W
    return f'''/* ══════════════════════════════════════════════════════════════════════
   {self.page} — Thrive / WordPress handoff
   Generated by tools/wp-handoff.py from website/pages/{self.page}/. Regenerate rather than hand-editing.
   One {W} wrapper scopes every selector; @font-face, :root, html/body and stripped
   elements ({', '.join(self.strip) or 'none'}) are intentionally absent.
   ══════════════════════════════════════════════════════════════════════ */

/* ── RESET (theme-proof) ── */
{W}, {W} *, {W} *::before, {W} *::after {{ box-sizing: border-box !important; }}  /* !important: Thrive's thrive_flat.css sets .thrv_wrapper div {{ box-sizing: content-box }} */
{W} p, {W} h1, {W} h2, {W} h3, {W} h4, {W} h5, {W} h6, {W} span, {W} ul, {W} li, {W} a, {W} figure {{
  margin: 0 !important; padding: 0 !important; text-shadow: none !important; line-height: inherit !important; letter-spacing: inherit;
}}
{W} ul {{ list-style: none !important; }}
{W} h1, {W} h2, {W} h3, {W} h4, {W} p, {W} span, {W} li, {W} a, {W} button {{ text-transform: none; }}
{W} span, {W} strong {{ color: inherit; }}
{W} a {{ color: inherit !important; text-decoration: none !important; }}
{W} button {{ font: inherit !important; cursor: pointer; border: none; background: none; padding: 0 !important; margin: 0 !important; color: inherit !important; }}
{W} img, {W} video {{ max-width: 100%; border: 0; }}
{W} {{ font-family: {fam('400')} !important; line-height: normal !important; text-align: left; }}
{W} b, {W} strong {{ font-family: {fam('700')} !important; font-weight: 700 !important; }}

'''

  # ── Markup ──
  def remove_element(self, html, sel):
    """Remove every element matching tag / #id / .class / tag.class, balancing nested same-name tags."""
    if sel.startswith('#'): tag, attr = r'[a-z0-9]+', rf'id="{re.escape(sel[1:])}"'
    elif sel.startswith('.'): tag, attr = r'[a-z0-9]+', rf'class="(?:[^"]*\s)?{re.escape(sel[1:])}(?:\s[^"]*)?"'
    elif '.' in sel:
      t, c = sel.split('.', 1); tag, attr = t, rf'class="(?:[^"]*\s)?{re.escape(c)}(?:\s[^"]*)?"'
    else: tag, attr = sel, ''
    pat = re.compile(rf'<({tag})\b[^>]*{attr}[^>]*>' if attr else rf'<({tag})\b[^>]*>', re.I)
    while True:
      m = pat.search(html)
      if not m: return html
      name = m.group(1)
      tok = re.compile(rf'<(/?){name}\b[^>]*>', re.I)
      depth, k = 0, m.start()
      for t in tok.finditer(html, m.start()):
        depth += -1 if t.group(1) else 1
        if depth == 0: k = t.end(); break
      else:
        raise SystemExit(f'unbalanced <{name}> for strip selector {sel}')
      html = html[:m.start()] + html[k:].lstrip('\n')

  def fragment(self, src, lang):
    body = src[src.index('<body') :]
    body = body[body.index('>') + 1: body.index('</body>')]
    body = re.sub(r'<script\b.*?</script>|<style\b.*?</style>|<noscript\b.*?</noscript>', '', body, flags=re.S)
    for sel in self.strip: body = self.remove_element(body, sel)
    body = re.sub(r'<!--.*?-->\s*', '', body, flags=re.S)
    body = body.replace('../../asset/', '../../../../asset/')
    body = re.sub(r'\n{3,}', '\n\n', body).strip()
    return (f'<!-- {self.page} ({lang.upper()}) — Thrive custom-code fragment. Generated by tools/wp-handoff.py; regenerate rather than hand-editing.\n'
            '     Needs wp/style.css + wp/script.js. Asset paths are relative for local preview - swap for absolute WordPress URLs at deploy. -->\n'
            f'<div class="{" ".join([self.W.lstrip(".")] + self.body_cls)}" lang="{lang}">\n{body}\n</div>\n')

  # ── JS ──
  def script(self, src):
    blocks = [x.strip() for x in re.findall(r'<script>(.*?)</script>', src, re.S)]
    keep = [b for b in blocks if b and "documentElement.classList.add('js')" not in b and 'LOADER' not in b and "getElementById('loader')" not in b]
    keep = [re.sub(r'\bdocument\.(querySelectorAll|querySelector|getElementById)\(', r'page.\1(', b) for b in keep]
    keep = [b.replace('page.getElementById(', 'page.querySelector(\'#\' + ') for b in keep]
    W, P = self.W, self.P
    return (f"/* {self.page} — Thrive / WordPress handoff. Generated by tools/wp-handoff.py; regenerate rather than hand-editing. */\n"
            "(function () {\n"
            f"  function {P}Init() {{\n"
            f"    var page = document.querySelector('{W}');\n"
            f"    if (!page || page.dataset.{P}Init) return;\n"
            "    if (document.body && document.body.classList.contains('tve_editor_page')) return;  /* never run inside the Thrive Architect editor */\n"
            f"    page.dataset.{P}Init = '1';\n    page.classList.add('js');\n\n"
            + '\n\n'.join(keep) +
            f"\n  }}\n  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', {P}Init); else {P}Init();\n}})();\n")

  def run(self):
    pdir = os.path.join(PAGES, self.page)
    langs = [l for l in self.cfg.get('langs', ['th', 'en']) if os.path.exists(os.path.join(pdir, f'{l}.html'))]
    if not langs: raise SystemExit(f'{self.page}: no th.html / en.html')
    srcs = {l: open(os.path.join(pdir, f'{l}.html'), encoding='utf-8').read() for l in langs}
    base = srcs[langs[0]]
    m = re.search(r'<body\b[^>]*\bclass="([^"]*)"', base)
    self.body_cls = m.group(1).split() if m else []
    alt = '|'.join(re.escape(c) for c in self.body_cls) or '(?!)'
    self.body_re = re.compile(rf'^((?:\.(?:{alt})(?![\w-]))+)(.*)$', re.S)
    css = re.sub(r'/\*.*?\*/', '', '\n'.join(re.findall(r'<style>(.*?)</style>', base, re.S)), flags=re.S)
    # style.css sits in wp/, one level below the page: ../../asset/ -> ../../../asset/ (local preview; deploy swaps for WP URLs)
    css = re.sub(r'(url\(\s*[\'"]?)\.\./\.\./asset/', r'\1../../../asset/', css)
    self.keyframes = [k for k in re.findall(r'@keyframes\s+([\w-]+)', css) if 'loader' not in k]
    out = os.path.join(pdir, 'wp')
    os.makedirs(out, exist_ok=True)
    style = self.emit(parse(css))
    # an html:not(.js) rule is dropped with its selector, so the @keyframes only it used goes too
    script = self.script(base)
    for k in list(self.keyframes):
      n = f'{self.P}-{k}'
      if len(re.findall(rf'(?<![\w-]){re.escape(n)}(?![\w-])', style + script)) == 1:
        style = re.sub(rf'^[ ]*@keyframes {re.escape(n)} \{{.*?\}}\}}\n?', '', style, flags=re.S | re.M)
        self.keyframes.remove(k)
    open(os.path.join(out, 'style.css'), 'w', encoding='utf-8').write(self.head() + style + '\n')
    open(os.path.join(out, 'script.js'), 'w', encoding='utf-8').write(script)
    for l, src in srcs.items():
      os.makedirs(os.path.join(out, l), exist_ok=True)
      open(os.path.join(out, l, 'index.html'), 'w', encoding='utf-8').write(self.fragment(src, l))
    print(f'{self.page}: wp ok ({", ".join(langs)}), {len(self.keyframes)} keyframes')


def main():
  cfg = json.load(open(os.path.join(TOOLS, 'wp-pages.json'), encoding='utf-8'))
  cfg = {k: v for k, v in cfg.items() if not k.startswith('_')}
  args = sys.argv[1:]
  if not args: sys.exit(__doc__)
  for page in (cfg if args == ['--all'] else args):
    if page not in cfg: sys.exit(f'{page}: add it to tools/wp-pages.json first')
    Gen(page, cfg[page]).run()


if __name__ == '__main__':
  main()
