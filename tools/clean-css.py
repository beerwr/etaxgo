#!/usr/bin/env python3
"""clean-css — remove dead CSS from one page (or all) in TH, EN and wp/ at once.

The rule this enforces lives in docs/guides/handoff-review.md, section 3 ("Clean out dead code").

    python3 tools/clean-css.py <page-folder>          # dry run: list what would go
    python3 tools/clean-css.py <page-folder> --apply  # edit th.html, en.html, wp/ in place
    python3 tools/clean-css.py --all [--apply]

Removes, in every <style> of th.html / en.html / wp/**/*.html and in wp/style.css:
  - selectors that name a class used nowhere in the page (markup or JS of th, en or wp/);
    a rule whose selectors all go is removed, and an @media/@supports block left empty too
  - @keyframes that no animation in the page names

Never removes: the hand-edit utilities in KEEP (.nb, .br-mob …), or a class only
wp/ CSS defines (it may style Thrive's markup on WordPress).
A class counts as used if it appears as a whole token in any of the page's markup or
scripts, or if a script builds it from a prefix ('card--' + x, `card--${x}`). So TH, EN
and wp/ stay in parity: a class is removed from all of them or from none.
Only deletes rules; never changes a value that is in use.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "website" / "pages"
SKIP = {"design-system"}   # the Design Library: its classes document components for every page

COMMENT = re.compile(r"/\*.*?\*/", re.S)
STYLE = re.compile(r"(<style[^>]*>)(.*?)(</style>)", re.S)
SCRIPT = re.compile(r"<script[^>]*>(.*?)</script>", re.S)
BLOCK_AT = ("media", "supports", "container", "layer", "document")
# Kept even when unused: utilities the user adds by hand while editing copy
# (.nb glues Thai words against orphans; .br-* are forced breaks per breakpoint).
KEEP = re.compile(r"^(nb|br-mob|br-tab|br-desk)$")


# ---------------------------------------------------------------- sources ----
def page_files(page):
    d = PAGES / page
    html = [p for p in [d / "th.html", d / "en.html"] if p.exists()]
    html += sorted((d / "wp").rglob("*.html")) if (d / "wp").exists() else []
    css = sorted((d / "wp").rglob("*.css")) if (d / "wp").exists() else []
    js = sorted((d / "wp").rglob("*.js")) if (d / "wp").exists() else []
    return html, css, js


def usage_text(html_files, js_files):
    """Markup + scripts, without <style> and comments: where a class can be used."""
    out, scripts = [], []
    for p in html_files:
        h = p.read_text(encoding="utf-8")
        scripts += SCRIPT.findall(h)
        h = STYLE.sub("", h)
        h = re.sub(r"<!--.*?-->", "", h, flags=re.S)
        out.append(h)
    scripts += [p.read_text(encoding="utf-8") for p in js_files]
    return "\n".join(out), "\n".join(scripts)


def class_used(c, markup, js):
    tok = rf"(?<![\w-]){re.escape(c)}(?![\w-])"
    if re.search(tok, markup) or re.search(tok, js):
        return True
    # built from a prefix in JS: 'card--' + x  /  `card--${x}`
    parts = re.split(r"(?<=[-_])", c)
    for k in range(1, len(parts)):
        pre = "".join(parts[:k])
        if len(pre) >= 3 and re.search(rf"(?<![\w-]){re.escape(pre)}(?:['\"`]\s*\+|\$\{{)", js):
            return True
    return False


# ------------------------------------------------------------ CSS scanning ---
def skip_ws_comments(s, i, end):
    while i < end:
        if s[i].isspace():
            i += 1
        elif s.startswith("/*", i):
            j = s.find("*/", i + 2)
            i = end if j < 0 else j + 2
        else:
            break
    return i


def find_char(s, i, end, chars):
    """Index of the first of `chars` at depth 0 (skipping strings, comments, () and [])."""
    depth = 0
    while i < end:
        ch = s[i]
        if s.startswith("/*", i):
            j = s.find("*/", i + 2); i = end if j < 0 else j + 2; continue
        if ch in "\"'":
            j = i + 1
            while j < end and s[j] != ch:
                j += 2 if s[j] == "\\" else 1
            i = j + 1; continue
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        elif depth == 0 and ch in chars:
            return i
        i += 1
    return end


def match_brace(s, i, end):
    """s[i] == '{' → index of its matching '}'."""
    depth, j = 0, i
    while j < end:
        if s.startswith("/*", j):
            k = s.find("*/", j + 2); j = end if k < 0 else k + 2; continue
        ch = s[j]
        if ch in "\"'":
            k = j + 1
            while k < end and s[k] != ch:
                k += 2 if s[k] == "\\" else 1
            j = k + 1; continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return end - 1


def split_selectors(prelude):
    parts, depth, cur = [], 0, ""
    for ch in prelude:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur); cur = ""
        else:
            cur += ch
    parts.append(cur)
    return parts


FUNC_PSEUDO = re.compile(r":(?:not|is|where|has|matches|-webkit-any|-moz-any)\([^()]*\)")


def classes_in(selector):
    """Classes a selector needs to match. Classes inside :not(), :is(), :where(), :has() are
    skipped: an unused one there doesn't stop the selector matching (`.a:not(.unused)`,
    `:is(.unused, .used)`), so it must never get the selector deleted."""
    sel = re.sub(r"\[[^\]]*\]", "", selector)
    prev = None
    while prev != sel:
        prev, sel = sel, FUNC_PSEUDO.sub("", sel)
    return set(re.findall(r"\.(-?[A-Za-z_][\w-]*)", sel))


def keyframe_names(css):
    return set(re.findall(r"@(?:-webkit-)?keyframes\s+([\w-]+)", COMMENT.sub("", css)))


def animation_refs(text):
    used = set()
    for decl in re.findall(r"animation(?:-name)?\s*:\s*([^;}\"'`]+)", text):
        used.update(re.findall(r"[A-Za-z_][\w-]*", decl))
    # JS: el.style.animation = 'name 1s' / animationName = 'name'
    for decl in re.findall(r"animation(?:Name)?\s*=\s*['\"`]([^'\"`]+)", text):
        used.update(re.findall(r"[A-Za-z_][\w-]*", decl))
    return used


def plan(css, unused, dead_kf):
    """List of (start, end, replacement) edits on css. Returns (edits, removed_count)."""
    edits, removed = [], [0]

    def block(i, end):
        """Scan rules in css[i:end]; return True if every rule in it is removed."""
        all_gone, any_rule = True, False
        while True:
            i = skip_ws_comments(css, i, end)
            if i >= end:
                break
            any_rule = True
            if css[i] == "@":
                m = re.match(r"@([-\w]+)", css[i:])
                name = m.group(1).lower() if m else ""
                stop = find_char(css, i, end, "{;")
                if stop >= end or css[stop] == ";":
                    all_gone = False; i = stop + 1; continue
                close = match_brace(css, stop, end)
                if name.endswith("keyframes"):
                    kf = css[i + len(m.group(0)):stop].strip()
                    if kf in dead_kf:
                        edits.append((i, close + 1, "")); removed[0] += 1
                    else:
                        all_gone = False
                elif name in BLOCK_AT:
                    n_before = len(edits)
                    if block(stop + 1, close):
                        del edits[n_before:]
                        edits.append((i, close + 1, "")); removed[0] += 1
                    else:
                        all_gone = False
                else:
                    all_gone = False
                i = close + 1
                continue
            stop = find_char(css, i, end, "{")
            if stop >= end:
                break
            close = match_brace(css, stop, end)
            prelude = css[i:stop]
            sels = split_selectors(prelude)
            keep = [s for s in sels if not (classes_in(s) & unused)]
            if not keep:
                edits.append((i, close + 1, "")); removed[0] += 1
            else:
                all_gone = False
                if len(keep) < len(sels):
                    sep = ",\n" if "\n" in prelude.strip() else ", "
                    new = sep.join(s.strip() for s in keep)
                    trail = prelude[len(prelude.rstrip()):]
                    edits.append((i, stop, new + trail)); removed[0] += 1
            i = close + 1
        return all_gone and any_rule

    block(0, len(css))
    return edits, removed[0]


def apply_edits(css, edits):
    for s, e, rep in sorted(edits, key=lambda x: x[0], reverse=True):
        if rep == "":
            # take the rest of the line too when the rule stood on its own lines
            j = e
            while j < len(css) and css[j] in " \t":
                j += 1
            if j < len(css) and css[j] == "\n":
                k = s
                while k > 0 and css[k - 1] in " \t":
                    k -= 1
                if k == 0 or css[k - 1] == "\n":
                    s, e = k, j + 1
        css = css[:s] + rep + css[e:]
    return css


# ------------------------------------------------------------------ main -----
def clean_page(page, apply):
    html_files, css_files, js_files = page_files(page)
    if not html_files:
        return None
    markup, js = usage_text(html_files, js_files)
    all_css = []
    for p in html_files:
        all_css += [m.group(2) for m in STYLE.finditer(p.read_text(encoding="utf-8"))]
    all_css += [p.read_text(encoding="utf-8") for p in css_files]
    joined = COMMENT.sub("", "\n".join(all_css))

    # Only classes the page's own th/en <style> defines. A class that only wp/ CSS names may
    # target Thrive's markup on WordPress (thrv_wrapper, container…), which isn't in this repo.
    page_css = []
    for p in html_files:
        if p.parent == PAGES / page:
            page_css += [m.group(2) for m in STYLE.finditer(p.read_text(encoding="utf-8"))]
    defined = set()
    for sel in re.findall(r"([^{}]+)\{", COMMENT.sub("", "\n".join(page_css))):
        if not sel.strip().startswith("@"):
            defined |= classes_in(sel)
    unused = {c for c in defined if not KEEP.match(c) and not class_used(c, markup, js)}
    dead_kf = keyframe_names(joined) - animation_refs(joined + "\n" + js + "\n" + markup)

    report = {"unused": sorted(unused), "keyframes": sorted(dead_kf), "files": {}}
    if not unused and not dead_kf:
        return report
    for p in html_files:
        h = p.read_text(encoding="utf-8"); total = 0
        def fix(m):
            nonlocal total
            edits, n = plan(m.group(2), unused, dead_kf)
            total += n
            return m.group(1) + apply_edits(m.group(2), edits) + m.group(3)
        new = STYLE.sub(fix, h)
        if total:
            report["files"][str(p.relative_to(ROOT))] = total
            if apply:
                p.write_text(new, encoding="utf-8")
    for p in css_files:
        c = p.read_text(encoding="utf-8")
        edits, n = plan(c, unused, dead_kf)
        if n:
            report["files"][str(p.relative_to(ROOT))] = n
            if apply:
                p.write_text(apply_edits(c, edits), encoding="utf-8")
    return report


def main():
    args = sys.argv[1:]
    apply = "--apply" in args
    names = [a for a in args if not a.startswith("--")]
    if "--all" in args:
        names = sorted(p.name for p in PAGES.iterdir() if p.is_dir() and p.name not in SKIP)
    if not names:
        print(__doc__); sys.exit(2)
    dirty = 0
    for page in names:
        r = clean_page(page, apply)
        if r is None:
            continue
        if not r["unused"] and not r["keyframes"]:
            print(f"✅ {page}: clean"); continue
        dirty += 1
        verb = "removed" if apply else "would remove"
        print(f"{'🧹' if apply else '⚠️ '} {page}: {verb} {len(r['unused'])} unused class(es), {len(r['keyframes'])} @keyframes")
        print(f"     classes: {', '.join(r['unused'][:30])}{' …' if len(r['unused']) > 30 else ''}")
        if r["keyframes"]:
            print(f"     keyframes: {', '.join(r['keyframes'])}")
        for f, n in r["files"].items():
            print(f"     {f}: {n} rule edit(s)")
    if dirty and not apply:
        print("\nRun again with --apply to remove them.")
    sys.exit(1 if dirty and not apply else 0)


if __name__ == "__main__":
    main()
