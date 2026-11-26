"""Thrive / WordPress handoff for the empeo Free Plan page (/highlight/free-plan/, WordPress page 40864).

Reads website/pages/empeo-freeplan/th.html and writes website/pages/empeo-freeplan/wp/{style.css, script.js, th/index.html}.
Run:  python3 tools/empeo-freeplan/wp.py
Never hand-edit the wp/ files.

TH only for now: the live site has no EN Free Plan page (/en/highlight/free-plan/ redirects to TH) and en.html has not
been ported from the current th.html. wp/en/index.html is the old July 2026 build and does NOT match this style.css;
port en.html first, then extend this script to EN (the Career Path wp.py shows the TH/EN pattern).

Conventions (docs/guides/wordpress-handoff.md), same as the Career Path handoff:
- ONE wrapper, .fp-page, with lang="th"; every selector scoped under it.
- :root / body -> .fp-page; html rules dropped; body's overflow-x:hidden becomes overflow-x:clip on the wrapper
  (hidden would make a scroll container and stop the comparison table's sticky header).
- The standalone page puts .js on <html>; here script.js puts it on the wrapper, so `.js X` -> `.fp-page.js X`.
- No @font-face: font-family is driven by font-weight (400 gofive-text, 500 gofive-medium, 600/700 gofive-bold).
- !important on typography + margin/padding; layout/visual stay plain.
- Keyframes namespaced fp-; the Gon loader (markup, CSS, JS) is stripped, so the hero video starts at once.
- The footer (markup and .fp-footer CSS) is stripped: page 40864 is a Thrive landing page whose footer symbol 21106
  already shows the same copyright line, so keeping ours would print it twice.
- The script never runs inside the Thrive Architect editor (body.tve_editor_page): a save there would store the
  script-built DOM (classes, data-fp-init) in the page.
- Asset paths stay relative for local preview; deploy swaps them for WordPress upload URLs (see docs/pages/empeo-freeplan.md).
"""
import os, re

S = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.abspath(os.path.join(S, '..', '..', 'website', 'pages', 'empeo-freeplan'))
OUT = os.path.join(PAGE, 'wp')
W = '.fp-page'
FAM = {'400': 'gofive-text', '500': 'gofive-medium', '600': 'gofive-bold', '700': 'gofive-bold'}
IMPORTANT = ('color', 'font-family', 'font-size', 'font-weight', 'line-height', 'text-align', 'text-decoration',
             'margin', 'margin-top', 'margin-right', 'margin-bottom', 'margin-left',
             'padding', 'padding-top', 'padding-right', 'padding-bottom', 'padding-left')
KEYFRAMES = []


def fam(w):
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


def scope(sel):
  out = []
  for s in split_top(sel, ','):
    if '#loader' in s or '.fp-footer' in s: continue
    if s == 'html' or s.startswith('html'): continue
    if s.startswith('.js '): out.append(f'{W}.js {s[4:]}'); continue
    if s.startswith(':root'): out.append(W + s[len(':root'):]); continue
    if s == 'body': out.append(W); continue
    if s.startswith('*'): out.append(f'{W} {s}'); continue
    out.append(f'{W} {s}')
  return ', '.join(out)


def decls(body, sel):
  out, weight = [], None
  for d in split_top(body, ';'):
    if ':' not in d: continue
    p, v = d.split(':', 1); p, v = p.strip(), v.strip()
    imp = v.endswith('!important'); v = v.replace('!important', '').strip()
    if p == 'font-family' and 'var(--font)' in v: continue
    if p == 'overflow-x' and v == 'hidden' and sel == W: v = 'clip'
    if p == 'font-weight': weight = v
    if p in ('animation', 'animation-name'):
      for k in KEYFRAMES: v = re.sub(rf'(?<![\w-]){k}(?![\w-])', f'fp-{k}', v)
    out.append(f'{p}:{v}' + (' !important' if (imp or p in IMPORTANT) else ''))
  if weight: out.append(f'font-family:{fam(weight)} !important')
  return '; '.join(out)


def emit(nodes, ind=''):
  out = []
  for kind, pre, body in nodes:
    if kind == 'at':
      inner = emit(body, ind + '  ')
      if inner.strip(): out.append(f'{ind}{pre} {{\n{inner}\n{ind}}}')
    elif pre.startswith('@font-face'):
      continue
    elif pre.startswith('@keyframes'):
      name = pre.split()[1]
      if name in KEYFRAMES: out.append(f'{ind}@keyframes fp-{name} {{{body}}}')
    else:
      sel = scope(pre)
      if sel: out.append(f'{ind}{sel} {{ {decls(body, sel)} }}')
  return '\n'.join(out)


