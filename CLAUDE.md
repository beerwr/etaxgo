# eTaxGo website — Project Context

Marketing site for **eTaxGo** (Gofive): hand-written HTML pages in `website/pages/<page>/` (`th.html`, `en.html`, `wp/`), with no build tool or framework. Thai-first. Structure mirrors the empeo project (`../empeo`), which is the reference for how pages, assets, docs and WordPress handoffs are organised.

## Where every rule lives (one place each)

Never copy a rule into a second file: link to its home. If two files disagree, the home here wins; raise the conflict with the user.

| Rule | Its only home |
|------|---------------|
| Brand, tokens, fonts, folders, how we work | this file |
| Token values | `website/pages/design-system/tokens.css` |
| Components, global design rules (Foundation F1–F4, Components C1–C7) | `DESIGN.md` (live: Design Library `website/pages/design-system/index.html`) |
| A decision about one page, or a page exception | `docs/pages/<page-folder>.md` |
| A procedure for one kind of task | `docs/guides/*.md` |
| What a hand-off note (PR body) holds | `.github/pull_request_template.md` |
| Issues the QA loop missed, and the checks they became | `docs/review-log.md` |

## Read first

| When you are… | Read |
|---------------|------|
| Building or styling anything | `DESIGN.md`: the Foundation section before any size, colour, gap or motion; the component section before using one |
| Editing or reviewing a page | `docs/pages/<page-folder>.md` if it exists |
| Receiving a content brief, building a new page, or deciding what a commit includes | `docs/guides/content-to-page.md` (stages, gates, save vs final) |
| Exporting, converting, naming or placing an image | `docs/guides/images-and-assets.md` |
| Handing off (EN build/sync, `wp/`, commit, "ready for dev") | `docs/guides/handoff-review.md` (mandatory), then `python3 tools/handoff-check.py <page-folder>` |
| Generating or changing a `wp/` folder | `docs/guides/wordpress-handoff.md`, then `python3 tools/wp-handoff.py <page-folder>` |

Large files: never read them whole. `grep -n '<class or id>' <file> | cut -c1-200`, then read that range.

**Image rules that always apply:** production images are WebP (favicon and self-contained dev-handoff SVGs excepted). Export from Figma at 3× and save under `asset/`. Never ship a Figma URL (search `figma-alpha-api` before a commit).

**Context budget:** this file loads every session. Keep it under 40 KB (`python3 tools/context-check.py`). No `CLAUDE.md` in subfolders and nothing under `.claude/rules/` (both load automatically; a git worktree inside the repo brings its own `CLAUDE.md`, so remove it once merged). No notes in `website/` (deployed publicly).

---

## How we work

