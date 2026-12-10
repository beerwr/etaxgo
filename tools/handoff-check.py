#!/usr/bin/env python3
"""Handoff check — runs the docs/guides/handoff-review.md checks on one page.

Usage:
    python3 tools/handoff-check.py <page-folder> [--lang th|en|all] [--no-browser]
                                               [--widths 1440,1024,768,375,320]

    <page-folder> is the folder name under website/pages/,
    e.g. etaxgo-404

Static checks (read the HTML/CSS):
    CSS brace balance, <div> balance per <section>/<figure>, Figma URLs,
    .png/.jpg references, missing local files, <img> alt/width/height,
    one <h1> + no skipped heading levels, debug leftovers, unused keyframes,
    unused CSS classes, reduced-motion path, TH/EN <style> parity,
    Thai text left in en.html, unused files in the page's asset folder.

CLAUDE.md ↔ library (page-independent):
    every story CLAUDE.md names (a `data-id` in a table row, or a quoted
    title on a line about a story) exists in the Component Library, and
    every token in CLAUDE.md's Tokens block has the same value in the
    library's :root.

Browser checks (Playwright, headless Chromium, at each width):
    console errors, failed requests (404), sideways scroll,
    icon-only controls without a label, Thai line breaks (orphans and
    mid-word splits, measured with Range.getClientRects()).

Exit code 0 = no errors (warnings allowed), 1 = errors found.
It only reports — it never changes files or commits.
"""
import argparse
import functools
import http.server
import re
import subprocess
import sys
import threading
from urllib.parse import unquote
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "website"

COMMENT_CSS = re.compile(r"/\*.*?\*/", re.S)
COMMENT_HTML = re.compile(r"<!--.*?-->", re.S)


# ---------------------------------------------------------------- report ----
class Report:
    def __init__(self):
        self.sections = []  # (title, [(level, msg)])

    def section(self, title):
        self.sections.append((title, []))

    def add(self, level, msg):
        self.sections[-1][1].append((level, msg))

    def err(self, msg):
        self.add("error", msg)

    def warn(self, msg):
        self.add("warn", msg)

    def ok(self, msg):
        self.add("ok", msg)

    def counts(self):
        levels = [lvl for _, items in self.sections for lvl, _ in items]
        return levels.count("error"), levels.count("warn")

    def print(self):
        icon = {"error": "❌", "warn": "⚠️ ", "ok": "✅"}
        for title, items in self.sections:
            print(f"\n## {title}")
            for level, msg in items:
                print(f"  {icon[level]} {msg}")
        e, w = self.counts()
        print(f"\n{'=' * 60}\nResult: {e} error(s), {w} warning(s)")


# ------------------------------------------------------------ helpers -------
def style_blocks(html):
    return re.findall(r"<style[^>]*>(.*?)</style>", html, re.S)


def script_blocks(html):
    return re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S)


def body_markup(html):
    """HTML without <style>, <script> and comments."""
    h = re.sub(r"<style[^>]*>.*?</style>", "", html, flags=re.S)
    h = re.sub(r"<script[^>]*>.*?</script>", "", h, flags=re.S)
    return COMMENT_HTML.sub("", h)


# ------------------------------------------------------- static checks ------
def check_structure(r, name, html):
    r.section(f"{name} · structure")
    for i, css in enumerate(style_blocks(html), 1):
        c = COMMENT_CSS.sub("", css)
        o, cl = c.count("{"), c.count("}")
        (r.ok if o == cl else r.err)(f"<style> #{i}: {{ {o} vs }} {cl}")

    markup = body_markup(html)
    bad = 0
    for tag in ("section", "figure"):
        for m in re.finditer(rf"<{tag}\b[^>]*>(.*?)</{tag}>", markup, re.S):
            inner = m.group(1)
            o, c = len(re.findall(r"<div\b", inner)), inner.count("</div>")
            if o != c:
                bad += 1
                head = re.search(r'(?:id|class)="([^"]+)"', m.group(0))
                r.err(f"<{tag} {head.group(1) if head else ''}>: <div {o} vs </div> {c}")
    o, c = len(re.findall(r"<div\b", markup)), markup.count("</div>")
    (r.ok if o == c else r.err)(f"whole page: <div {o} vs </div> {c}")
    if not bad:
        r.ok("every <section>/<figure> is div-balanced")


