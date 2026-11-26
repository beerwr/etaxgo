#!/usr/bin/env python3
"""Capture the gallery thumbnails for website/index.html.

Reads every `th:` path from the PAGES list in website/index.html, opens it at
1440x1080, waits for any page loader to finish, forces scroll-reveal content
visible, and saves the first screen as a 4:3 WebP in website/asset/index-thumbs/.
Updates the matching gallery thumbVersion from the image hash to refresh browser caches.

Usage (serve the website folder first, e.g. `npx serve -p 3940 website`):
    python3 tools/index-thumbs.py [base-url] [slug-filter]
"""
import hashlib
import io
import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "website" / "index.html"
OUT = ROOT / "website" / "asset" / "index-thumbs"
BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3940").rstrip("/")
ONLY = sys.argv[2] if len(sys.argv) > 2 else None
W, H = 1440, 1080          # captured viewport (4:3)
SIZE = (960, 720)          # saved size: sharp at the card's ~400px width on 2x screens


def slug(path):
    return path.replace("/pages/", "").replace(".html", "").replace("/", "-")


def main():
    # th path, or the en path for an EN-only page (th: null)
    paths = [m[0] or m[1] for m in re.findall(r"th: (?:'([^']+)'|null), en: '([^']+)'", INDEX.read_text(encoding="utf-8"))]
    paths += [p for p in re.findall(r"th: '([^']+)',[^\n}]*?en: null", INDEX.read_text(encoding="utf-8")) if p not in paths]
    OUT.mkdir(parents=True, exist_ok=True)
    index = INDEX.read_text(encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for path in paths:
            name = slug(path)
            if ONLY and ONLY not in name:
                continue
            page.goto(BASE + path, wait_until="networkidle")
            page.wait_for_timeout(3500)
            page.add_style_tag(content=(
                "#loader{display:none!important}"
                ".rv,.reveal{opacity:1!important;transform:none!important}"
            ))
            page.evaluate("document.body.classList.add('is-ready'); window.scrollTo(0,0)")
            page.wait_for_timeout(1500)
            img = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
            img.resize(SIZE, Image.LANCZOS).save(OUT / f"{name}.webp", "webp", quality=90, method=6)
            version = hashlib.sha256((OUT / f"{name}.webp").read_bytes()).hexdigest()[:12]
            lines = index.splitlines(keepends=True)
            for i, line in enumerate(lines):
                key = f"th: '{path}'" if f"th: '{path}'" in line else (f"en: '{path}'" if "th: null" in line and f"en: '{path}'" in line else None)
                if key:
                    line = re.sub(r", thumbVersion: '[^']*'", "", line)
                    lines[i] = line.replace(key, f"{key}, thumbVersion: '{version}'")
                    break
            index = "".join(lines)
            INDEX.write_text(index, encoding="utf-8")
            print("saved", name, version)
        browser.close()


if __name__ == "__main__":
    main()