1. **Record a decision immediately, in its home**, in the same turn. Don't ask first and don't filter by importance. Write every record in English, including skills, agents (`.claude/agents/`) and workflows (`.claude/workflows/`); Thai only where it is data (trigger phrases, the user's quoted words, copy that ships as written).
2. **A changed rule is overwritten in place**, never appended as a second version.
3. **Raise a conflict with an existing rule immediately.** Never decide it silently.
4. **TH is the source of truth while iterating.** Edit `th.html` only; don't build `en.html` or `wp/` until the user asks, then port in one pass and check parity.
5. **Commit or push only when the user says "commit" or "push".** "โอเค", "ผ่าน", "เสร็จ" and finishing a build or review are not commit requests. Hooks: `git config core.hooksPath tools/git-hooks` once per clone (`commit-msg` checks the save/final rules, `pre-push` blocks dead CSS and debug leftovers).
6. **No fake product UI.** Use icons, an illustration, or a real export.
7. **"Like page X" means copy X's real values**, and show a screenshot of X next to ours.
8. **Never change brand colours to pass contrast.** Report the ratio; the user decides.
9. **Check every state yourself before showing anything** (320, 390, 640, 768, 1024, 1440: default, hover, selected, keyboard focus with the ring not clipped, no overflow, no orphans, no lone item on a second row), then attach screenshots.
10. **"…ไหม" proposing an action is a request.** Do it; if you disagree, ask with buttons. Never record an idea as rejected unless the user rejected it.
11. **Say before adding anything the brief and `DESIGN.md` don't ask for** (decoration, an illustration, a colour off the system). List it in the wrap-up under "added by me".
12. **Agree the target only where no existing pattern fits.** A section that maps to a `DESIGN.md` component or a pattern on a built page: pick it and report the choice. A section with no pattern, a new layout, or a redesign the user asked to see options for: offer 2–3 directions, each with a reference and a pass criterion, and build it only after the user picks.

## Brand

- Name is written **eTaxGo** (lowercase e, capital T and G).
- **No middle dots (·) in visible copy (user, 2026-11-27):** they read as AI-written. Write a sentence, use separate lines or list items, or a pipe in `<title>`. Code comments may keep them.
- **Primary red (user, 2026-11-26):** main `#EB1C26`, hover `#C4161F`, pressed `#9B0F17` (hover and pressed match the eTaxGo app; they replaced the earlier `#F96252` / `#C71F22`). Contrast with white: 4.44, 6.03, 8.49. White text on main is 4.44, which passes AA only at large sizes; the user accepted it for button labels at every size, as the app does (2026-11-26). Small red text uses `#C4161F`.
- **UI reference (user, 2026-11-26):** the website follows the eTaxGo web app (`app.uat.etaxgo.com`, sign-in required): slate ink, `#F7F7F7` canvas (neutral grey, not the app's bluish `#F8FAFC`: user, 2026-11-26), `#E5E7EB` borders, radius 8/10, soft card shadow, red focus. Where an app colour fails AA as text, an AA-safe neighbour is used (`DESIGN.md` §1).
- **Borrowed from empeo (user, 2026-11-26):** spacing scale and iconography (Lucide set). eTaxGo's own design system must group its Foundation categories clearly.
- **Font:** Gofive (local `.woff2`) everywhere.
- **Parent company:** Gofive Co., Ltd., a subsidiary of T.K.S. Technology PCL (SET-listed).

## Design system

**v2, follow the app** (user, 2026-11-26; replaced the earlier "Official Ledger" proposal): white cards with radius 10 and a soft shadow on `#F7F7F7`, red used for one primary CTA per section. Values live only in `tokens.css`; every page copies its `:root` block. Component classes use the `tx-` prefix. Foundation is grouped F1 Brand · F2 Layout · F3 Style · F4 Quality; open decisions are listed at the end of `DESIGN.md`.

## Gofive font

Local `.woff2` files in `website/fonts/`. Always declare all four weights; max weight 700.

```css
@font-face { font-family:'Gofive'; src:url('../../fonts/Gofive-Bold.woff2') format('woff2'); font-weight:700; font-display:swap; }
@font-face { font-family:'Gofive'; src:url('../../fonts/Gofive-Semi_Bold.woff2') format('woff2'); font-weight:600; font-display:swap; }
@font-face { font-family:'Gofive'; src:url('../../fonts/Gofive-Medium.woff2') format('woff2'); font-weight:500; font-display:swap; }
@font-face { font-family:'Gofive'; src:url('../../fonts/Gofive-Text.woff2') format('woff2'); font-weight:400; font-display:swap; }
```

**Breakpoints:** mobile <640 (16px gutter), tablet 640–1023, desktop ≥1024, wide ≥1280. Gutter 40px from 640 up. Container `max-width:1280px; margin:0 auto; padding:0 40px`. Sizes per breakpoint; no `clamp()`.

## Project structure

```
website/                         deployed (Vercel outputDirectory)
  index.html                     marketing review gallery (the deployed root; docs/pages/index-gallery.md)
  dev.html                       dev view (/dev): Dev Resources (Design Library, CLAUDE.md, pages.json) and every page with its files
  gallery.css, gallery.js        shared by index.html and dev.html
  pages.json                     page list read by both galleries
  pages/<page-folder>/           th.html, en.html, wp/ (th/index.html, en/index.html, style.css, script.js)
  pages/etaxgo-404/              en.html, en-page-not-found.html, handoff/ (self-contained dev package)
  asset/
    etaxgo/brand/logo/           logo, favicon (not exported yet)
    <page-folder>-page/          one flat folder per page, e.g. etaxgo-404-page/
    index-thumbs/                gallery thumbnails (tools/index-thumbs.py, run by .github/workflows/thumbs.yml)
  fonts/                         Gofive .woff2 (4 weights)
  preview-fonts.css              local preview of Thrive font families (never paste into Thrive)
  legacy/                        old files, not used in production
docs/pages/  docs/guides/        notes (not deployed); docs/review-log.md (QA misses)
brief/                           content briefs as received (not deployed)
tools/                           handoff-check, contrast-check, clean-css, context-check, index-thumbs, inline-icons, wp-handoff (+ wp-pages.json)
tools/git-hooks/                 commit-msg, pre-push (enable: git config core.hooksPath tools/git-hooks)
.claude/agents/  .claude/workflows/   content-checker, visual-planner; content-to-page, qa-loop, page-review (run only when the user asks)
```

**Page folders:** `etaxgo-home`, `etaxgo-features-<name>`, `etaxgo-highlight-<name>`, `etaxgo-pricing`, … (same scheme as empeo). Assets: `asset/<page-folder>-page/`, flat, no `th/` `en/` subfolders. From a page: `../../asset/<page-folder>-page/hero-visual-01.webp`.

## Preview

`npx serve -p 3940 website` (or the `etaxgo` config in `.claude/launch.json`), then `http://localhost:3940/` for the review gallery (`/dev` for the dev view).

## Deploy checklist

1. **Page list:** every page in `website/pages/` has an entry in `website/pages.json`: `name` (what marketing calls it), `type` (`landing` | `system`), `status` (`review` | `changes` | `approved` | `live`, set by hand), `th` / `en` (path or `null`), `updated`, `change` (one line on what changed for the reviewer, or `""`), `thumbVersion`; optional `parent` + `sub` (a variant shown inside its parent's viewer). Thumbnails and `updated` refresh themselves: on every push to `main` the GitHub Action `thumbs.yml` recaptures each page whose HTML or `asset/<page-folder>-page/` changed and commits the image, `thumbVersion` and `updated` back (so a push deploys twice). Don't edit `thumbVersion` or `updated` by hand; set `status` and `change` when a page goes to review. Design-system pages are not in `pages.json` (user, 2026-11-30): the Design Library is linked from Dev Resources on `/dev`. The Ledger-vs-app and A/B directions pages were deleted on 2026-11-30.
2. A TH page has an EN page, and both are in the commit.
3. Preview TH and EN; TH/EN CSS parity.
4. No 404s, no Figma URLs.
5. `wp/` regenerated with `tools/wp-handoff.py`, never hand-edited.