def check_refs(r, name, html, page_dir):
    r.section(f"{name} · references")
    if "figma-alpha-api" in html:
        r.err("Figma asset URL found (expires in ~7 days)")
    else:
        r.ok("no Figma URLs")

    scan = body_markup(html) + "".join(style_blocks(html))
    raster = sorted({m for m in re.findall(r"[\w./-]+\.(?:png|jpe?g)\b", scan) if "favicon" not in m})
    if raster:
        r.err(f".png/.jpg references: {', '.join(raster[:8])}")
    else:
        r.ok("no .png/.jpg references (favicon excepted)")

    refs = set(re.findall(r"""(?:src|href|poster|data-src)=["']([^"'#?]+)""", html))
    for m in re.findall(r"""srcset=["']([^"']+)""", html):
        refs.update(part.strip().split(" ")[0] for part in m.split(","))
    refs.update(re.findall(r"""url\(\s*['"]?([^'")]+)""", html))
    local = [ref for ref in refs if ref and not re.match(r"^(https?:|//|mailto:|tel:|data:|javascript:|#)", ref)]
    missing = sorted(ref for ref in local if not (page_dir / unquote(ref)).resolve().exists())
    for m in missing:
        r.err(f"missing file: {m}")
    if not missing:
        r.ok(f"all {len(local)} local references resolve")


def check_a11y_static(r, name, html):
    r.section(f"{name} · accessibility (static)")
    markup = body_markup(html)
    imgs = re.findall(r"<img\b[^>]*>", markup)
    no_alt = [i for i in imgs if not re.search(r"\balt=", i)]
    no_dim = [i for i in imgs if not (re.search(r"\bwidth=", i) and re.search(r"\bheight=", i))]
    for i in no_alt:
        r.err(f"<img> without alt: {i[:110]}")
    if no_dim:
        names = []
        for i in no_dim:
            src = re.search(r'src="([^"]+)"', i)
            names.append(unquote(src.group(1)).rsplit("/", 1)[-1] if src else i[:40])
        r.warn(f"{len(no_dim)} <img> without width/height: {', '.join(names[:12])}"
               + (" …" if len(names) > 12 else ""))
    if not no_alt and not no_dim:
        r.ok(f"{len(imgs)} <img>: all have alt + width/height")

    heads = [int(h) for h in re.findall(r"<h([1-6])\b", markup)]
    h1 = heads.count(1)
    (r.ok if h1 == 1 else r.err)(f"<h1> count: {h1}")
    skips = [(a, b) for a, b in zip(heads, heads[1:]) if b > a + 1]
    if skips:
        r.err(f"skipped heading levels: {', '.join(f'h{a}→h{b}' for a, b in skips[:6])}")
    else:
        r.ok("no skipped heading levels")


def css_class_names(css):
    names = set()
    for sel in re.findall(r"([^{}]+)\{", css):
        if sel.strip().startswith("@"):
            continue
        sel = re.sub(r"\[[^\]]*\]", "", sel)
        names.update(re.findall(r"\.(-?[A-Za-z_][\w-]*)", sel))
    return names


