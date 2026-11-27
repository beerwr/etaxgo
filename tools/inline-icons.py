#!/usr/bin/env python3
"""Embed the repo's Lucide icons into page CSS so pages also show icons over file://.

Icons are drawn with CSS mask, and browsers refuse mask images loaded from
file:// (CORS), so a page opened straight from disk shows no icons. This tool
copies each icon from website/asset/icon/lucide/ into the page as a data URI and
leaves a marker naming the source file, so the repo file stays the source:

  url(../../asset/icon/lucide/phone.svg)
  -> url("data:image/svg+xml,...")/*icon:lucide/phone*/

Run it again after editing or swapping an icon file: marked icons are refreshed
from the repo. Usage:

  python3 tools/inline-icons.py                 # all pages in website/pages
  python3 tools/inline-icons.py <page-folder|file.html> ...
  python3 tools/inline-icons.py --check         # exit 1 if any icon is a file path or out of date
  python3 tools/inline-icons.py --link          # undo: back to url(../../asset/icon/lucide/<name>.svg)
"""
import os
import re
import sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEBSITE = os.path.join(ROOT, 'website')
PAGES = os.path.join(WEBSITE, 'pages')
ICONS = os.path.join(WEBSITE, 'asset', 'icon', 'lucide')

LINKED = re.compile(r'url\(\s*([\'"]?)((?:\.\./)+)asset/icon/lucide/([a-z0-9-]+)\.svg\1\s*\)')
EMBEDDED = re.compile(r'url\("data:image/svg\+xml,[^"]*"\)/\*icon:lucide/([a-z0-9-]+)\*/')

_cache = {}


def data_uri(name):
    if name not in _cache:
        path = os.path.join(ICONS, name + '.svg')
        if not os.path.isfile(path):
            raise SystemExit(f'missing icon file: website/asset/icon/lucide/{name}.svg')
        svg = open(path, encoding='utf-8').read()
        svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S)
        svg = re.sub(r'\s+', ' ', svg).replace('> <', '><').strip().replace('"', "'")
        _cache[name] = 'url("data:image/svg+xml,' + quote(svg, safe=" '=:/.,-;()") + '")/*icon:lucide/' + name + '*/'
    return _cache[name]


def asset_prefix(html_path):
    rel = os.path.relpath(WEBSITE, os.path.dirname(html_path))
    return rel.replace(os.sep, '/') + '/'


def targets(args):
    if not args:
        args = [PAGES]
    files = []
    for a in args:
        p = a if os.path.isabs(a) else (a if os.path.exists(a) else os.path.join(PAGES, a))
        if os.path.isdir(p):
            for d, _, names in os.walk(p):
                files += [os.path.join(d, n) for n in sorted(names) if n.endswith('.html')]
        elif os.path.isfile(p):
            files.append(p)
        else:
            raise SystemExit(f'not found: {a}')
    return sorted(set(files))


def main(argv):
    mode = 'embed'
    if '--check' in argv:
        mode = 'check'
    if '--link' in argv:
        mode = 'link'
    files = targets([a for a in argv if not a.startswith('--')])
    problems = 0
    for f in files:
        src = open(f, encoding='utf-8').read()
        rel = os.path.relpath(f, ROOT)
        if mode == 'link':
            prefix = asset_prefix(f)
            out = EMBEDDED.sub(lambda m: f'url({prefix}asset/icon/lucide/{m.group(1)}.svg)', src)
        else:
            out = LINKED.sub(lambda m: data_uri(m.group(3)), src)
            out = EMBEDDED.sub(lambda m: data_uri(m.group(1)), out)
        if out == src:
            continue
        linked = len(LINKED.findall(src))
        if mode == 'check':
            problems += 1
            print(f'{rel}: {linked} icon(s) linked to files, or embedded icons out of date')
            continue
        open(f, 'w', encoding='utf-8').write(out)
        n = len(EMBEDDED.findall(out)) if mode == 'embed' else len(LINKED.findall(out))
        print(f'{rel}: {n} icon(s) {"embedded" if mode == "embed" else "linked to files"}')
    if mode == 'check':
        if problems:
            print('run: python3 tools/inline-icons.py')
            return 1
        print('all icons embedded and up to date')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
