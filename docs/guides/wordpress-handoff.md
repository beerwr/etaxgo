# Thrive Themes / WordPress handoff

Copied from the empeo project on 2026-11-26 and adapted for eTaxGo. Not auto-loaded: root CLAUDE.md says when to read it.

## Thrive Themes / WordPress Handoff

### Context

These rules apply to the `wp/` folder of a page: the fragments pasted into a **Thrive Themes custom code block** on WordPress.
The standalone `th.html` / `en.html` (Vercel preview) are never converted by hand.

**Generate, never hand-edit:** add the page to `tools/wp-pages.json` (wrapper class, keyframe prefix, langs, elements to strip), then run `python3 tools/wp-handoff.py <page-folder>`. The script applies every rule below: one page wrapper (e.g. `.eh-page`) scopes all selectors and carries the page's `<body>` classes (`site pg-home`), so a rule like `.pg-home .hero` becomes `.eh-page.pg-home .hero` (fixed 2026-12-08: before that, body-class rules never matched in `wp/`), the reset block, `!important` on typography, font-family by weight, no `@font-face` / `:root` / `body`, namespaced keyframes, stripped loader/navbar/footer, and a `script.js` scoped to the wrapper that never runs inside the Thrive editor. If a page needs something the script can't do, extend the script and record the exception in `docs/pages/<page>.md`.

---

### WP Folder Structure

Thrive/WordPress files live in a `wp/` subfolder of each page.
The regular files (`th.html`, `en.html`) for Vercel deploy remain untouched.

```
website/pages/etaxgo-<page>/
  th.html          ← Vercel deploy, do not touch
  en.html          ← Vercel deploy, do not touch
  wp/
    th/
      index.html   ← TH section fragments (<section>...</section> only)
    en/
      index.html   ← EN section fragments (<section>...</section> only)
    style.css      ← shared CSS for both languages (no @font-face)
    script.js      ← shared JS for both languages
```

CSS and JS are shared — only HTML is split by language.

**Preview:** use `th.html` / `en.html` as normal — no separate preview wrapper needed.

---

### CSS Conventions (Thrive)

**1. Scope everything under a section class**
```css
/* ❌ */ .container { ... }
/* ✅ */ .hero-section .hero-container { ... }
```

**2. Reset block — always required**
```css
.my-section, .my-section *, .my-section *::before, .my-section *::after {
  box-sizing: border-box;
}
.my-section p, .my-section h1, .my-section h2, .my-section h3,
.my-section h4, .my-section h5, .my-section h6,
.my-section span, .my-section ul, .my-section li, .my-section a {
  margin: 0 !important; padding: 0 !important;
  text-shadow: none !important; line-height: inherit !important;
}
.my-section button {
  font: inherit !important; cursor: pointer; border: none;
  background: none; padding: 0 !important; margin: 0 !important;
  color: inherit !important;
}
.my-section a { color: inherit !important; text-decoration: none !important; }
.my-section img, .my-section video { max-width: 100%; display: block; }
```

**3. Never use generic class names**

| ❌ Avoid | ✅ Use instead |
|---------|---------------|
| `.container` | `.hero-section-container` |
| `.row` | `.hero-section-row` |
| `.card` | `.feature-card`, `.pricing-card` |
| `.btn` | `.hero-section-btn` |

**4. `!important` strategy**

Add `!important` to:
- The entire reset block
- Typography: `color`, `font-family`, `font-size`, `font-weight`, `line-height`, `text-align`
- `margin` / `padding` on text-bearing classes

Do NOT add `!important` to:
- Layout: `display`, `grid-*`, `flex-*`, `gap`, `position`
- Visual: `background`, `border`, `border-radius`, `box-shadow`, `transition`, `transform`
- `width`, `height`, `max-*`, `min-*`

---

### Font System (Thrive)

Thrive registers each weight as a separate font family — **never put `@font-face` in style.css**

| Weight | font-family in CSS |
|--------|--------------------|
| 400 | `gofive-text` |
| 500 (default) | `gofive-medium` |
| 600–700 | `gofive-bold` |

```css
/* default body */
.my-section { font-family: gofive-medium, 'Sarabun', sans-serif !important; }

/* heading */
.my-section .my-title {
  font-family: gofive-bold !important;
  font-weight: 700 !important;
}
```

**Preview fonts locally:** keep `@font-face` declarations in `preview-fonts.css` at the `website/` root (shared across all pages) — each section's `preview.html` links to this file.

```css
/* website/preview-fonts.css — LOCAL PREVIEW ONLY */
@font-face { font-family:'gofive-text';   src:url('fonts/Gofive-Text.woff2')      format('woff2'); font-weight:400; }
@font-face { font-family:'gofive-medium'; src:url('fonts/Gofive-Medium.woff2')    format('woff2'); font-weight:500; }
@font-face { font-family:'gofive-bold';   src:url('fonts/Gofive-Semi_Bold.woff2') format('woff2'); font-weight:600; }
@font-face { font-family:'gofive-bold';   src:url('fonts/Gofive-Bold.woff2')      format('woff2'); font-weight:700; }
```

```html
<!-- preview.html — do NOT include in Thrive -->
<link rel="stylesheet" href="../../../preview-fonts.css">
<link rel="stylesheet" href="style.css">
<script src="script.js" defer></script>
```

---

### Responsive Breakpoints (Thrive)

```css
@media (max-width: 900px) { /* tablet → single column */ }
@media (max-width: 480px) { /* small mobile */ }
```

---

### Video/Image Media Pattern

```html
<article data-video="https://..." data-loop="false" data-bg="#fff4d6">
<article data-image="images/foo.png" data-bg="#e0ecff">
```

```js
const video = item.dataset.video;
const image = item.dataset.image;
const loop = item.dataset.loop !== 'false';
if (video) {
  const v = document.createElement('video');
  v.src = video; v.autoplay = true; v.muted = true;
  v.loop = loop; v.playsInline = true;
}
```

---

### JS Convention (Thrive)

```js
document.addEventListener('DOMContentLoaded', () => {
  // no global variables — use IIFE or scoped const
});
```

---

### What NOT to include in Thrive (in all cases)

| Element | Reason |
|---------|--------|
| `#loader` (page loader) | Thrive loads the page itself |
| `<nav>` navbar | Thrive has its own header |
| `@font-face` | Thrive registers fonts itself |
| `:root` / `body` CSS | leaks across the entire WordPress page |
| `preview.html` | local preview only, not for Thrive |

Page exceptions: record them in `docs/pages/<page>.md` and in `tools/wp-pages.json` / `tools/wp-handoff.py`.
