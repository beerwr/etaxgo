# eTaxGo 404 page

EN only (the app 404 has no TH copy). Figma: `2026 Design Workspace` (`X3INmpDbVXt2KoDHR5Gg4b`), node `5341:2048`.

## Files

| File | Role |
|------|------|
| `website/pages/etaxgo-404/en.html` | Chosen design, "Oops! We Lost" (desert illustration). Source for preview. |
| `website/pages/etaxgo-404/en-page-not-found.html` | Alternative, "Oops! Page Not Found." (roadblock illustration, 570px wide, 34px gap). |
| `website/pages/etaxgo-404/handoff/` | Self-contained package for the app developers (its own `fonts/`, `assets/`, `README.md`, preview PNG). Keep it self-contained: it is zipped and sent as-is, so it duplicates the fonts and SVG on purpose. |
| `website/asset/etaxgo-404-page/` | `404-desert.svg`, `404-roadblock.svg` used by the two preview pages. |
| `website/legacy/etaxgo-404-v1/` | First version (PNG illustration). Not used. |

## Decisions

- Illustrations stay single composed SVGs with embedded textures (exception to the WebP rule): exported from Figma as one piece so every layer stays in place.
- "Back to Home" links to `https://www.etaxgo.com/`; devs swap it for the app's home route.
- Not a WordPress page, so it has no `wp/` folder.
- Link and type (2026-11-26): "Back to Home" text `#C4161F`, hover/focus `#9B0F17` (AA 6.03; the brand `#EB1C26` was 4.44). Sizes per breakpoint, no `clamp()`: heading 32/40/50, body 16/18/20 at <640 / 640–1023 / ≥1024. Focus ring `2px solid #EB1C26`, offset 2. Body `text-wrap: balance` (fixes "for." alone on a line at 320). All four Gofive weights declared; the link transition is off under `prefers-reduced-motion`. `handoff/` (HTML, README, fonts, preview PNG) updated to match.
- Reorganised into the empeo-style structure on 2026-11-26 (was `404/`, `error-pages/`, `handoff/` at the project root).