def check_css(r, name, html):
    r.section(f"{name} · CSS / JS hygiene")
    css = COMMENT_CSS.sub("", "".join(style_blocks(html)))
    js = "\n".join(script_blocks(html))
    markup = body_markup(html)

    defined = set(re.findall(r"@keyframes\s+([\w-]+)", css))
    used = set()
    for decl in re.findall(r"animation(?:-name)?\s*:\s*([^;}]+)", css + js):
        used.update(re.findall(r"[A-Za-z_][\w-]*", decl))
    unused_kf = sorted(defined - used)
    named = set(re.findall(r"animation-name\s*:\s*([A-Za-z_][\w-]*)", css))
    missing_kf = sorted(n for n in named if n not in defined and n not in ("none", "inherit", "initial"))
    if unused_kf:
        r.warn(f"unused @keyframes: {', '.join(unused_kf)}")
    if missing_kf:
        r.err(f"animation-name without @keyframes: {', '.join(missing_kf)}")
    if not unused_kf and not missing_kf:
        r.ok(f"{len(defined)} @keyframes, all used")

    if (defined or "transition" in css) and "prefers-reduced-motion" not in css + js:
        r.err("animations/transitions but no prefers-reduced-motion path")
    elif defined or "transition" in css:
        r.ok("has a prefers-reduced-motion path")

    in_markup = set()
    for attr in re.findall(r'class="([^"]*)"', markup):
        in_markup.update(attr.split())
    unused = sorted(c for c in css_class_names(css)
                    if c not in in_markup and not re.search(rf"(?<![\w-]){re.escape(c)}(?![\w-])", js))
    if unused:
        more = " …" if len(unused) > 25 else ""
        r.warn(f"{len(unused)} CSS class(es) not found in markup or JS: {', '.join(unused[:25])}{more}")
    else:
        r.ok("every CSS class is used")

    leftovers = []
    if re.search(r"console\.log\(", js):
        leftovers.append("console.log")
    if re.search(r"outline\s*:\s*\d+px\s+solid\s+red", css):
        leftovers.append("outline: red")
    # TODO(dev): is a hand-off note for the WordPress developer, not a leftover (handoff-review.md, section 3)
    if re.search(r"\b(TODO(?!\(dev\):)|FIXME)\b", markup + js):
        leftovers.append("TODO/FIXME")
    if leftovers:
        r.warn(f"debug leftovers: {', '.join(leftovers)}")
    else:
        r.ok("no console.log / red outlines / TODO")
    important = css.count("!important")
    if important:
        r.warn(f"{important} × !important in a standalone page (only Thrive wp/ should need it)")


def check_parity(r, th, en):
    r.section("TH / EN parity")
    if style_blocks(th) == style_blocks(en):
        r.ok("<style> blocks are byte-identical")
    else:
        r.err("<style> blocks differ between th.html and en.html")
    text = re.sub(r"<[^>]+>", " ", body_markup(en))
    thai = re.findall(r"\S*[฀-๿]\S*", text)
    attrs = re.findall(r'(?:alt|aria-label|title|content|placeholder)="([^"]*[฀-๿][^"]*)"', en)
    if thai or attrs:
        r.err(f"Thai text left in en.html: {', '.join((thai + attrs)[:10])}")
    else:
        r.ok("no Thai text in en.html (comments excluded)")


def check_assets(r, page, pages_html):
    r.section("asset folder")
    folder = WEB / "asset" / f"{page}-page"
    if not folder.exists():
        r.warn(f"no asset folder at asset/{page}-page/")
        return
    corpus = "\n".join(pages_html)
    wp = WEB / "pages" / page / "wp"
    if wp.exists():
        corpus += "\n".join(p.read_text(errors="ignore") for p in wp.rglob("*") if p.is_file())
    unused = [f.name for f in sorted(folder.iterdir())
              if f.is_file() and not f.name.startswith(".") and f.name not in corpus]
    if unused:
        r.warn(f"{len(unused)} file(s) not referenced (ask the user before deleting): {', '.join(unused)}")
    else:
        r.ok(f"every file in asset/{page}-page/ is referenced")


