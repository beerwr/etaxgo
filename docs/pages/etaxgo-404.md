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
- Reorganised into the empeo-style structure on 2026-11-26 (was `404/`, `error-pages/`, `handoff/` at the project root).
