#!/usr/bin/env python3
"""Capture the gallery thumbnails listed in website/pages.json.

Opens each page at 1440x1080, waits for any page loader to finish, forces
scroll-reveal content visible, and saves the first screen as a 4:3 WebP in
website/asset/index-thumbs/. Writes the image hash to the page's `thumbVersion`
so browsers fetch the new image.

Usage (serve the website folder first, e.g. `npx serve -p 3940 website`):
    python3 tools/index-thumbs.py [base-url] [slug-filter]
    python3 tools/index-thumbs.py [base-url] --changed <git-range>

--changed captures only pages whose HTML or asset folder changed in the git
range (plus any page that has no thumbnail yet) and sets their `updated` to the
date (Asia/Bangkok) of the last commit that touched them. The GitHub Action
.github/workflows/thumbs.yml runs it this way on every push to main.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "website" / "pages.json"
OUT = ROOT / "website" / "asset" / "index-thumbs"
W, H = 1440, 1080          # captured viewport (4:3)
SIZE = (960, 720)          # saved size: sharp at the card's ~400px width on 2x screens


def main_path(p):
    return p.get("th") or p.get("en")


def slug(p):
    return main_path(p).replace("/pages/", "").replace(".html", "").replace("/", "-")


def watched(p):
    """Repo paths whose change means this page looks different."""
    folder = main_path(p).split("/")[2]
    files = [f"website{x}" for x in (p.get("th"), p.get("en")) if x]
    return files + [f"website/asset/{folder}-page/"]


def git(*args):
    env = dict(os.environ, TZ="Asia/Bangkok")
    return subprocess.run(["git", *args], cwd=ROOT, env=env, capture_output=True, text=True, check=True).stdout


def changed_files(rng):
    try:
        return git("diff", "--name-only", rng).splitlines()
    except subprocess.CalledProcessError:
        return None  # unknown range (first push, force push): capture everything


def last_commit_date(paths):
    return git("log", "-1", "--date=format-local:%Y-%m-%d", "--format=%cd", "--", *paths).strip()


def save(pages):
    lines = ["  " + json.dumps(p, ensure_ascii=False, separators=(", ", ": ")).replace("{", "{ ", 1)[:-1] + " }" for p in pages]
    MANIFEST.write_text("[\n" + ",\n".join(lines) + "\n]\n", encoding="utf-8")


def main():
    args = sys.argv[1:]
    rng = None
    if "--changed" in args:
        i = args.index("--changed")
        rng = args[i + 1]
        del args[i:i + 2]
    base = (args[0] if args else "http://localhost:3940").rstrip("/")
    only = args[1] if len(args) > 1 else None

    pages = json.loads(MANIFEST.read_text(encoding="utf-8"))
    changed = changed_files(rng) if rng else None
    todo = []
    for p in pages:
        name = slug(p)
        if only and only not in name:
            continue
        if rng:
            missing = not (OUT / f"{name}.webp").exists()
            touched = changed is None or any(f == w or f.startswith(w) for f in changed for w in watched(p))
            if not (missing or touched):
                continue
        todo.append(p)
    if not todo:
        print("no page changed")
        return

    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for p in todo:
            name = slug(p)
            page.goto(base + main_path(p), wait_until="networkidle")
            page.wait_for_timeout(3500)
            page.add_style_tag(content=(
                "#loader{display:none!important}"
                ".rv,.reveal{opacity:1!important;transform:none!important}"
            ))
            page.evaluate("document.body.classList.add('is-ready'); window.scrollTo(0,0)")
            page.wait_for_timeout(1500)
            img = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
            img.resize(SIZE, Image.LANCZOS).save(OUT / f"{name}.webp", "webp", quality=90, method=6)
            p["thumbVersion"] = hashlib.sha256((OUT / f"{name}.webp").read_bytes()).hexdigest()[:12]
            if rng:
                date = last_commit_date(watched(p))
                if date:
                    p["updated"] = date
            print("saved", name, p["thumbVersion"], p["updated"])
        browser.close()
    save(pages)


if __name__ == "__main__":
    main()