# ------------------------------------------------------ browser checks ------
LINE_AUDIT_JS = r"""
() => {
  const seg = new Intl.Segmenter(document.documentElement.lang || 'th', {granularity: 'word'});
  const SEL = 'h1,h2,h3,h4,h5,h6,p,li,figcaption,blockquote,dt,dd,.eyebrow';
  const blocks = [...document.querySelectorAll(SEL)].filter(el =>
    !el.closest('[aria-hidden="true"]') && !el.querySelector(SEL) &&
    el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden');
  const desc = el => el.tagName.toLowerCase() + (el.classList[0] ? '.' + el.classList[0] : '');
  const out = [];
  for (const el of blocks) {
    const chars = [];   // {ch, rc, forced}; forced = first char after a visible <br>
    let forcedNext = false;
    const walk = node => {
      if (node.nodeType === 3) {
        const t = node.textContent;
        for (let i = 0; i < t.length; i++) {
          const rg = document.createRange(); rg.setStart(node, i); rg.setEnd(node, i + 1);
          chars.push({ch: t[i], rc: rg.getClientRects()[0], forced: forcedNext}); forcedNext = false;
        }
      } else if (node.nodeType === 1) {
        if (node.getAttribute('aria-hidden') === 'true') return;
        const d = getComputedStyle(node).display;
        if (d === 'none') return;
        if (node.tagName === 'BR') { forcedNext = true; return; }
        node.childNodes.forEach(walk);
      }
    };
    walk(el);

    const lines = []; let cur = null, prevTop = null;
    for (const c of chars) {
      if (!c.rc || (c.rc.width === 0 && /\s/.test(c.ch))) { if (cur) cur.text += c.ch; continue; }
      if (prevTop === null || c.rc.top > prevTop + c.rc.height * 0.5) {
        cur = {text: '', left: c.rc.left, right: c.rc.right, forced: c.forced || !lines.length};
        lines.push(cur); prevTop = c.rc.top;
      } else if (c.forced) cur.forced = true;
      cur.text += c.ch;
      if (c.rc.width > 0) { cur.left = Math.min(cur.left, c.rc.left); cur.right = Math.max(cur.right, c.rc.right); }
    }
    if (lines.length < 2) continue;

    const full = lines.map(l => l.text).join('');
    const bounds = new Set([0, full.length]);
    for (const s of seg.segment(full)) { bounds.add(s.index); bounds.add(s.index + s.segment.length); }
    let pos = 0;
    lines.forEach((l, i) => {
      if (i > 0 && !l.forced) {
        const prev = full[pos - 1] || ' ', next = full[pos] || ' ';
        if (!/[\s\-–—\/]/.test(prev) && !/\s/.test(next) && !bounds.has(pos))
          out.push({kind: 'split', el: desc(el), text: lines[i - 1].text.trim().slice(-14) + ' | ' + l.text.trim().slice(0, 14)});
      }
      pos += l.text.length;
    });

    const groups = [];
    lines.forEach(l => { if (l.forced || !groups.length) groups.push([]); groups[groups.length - 1].push(l); });
    for (const g of groups) {
      if (g.length < 2) continue;
      const w = g.map(l => l.right - l.left), max = Math.max(...w), last = g[g.length - 1];
      const words = [...seg.segment(last.text.trim())].filter(s => s.isWordLike).length;
      const ratio = w[w.length - 1] / max;
      if (words <= 1 || ratio < 0.3)
        out.push({kind: 'orphan', el: desc(el),
                  text: '…' + g[g.length - 2].text.trim().slice(-12) + ' / ' + last.text.trim(),
                  why: words <= 1 ? 'one word alone' : Math.round(ratio * 100) + '% of longest line'});
    }
  }
  return out;
}
"""

ICON_CONTROL_JS = r"""
() => [...document.querySelectorAll('button, a[href], [role="button"]')].filter(b =>
  b.getClientRects().length && !b.closest('[aria-hidden="true"]') && !b.innerText.trim() &&
  !b.getAttribute('aria-label') && !b.getAttribute('aria-labelledby') && !b.getAttribute('title') &&
  !b.querySelector('img[alt]:not([alt=""]), svg[aria-label], title')
).map(b => b.outerHTML.slice(0, 100))
"""