HEAD = f'''/* ══════════════════════════════════════════════════════════════════════
   empeo Free Plan — Thrive / WordPress handoff
   Generated by tools/empeo-freeplan/wp.py from pages/empeo-freeplan/th.html.
   Regenerate rather than hand-editing. One {W} wrapper scopes every selector;
   @font-face, :root, html/body, #loader and the footer are intentionally absent (Thrive footer symbol 21106 is used).
   ══════════════════════════════════════════════════════════════════════ */

/* ── RESET (theme-proof) ── */
{W}, {W} *, {W} *::before, {W} *::after {{ box-sizing: border-box !important; }}  /* !important: Thrive's thrive_flat.css sets .thrv_wrapper div {{ box-sizing: content-box }} */
{W} p, {W} h1, {W} h2, {W} h3, {W} h4, {W} h5, {W} h6, {W} span, {W} ul, {W} li, {W} a, {W} figure {{
  margin: 0 !important; padding: 0 !important; text-shadow: none !important; line-height: inherit !important; letter-spacing: normal;
}}
{W} ul {{ list-style: none !important; }}
{W} h1, {W} h2, {W} h3, {W} h4, {W} p, {W} span, {W} li, {W} a, {W} button {{ text-transform: none; }}
{W} span, {W} strong {{ color: inherit; }}
{W} a {{ color: inherit !important; text-decoration: none !important; }}
{W} img, {W} video {{ max-width: 100%; border: 0; }}
{W} {{ font-family: {fam('400')} !important; line-height: normal !important; text-align: left; }}
{W} b, {W} strong {{ font-family: {fam('700')} !important; font-weight: 700 !important; }}
/* generic class names a theme may also style: clear the visual props the page does not set itself */
{W} .wrap {{ float: none; }}

'''


def main():
  th = open(os.path.join(PAGE, 'th.html'), encoding='utf-8').read()
  styles = re.findall(r'<style>(.*?)</style>', th, re.S)
  css = re.sub(r'/\*.*?\*/', '', '\n'.join(styles), flags=re.S)
  assert not re.search(r'url\(\s*[\'"]?\.\./\.\./asset/', css), 'page CSS references assets: rewrite their paths here'
  KEYFRAMES[:] = [k for k in re.findall(r'@keyframes\s+([\w-]+)', css) if k != 'loader-bounce']
  os.makedirs(os.path.join(OUT, 'th'), exist_ok=True)
  open(os.path.join(OUT, 'style.css'), 'w', encoding='utf-8').write(HEAD + emit(parse(css)) + '\n')

  scripts = [x.strip() for x in re.findall(r'<script>(.*?)</script>', th, re.S)]
  assert len(scripts) == 4 and scripts[0] == "document.documentElement.classList.add('js')" and '/* ── LOADER ── */' in scripts[1], 'unexpected <script> layout'
  reveal, marquee = scripts[2], scripts[3]
  assert '/* ── SCROLL REVEAL ── */' in reveal and '/* ── LOGO MARQUEE' in marquee, 'unexpected <script> order'
  reveal = reveal.replace("document.querySelectorAll('.rv')", "page.querySelectorAll('.rv')")
  marquee = marquee.replace("document.querySelector('.logo-track')", "page.querySelector('.logo-track')")
  assert 'page.querySelectorAll' in reveal and 'page.querySelector(' in marquee
  open(os.path.join(OUT, 'script.js'), 'w', encoding='utf-8').write(
    "/* empeo Free Plan — Thrive / WordPress handoff. Generated by tools/empeo-freeplan/wp.py; regenerate rather than hand-editing.\n"
    "   No loader (Thrive loads the page itself), so the hero video starts at once. */\n"
    "(function () {\n  function fpInit() {\n    var page = document.querySelector('.fp-page');\n    if (!page || page.dataset.fpInit) return;\n"
    "    if (document.body && document.body.classList.contains('tve_editor_page')) return;  /* never run inside the Thrive Architect editor: it would save the script-built DOM into the page */\n"
    "    page.dataset.fpInit = '1';\n    page.classList.add('js');\n"
    "    var v = page.querySelector('#heroVid');\n    if (v) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }\n\n"
    + reveal + '\n\n' + marquee +
    "\n  }\n  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fpInit); else fpInit();\n})();\n")

  body = th[th.index('<body>') + len('<body>'):th.index('</body>')]
  body = re.sub(r'<script>.*?</script>|<style>.*?</style>', '', body, flags=re.S)
  body = re.sub(r'<div id="loader">.*?</div>\s*', '', body, flags=re.S)
  body, n = re.subn(r'<footer class="fp-footer">.*?</footer>\s*', '', body, flags=re.S)
  assert n == 1, 'footer not found'
  body = re.sub(r'<!--.*?-->\s*', '', body, flags=re.S)
  body = body.replace('../../asset/', '../../../../asset/')
  body = re.sub(r'\n{3,}', '\n\n', body).strip()
  frag = ('<!-- empeo Free Plan (TH) — Thrive custom-code fragment. Generated by tools/empeo-freeplan/wp.py; regenerate rather than hand-editing.\n'
          '     Needs wp/style.css + wp/script.js. Asset paths are relative for local preview - swap for absolute WordPress URLs at deploy. -->\n'
          f'<div class="fp-page" lang="th">\n{body}\n</div>\n')
  open(os.path.join(OUT, 'th', 'index.html'), 'w', encoding='utf-8').write(frag)
  print('wp ok (TH only),', len(KEYFRAMES), 'keyframes')


if __name__ == '__main__':
  main()
