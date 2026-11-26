# eTaxGo — 404 Page (Oops! We Lost)

Static, dependency-free 404 page. Open `404.html` directly in a browser to preview.

Figma source: `2026 Design Workspace` → node `5341:2048`
https://www.figma.com/design/X3INmpDbVXt2KoDHR5Gg4b/2026-Design-Workspace?node-id=5341-2048

![Desktop preview](preview/desktop-1920.png)

## Files

| Path | What it is |
|---|---|
| `404.html` | The page. All CSS is inline in `<style>`; no JS. |
| `assets/404-desert.svg` | Full illustration as **one** SVG (816 × 447 viewBox). Self-contained — the 3 texture PNGs are embedded as base64, no external URLs. ~84 KB. |
| `fonts/Gofive-Text.woff2` | Gofive 400 — body text |
| `fonts/Gofive-Medium.woff2` | Gofive 500 — not used on this page; declared so the family is complete |
| `fonts/Gofive-Semi_Bold.woff2` | Gofive 600 — "Back to Home" link |
| `fonts/Gofive-Bold.woff2` | Gofive 700 — heading |
| `preview/desktop-1920.png` | Reference render at 1920 × 1080 |

If your app already loads the Gofive font family, drop the `@font-face` rules and the `fonts/` folder.

## Specs

**Layout**
- Content centered horizontally and vertically in the viewport (`min-height: 100dvh`), page padding `32px 16px`.
- Background `#FFFFFF`.
- Illustration width: `min(735px, 90%)`, height auto.
- Illustration → text block gap: `27px`.
- Heading → body gap: `9px`.

**Typography** (font family: Gofive · breakpoints: mobile < 640px, tablet 640–1023px, desktop ≥ 1024px)

| Element | Weight | Size | Line height | Color |
|---|---|---|---|---|
| Heading "Oops! We Lost" | 700 | 32px mobile · 40px tablet · 50px desktop | 1.2 | `#252F40` |
| Body text | 400 | 16px mobile · 18px tablet · 20px desktop | 1.5 | `rgba(37,47,64,.68)` |
| Link "Back to Home" | 600 | inherits body | — | `#C4161F` |

Body text max-width `440px`, centered, `text-wrap: balance` (no single word left alone on a line at 320px). Line break is forced after "looking for." so the two sentences sit on separate lines.

**Link states**

| State | Color | Underline |
|---|---|---|
| Default | `#C4161F` | none |
| Hover / keyboard focus (`:focus-visible`) | `#9B0F17` | yes |

Keyboard focus also shows a `2px solid #EB1C26` outline, offset `2px`.

Color transition `0.15s ease`, turned off under `prefers-reduced-motion: reduce`. Link text never wraps (`white-space: nowrap`).

## Copy

- Heading: `Oops! We Lost`
- Body: `We couldn't find the page you're looking for. Let's get you back on track.`
- Link: `Back to Home` → currently `https://www.etaxgo.com/` — **change to your app's home route** (e.g. `/`) when integrating.

## Integration notes

- Serve this as the app's 404 response with HTTP status **404** (not 200).
- `<meta name="robots" content="noindex">` is already set.
- The illustration is decorative (`alt=""`); the heading carries the meaning for screen readers.
- Responsive; checked at 1920 × 1080 and 375 × 812 with no horizontal scroll.
- Don't recolor or split the SVG — it was exported from Figma as a single composed piece so every layer stays in its designed position.
