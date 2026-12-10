# Handoff code review

Copied from the empeo project on 2026-11-26 and adapted for eTaxGo. Not auto-loaded: root CLAUDE.md says when to read it.

## EN and `wp/` build (taken from empeo's content-to-page stage 8, user, 2026-12-08)

When the user asks for EN and `wp/` on a finished TH page, do it in one pass, in this order:

1. **EN is generated from `th.html`, never written by hand.** Each page has `tools/<page-folder>/build_en.py`: a list of exact (TH, EN) pairs applied to `th.html` outside the `<style>` blocks, each pair asserted to match, then an assertion that no Thai is left outside `<style>`. The `<style>` blocks are copied untouched, so TH/EN CSS parity holds by construction. After any TH change, re-run the script; a pair that no longer matches fails loudly and shows which copy changed.
2. **English line breaks are fixed through the pairs**, not in `en.html`: drop Thai-only `<wbr>` and `.nb` groups, keep a last line from being one word with `.nb` or `&nbsp;`.
3. **Glossary** (the same on every page): the Revenue Department; ETDA; Service Provider Advanced; digital certificate (CA); digital signature; DocOne document vault; Start free trial; Book a 30-min demo; Frequently asked questions; amounts as "990 THB/month"; Buddhist-era years converted (2569 → 2026); Royal Decree; the Cabinet.
4. Run `handoff-check.py <page-folder> --lang en` at every width and fix until clean, then look at EN in the browser.
5. Add the page to `tools/wp-pages.json` with `"langs": ["th", "en"]` and run `python3 tools/wp-handoff.py <page-folder>`.
6. Run the full review below on both languages, set `en` in `website/pages.json`, and commit TH, EN and `wp/` together only when the user says "commit".

## Handoff Code Review (mandatory before every handoff)

**Rule (user, 2026-10-22):** before a page is handed off (EN build/sync, `wp/` generation, commit/PR, or "ready for dev"), re-check the code yourself. (Running this review does not itself authorise a commit: rule 5 in *How we work*, root CLAUDE.md.) **Hand off with zero known bugs, optimised code and no dead code.** Never hand off on "probably fine": check every item below and report the result. If something can't be fixed, list it as a known issue in the handoff message instead of hiding it.

**Run the checker first:** `python3 tools/handoff-check.py <page-folder>` (e.g. `etaxgo-404`; add `--no-browser` for static checks only, `--lang th|en`, `--widths 1440,375`). It automates most of sections 1–3 below: CSS brace and `<div>` balance, Figma URLs, `.png`/`.jpg` references, missing files, `<img>` alt/width/height, one `<h1>` and no skipped levels, unused keyframes and CSS classes, the reduced-motion path, debug leftovers, TH/EN `<style>` parity and Thai text left in EN, unused files in the asset folder, and — in headless Chromium (Playwright) at 1440/1024/768/375/320 — console errors, 404s, sideways scroll, unlabelled icon-only controls, orphans (including inside each forced `<br>` line) and mid-word line breaks. Exit code 1 means errors. It only reports; it never edits or commits. **Still check by hand:** interactions with real clicks, nothing escaping its card, the scroll/IntersectionObserver fallback, image sizes vs display size, and duplicate CSS rules. Known limits: a mid-word split the Thai dictionary also misses (e.g. "คลา / วด์") is not flagged; "unused CSS class" can be a false positive for a class built from a string in JS.

**Then run the contrast checker:** `python3 tools/contrast-check.py <page-folder> [th|en]`. `handoff-check` does not measure contrast. The tool checks text in the default state and on hover, checks gradients against every colour stop, and opens collapsed accordions; it exits 1 on any failure. A failure that comes from a design-system component (eyebrow, `.btn-primary`, the CTA card, `.btn-white`) is not fixed on one page: report it to the user as a design-system decision.

**1. No bugs — verify, don't assume**
- **Balanced structure:**
  - In every `<style>` (comments stripped), `{` must equal `}`. A stray `}` silently drops the next rule.
  - In each section and each `<figure>`, `<div` must equal `</div>`. A stray tag closes the wrapper early and breaks `wp/` scoping.
- **No console errors and no 404s** in the network panel.
- **No Figma URLs** (search for `figma-alpha-api`).
- **No `.png`/`.jpg` references**, except the favicon.
- **No sideways scroll** at 1440 / 1024 / 768 / 375 / 320 (`scrollWidth === innerWidth`).
- **Nothing escapes its card.** Buttons are `min(280px, 100%)` on mobile.
- **Interactions tested with real clicks.** `.click()` doesn't count, because it skips the pointer path.
- **Every animation has a `prefers-reduced-motion` path.**
- **Anything gated on scroll or an IntersectionObserver has a fallback**, so content is never left hidden.
- **Thai line breaks** audited at the same widths with `Range.getClientRects()`. Two checks:
  - No word is split in the middle.
  - **Zero orphans:** no word alone on any line, and no last line under 30% of the longest. This covers headings, paragraphs, card titles and bullets, and applies **inside each forced `<br>` line too**. Full rule will live in the design system (Thai line breaks).
- **Accessibility basics:**
  - One `<h1>` and no skipped heading levels.
  - Every `<img>` has `alt` (`alt=""` if decorative) and `width`/`height`.
  - Every icon-only button has an `aria-label`.

**2. Optimise for the handoff**
- **Images:**
  - WebP: lossless for UI and logos, q95 for photos.
  - Intrinsic `width`/`height` set.
  - `loading="lazy"` below the fold.
  - Nothing served far larger than it displays.
- **CSS:**
  - No duplicate rules.
  - No one-off values that should be tokens (radius, shadow, colour, spacing).
  - `!important` only where the Thrive conventions require it.
- **TH/EN `<style>` blocks** are byte-identical, or the differences are documented.
- **`wp/`** is regenerated from the standalone pages by its script, never patched by hand.

**3. Clean out dead code** (no dead code ships: the `pre-push` hook in `tools/git-hooks/` blocks a push until this is clean)
- **Dead CSS:** `python3 tools/clean-css.py <page-folder>` lists it (dry run); `--apply` removes it from TH, EN and `wp/` at once, so parity holds. It keeps `.nb` and the `.br-*` utilities, and never removes a class only `wp/` CSS defines.
- **Delete:**
  - CSS selectors that match nothing on the page.
  - Unused keyframes.
  - JS for removed sections or elements.
  - Commented-out markup, unless the comment is a restore note recorded in the page notes (`docs/pages/<page>.md`).
- **Remove debug leftovers:** `console.log`, test overlays, `outline:1px solid red`, temporary inline styles, and `TODO`s that are already done. **`TODO(dev): …` is allowed** (user, 2026-12-10): it marks work left for the WordPress developer (real file URL, lead-form endpoint, tracking tags), so it stays in the page and in `wp/`. List each one under "Known issues still open" in the hand-off note. Any other `TODO` or `FIXME` blocks the push.
- **Unused assets:** list files in the page's asset folder that nothing references any more, then ask the user before deleting them. Some are kept on purpose, so check `docs/pages/<page>.md`.

**4. Report**
- What was checked.
- What was fixed or removed, with counts (e.g. "deleted 14 unused selectors, 2 unused keyframes").
- Any known issues still open.

**5. Ask which sections go into the design system** once it exists (see *Design system* in root CLAUDE.md). Ask; never add components on your own.