PREPARE_JS = r"""
async () => {
  const l = document.getElementById('loader'); if (l) l.style.display = 'none';
  document.body.classList.add('is-ready');
  for (let y = 0; y < document.body.scrollHeight; y += innerHeight * 0.8) {
    scrollTo(0, y); await new Promise(r => setTimeout(r, 120));
  }
  scrollTo(0, 0);
}
"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def browser_checks(r, page, langs, widths):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        r.section("browser")
        r.warn("Playwright not installed — browser checks skipped "
               "(pip install playwright && python3 -m playwright install chromium)")
        return
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(WEB)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    origin = f"http://127.0.0.1:{srv.server_address[1]}"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for lang in langs:
                r.section(f"{lang}.html · browser")
                ctx = browser.new_context(viewport={"width": widths[0], "height": 900})
                pg = ctx.new_page()
                errors, failed = [], []
                pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
                pg.on("pageerror", lambda e: errors.append(str(e)))
                pg.on("response", lambda resp: resp.status >= 400 and failed.append(f"{resp.status} {resp.url}"))
                pg.on("requestfailed", lambda rq: failed.append(f"failed {rq.url}"))
                pg.goto(f"{origin}/pages/{page}/{lang}.html", wait_until="load")
                pg.evaluate(PREPARE_JS)
                try:
                    pg.wait_for_load_state("networkidle", timeout=8000)
                except Exception:
                    pass

                for e in sorted(set(errors)):
                    r.err(f"console: {e[:160]}")
                if not errors:
                    r.ok("no console errors")
                for f in sorted(set(failed)):
                    if origin in f:
                        r.err(f"request {f.replace(origin, '')}")
                    else:
                        r.warn(f"external request {f[:140]}")
                if not failed:
                    r.ok("no failed requests (404)")

                unlabeled = pg.evaluate(ICON_CONTROL_JS)
                for b in unlabeled:
                    r.err(f"control without a label: {b}")
                if not unlabeled:
                    r.ok("every icon-only control has a label")

                hits = defaultdict(list)   # (kind, el, text, why) -> [widths]
                overflow = []
                for w in widths:
                    pg.set_viewport_size({"width": w, "height": 900})
                    pg.wait_for_timeout(350)
                    sw = pg.evaluate("document.documentElement.scrollWidth")
                    if sw > w:
                        overflow.append(f"{w}px → scrollWidth {sw}")
                    for h in pg.evaluate(LINE_AUDIT_JS):
                        hits[(h["kind"], h["el"], h["text"], h.get("why", ""))].append(w)
                if overflow:
                    r.err(f"sideways scroll: {'; '.join(overflow)}")
                else:
                    r.ok(f"no sideways scroll at {', '.join(map(str, widths))}")

                orphans = [(k, v) for k, v in hits.items() if k[0] == "orphan"]
                splits = [(k, v) for k, v in hits.items() if k[0] == "split"]
                for (_, el, text, why), ws in orphans:
                    r.err(f"orphan @{','.join(map(str, ws))} {el}: {text}  ({why})")
                for (_, el, text, _), ws in splits:
                    r.warn(f"mid-word break? @{','.join(map(str, ws))} {el}: {text}")
                if not orphans:
                    r.ok("zero orphans")
                if not splits:
                    r.ok("no mid-word line breaks")
                ctx.close()
            browser.close()
    finally:
        srv.shutdown()


# ------------------------------------------------- CLAUDE.md ↔ library ----
LIBRARY = WEB / "pages" / "component-library" / "index.html"
# Quoted strings on a "story" line that are not story titles.
NOT_TITLES = {"Design rules & decisions", "Variant — …", "Cards & grids", "(retired)"}


def check_rule_map(r):
    """CLAUDE.md points at library stories and mirrors its tokens: both must still match."""
    import html as htmllib
    r.section("CLAUDE.md ↔ library")
    if not LIBRARY.exists():  # eTaxGo: the design system / library is not built yet
        r.warn("no Component Library yet (website/pages/component-library/index.html): story/token check skipped")
        return
    claude = (ROOT / "CLAUDE.md").read_text()
    lib = LIBRARY.read_text()
    heads = re.findall(r'<template class="story"(.*?)>', lib, re.S)
    ids = {m.group(1) for h in heads if (m := re.search(r'data-id="([^"]+)"', h))}
    titles = {htmllib.unescape(m.group(1)) for h in heads if (m := re.search(r'data-title="([^"]+)"', h))}

    # 1. Story references
    want_ids, want_titles = set(), set()
    for line in claude.splitlines():
        if line.startswith("|"):
            want_ids.update(i for i in re.findall(r"\(`([a-z0-9-]+)`\)", line) if i != "data-id")   # header row
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 2 and " · " in cells[1] and "`" not in cells[1]:
                want_titles.update(t.strip() for t in cells[1].split(" · "))   # e.g. Iconography · Mascot — Gon · Logos
        if re.search(r"\bstor(y|ies)\b", line):
            prose = re.sub(r"`[^`]*`", "", line)   # quotes inside code (e.g. class="story") are not titles
            want_titles.update(t for t in re.findall(r'"([^"]+)"', prose) if t not in NOT_TITLES)
    missing_ids = sorted(want_ids - ids)
    missing_titles = sorted(want_titles - titles)
    for i in missing_ids:
        r.err(f'CLAUDE.md names story id `{i}`, which is not in the library')
    for t in missing_titles:
        r.err(f'CLAUDE.md names story "{t}", which is not in the library (renamed? see docs/guides/library-history.md)')
    if not missing_ids and not missing_titles:
        r.ok(f"all {len(want_ids)} story ids and {len(want_titles)} story titles named in CLAUDE.md exist")

    # 2. Tokens: CLAUDE.md's Tokens css block vs every --token definition in the library
    block = re.search(r"## Tokens.*?```css\n(.*?)```", claude, re.S)
    if not block:
        r.err("CLAUDE.md has no ## Tokens css block to compare")
        return
    norm = lambda v: re.sub(r"\s+", "", v).lower()
    lib_vals = defaultdict(set)
    for name, val in re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;}\n]+)", COMMENT_CSS.sub("", lib)):
        lib_vals[name].add(norm(val))
    body = COMMENT_CSS.sub("", block.group(1))
    tokens = re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", body)
    bad = []
    for name, val in tokens:
        if name not in lib_vals:
            bad.append(f"{name} (not defined in the library)")
        elif norm(val) not in lib_vals[name]:
            bad.append(f"{name}: CLAUDE.md {val.strip()} vs library {' / '.join(sorted(lib_vals[name]))}")
    for b in bad:
        r.err(f"token mismatch: {b}")
    if not bad:
        r.ok(f"all {len(tokens)} tokens in CLAUDE.md match the library")


# ----------------------------------------------------------------- main -----
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", help="folder name under website/pages/")
    ap.add_argument("--lang", default="all", choices=["th", "en", "all"])
    ap.add_argument("--no-browser", action="store_true", help="static checks only")
    ap.add_argument("--widths", default="1440,1024,768,375,320")
    a = ap.parse_args()

    page_dir = WEB / "pages" / a.page
    if not page_dir.is_dir():
        sys.exit(f"No such page: website/pages/{a.page}")
    langs = [lang for lang in (["th", "en"] if a.lang == "all" else [a.lang]) if (page_dir / f"{lang}.html").exists()]
    if not langs:
        sys.exit("No th.html / en.html in that folder")
    widths = [int(w) for w in a.widths.split(",")]

    r = Report()
    print(f"Handoff check · {a.page} · {', '.join(lang + '.html' for lang in langs)}")
    html = {lang: (page_dir / f"{lang}.html").read_text() for lang in langs}
    for lang, src in html.items():
        name = f"{lang}.html"
        check_structure(r, name, src)
        check_refs(r, name, src, page_dir)
        check_a11y_static(r, name, src)
        check_css(r, name, src)
    if len(html) == 2:
        check_parity(r, html["th"], html["en"])
    elif a.lang == "all":
        r.section("TH / EN parity")
        r.warn("en.html not built yet (fine while TH is still iterating)")
    check_assets(r, a.page, list(html.values()))
    if not a.no_browser:
        browser_checks(r, a.page, langs, widths)

    check_rule_map(r)

    r.section("Context budget")
    budget = subprocess.run([sys.executable, str(ROOT / "tools/context-check.py")], capture_output=True, text=True)
    if budget.returncode:
        r.warn("context files have errors: run python3 tools/context-check.py")
    else:
        r.ok("root CLAUDE.md within budget, no stray auto-loaded files")

    r.print()
    sys.exit(1 if r.counts()[0] else 0)


if __name__ == "__main__":
    main()
