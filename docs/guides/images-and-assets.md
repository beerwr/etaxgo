# Images and assets

Copied from the empeo project on 2026-11-26 and adapted for eTaxGo. Not auto-loaded: root CLAUDE.md says when to read it.

## Image Export Pattern (Retina-Sharp)

Always export Figma visuals at **3×** using `download_assets` — never use `get_screenshot` for production images.

```
download_assets(fileKey, nodeId, defaultFormat: "png", defaultScale: 3)
```

- Figma renders at 1× by default. `get_screenshot` and `maxDimension` do **not** upscale beyond canvas size.
- 3× PNG displayed at CSS `width: 100%` (up to 1200px container) → on any device DPR the browser always downscales → always sharp.
- Set HTML intrinsic dimensions to the actual PNG size: `width="3600" height="2142"` (for a 1200×714 frame at 3×).
- **A `download_assets` export of a nested node can come back with what's BEHIND it baked in** (the parent card's white fill, its 1px stroke, the page grey outside its rounded corner) — not transparent. Check the corner pixels before using an export. If the result must be cleaned, remove the stroke and corner **by geometry** (crop the stroke width, whiten only pixels outside the corner arc); never colour-key the grey, because mascot shading and near-white art share those exact greys and get punched out. Confirmed on the empeo-pricing add-on illustrations (Figma `69:11570`).
- **To get a 3× export WITHOUT the baked background, combine two renders (worked for 17 nodes on Performance Management):** (1) `download_assets` at scale 3 (sharp, but background baked in), and (2) `get_screenshot` with `contentsOnly:true` (transparent, but only 1×; it never upscales). The two share the same bounds (effects included), so upscale render (2) to the 3× size and use it as the alpha, taking colour from the 3× export where alpha ≥ 0.95 and from render (2) where alpha is lower (soft shadows, edges), with a short blend between. No colour-keying, so white cards on a white background survive. Then trim to the ink bounds + 12px. Check the result on a saturated background before shipping.
- **Never use Figma asset URLs in production** — export to local file first, then reference from `asset/`. Figma URLs expire in ~7 days and break silently.

**Visual display rules:**
- Desktop/tablet: `width: 100%` — fills container naturally.
- Mobile visual that can shrink: `width: 100%; min-width: 0` — scales down, browser downscales 3× PNG → sharp.
- Mobile visual fixed-ratio (can't shrink): `min-width: Npx; overflow-x: auto` — scrolls horizontally. Remove bleed trick to keep container margins.
- **Always pair `width: 100%` with `height: auto`** — never set `width: 100%` alone; without `height: auto` the HTML `height` attribute forces a fixed pixel height and stretches the image.
- **An `<img>` with `width: auto` inside a flex column/row needs `align-self: flex-start`** — otherwise the flex container's default `align-items: stretch` stretches the image along the cross axis to the full container size, ignoring its aspect ratio. Symptom: an image with `height: Npx; width: auto` (e.g. a logo) renders full-container-width and badly distorted. Fix: add `align-self: flex-start` to the image so `width: auto` resolves from its natural aspect ratio. Confirmed on `empeo-freeplan` review cards (`.fp-review-logo` — Emily/Bolt logos stretched to ~12:1 vs. natural ~2.2:1 until this was added). Setting the *container's* `align-items` instead would side-shrink its text-block siblings, so always scope the fix to the image via `align-self`.

**WebP Rule (mandatory):**
- **All production image assets must be WebP** — convert any new PNG/JPG before placing in `asset/`. Exception: the favicon (`etaxgo-favicon.png`) stays PNG (browser favicon compatibility).
- Export from Figma as PNG first (for lossless source), then convert: `python3 -c "from PIL import Image; Image.open('file.png').save('file.webp', 'webp', lossless=True, quality=100)"`
- **Logos and certificate badges (user, 2026-12-01):** convert to WebP and crop the empty space around the mark, so the file's edges are the logo's edges and every logo in a row sizes by its real artwork. A logo supplied on a white background (JPG, or PNG without alpha) has the white made transparent first, so it sits on any section colour. Save at 3× its display height (216px for a 72px row) unless the source is smaller.
- Use `lossless=True` for **UI screenshots, icons, logos — anything with flat colour, type, or hard edges.** Lossy artifacts show up immediately on those.
- **Photographs are the exception: use `quality=95, method=6`.** Lossless is the wrong tool for photographic content. Measured on the Customers page's 8 collage photos (`996×560`): lossless **4.62 MB** vs **1.29 MB at q95 — 3.6× smaller, no visible difference**. Quality also *plateaus*: q90 → q98 buys only **+0.8 dB PSNR for +72% file size**, because WebP is smoothing sensor grain that no setting recovers — so q98 or lossless buys nothing you can see. q95 sits just past the knee of that curve. Page photos are also almost always downscaled (those render at 235–400px from a 996px source), which suppresses artifacts further. Verify with a rendered screenshot rather than assuming.
- HTML references use `.webp` extension. The `download_assets` export format stays `"png"` (Figma export) but the saved file is renamed to `.webp` after conversion.
- If you find any `.png` image reference in a page HTML (except favicon), convert the file and update the reference immediately.

**Asset Naming Convention:**

Rename every asset before adding to the project. Pattern: `[section]-[type]-[variant].[ext]`

| Part | Values | Notes |
|------|--------|-------|
| `[section]` | `hero`, `recruitment`, `roster`, `assessment`, `cta`, `goal-cycle`, etc. | matches the page section |
| `[type]` | `visual`, `icon`, `bg`, `thumbnail`, `mascot` | what the asset is |
| `[variant]` | `-01`, `-02`, `-desktop`, `-mobile` | omit if only one asset of this type |

Rules:
- All lowercase, hyphen-separated — no spaces, no underscores, no camelCase
- Rename before placing in the asset folder — never commit with generic names like `image001.png`, `export_final_v2.png`
- `[variant]` is required when there are multiple assets of the same section+type (e.g. `recruitment-visual-01.webp`, `recruitment-visual-02.webp`)
