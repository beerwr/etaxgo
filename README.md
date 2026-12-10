# eTaxGo website

Design and preview repo for the **eTaxGo** marketing site (Gofive Co., Ltd.). Pages are hand-written HTML with no build tool or framework, Thai first. Each page is designed here, reviewed by marketing in the review gallery, then handed off to WordPress.

## Quick start

Requires Node.js.

```bash
npx serve -p 3940 website
```

- `http://localhost:3940/`: review gallery (the same page is the deployed root)
- `http://localhost:3940/dev`: dev view with Dev Resources (Design Library, `CLAUDE.md`, `pages.json`) and the files behind every page

Enable the git hooks once per clone (commit-message checks, and a push blocked until dead CSS is cleaned):

```bash
git config core.hooksPath tools/git-hooks
```

## Repo layout

```
website/                deployed as-is by Vercel
  index.html            review gallery for marketing
  dev.html              dev view (/dev)
  gallery.css, .js      shared by both galleries
  pages.json            page list read by both galleries
  pages/<page-folder>/  th.html, en.html, wp/ (WordPress handoff)
  pages/design-system/  Design Library and tokens.css
  asset/                images, one folder per page; index-thumbs/ for gallery thumbnails
  fonts/                Gofive .woff2
docs/pages/             decisions about each page
docs/guides/            how-to guides (content to page, images, handoff, WordPress)
docs/review-log.md      issues QA missed, and the checks they became
brief/                  content briefs as received
tools/                  Python helpers (thumbnails, handoff checks, contrast, dead CSS, WordPress export)
tools/git-hooks/        commit-msg and pre-push hooks
.claude/                agents and workflows for the content-to-page flow
.github/workflows/      thumbs.yml: refreshes gallery thumbnails
```

## Review gallery

`website/index.html` lists every page in `website/pages.json` as a card with its thumbnail, status, type, languages and last update. Clicking a card opens a full-screen viewer with Desktop / Mobile and TH / EN switches. A viewer URL (for example `/#etaxgo-highlight-hidden-cost-th`) can be sent straight to a reviewer.

To add a page or change a status, edit `website/pages.json`. The fields are listed in [CLAUDE.md](CLAUDE.md) (Deploy checklist). Set `status` and `change` by hand; leave `thumbVersion` and `updated` to the workflow.

| `status`   | Shown as     |
|------------|--------------|
| `review`   | รอรีวิว       |
| `changes`  | กำลังแก้      |
| `approved` | อนุมัติแล้ว    |
| `live`     | ขึ้นจริงแล้ว   |

## Thumbnails

Thumbnails refresh automatically. On every push to `main`, [`thumbs.yml`](.github/workflows/thumbs.yml) recaptures each page whose HTML or `website/asset/<page-folder>-page/` folder changed. It writes the new image, `thumbVersion` and `updated` date into `pages.json` and commits them back, which triggers a second deploy.

To recapture every page, open the **Actions** tab, choose **Refresh page thumbnails**, then **Run workflow**. To run it locally (Python 3 with `playwright` and `pillow`):

```bash
python3 tools/index-thumbs.py http://localhost:3940 [page-folder]
```

## Deploy

Vercel deploys `website/` on every push to `main` (see [`vercel.json`](vercel.json)). Before pushing a page, go through the Deploy checklist in [CLAUDE.md](CLAUDE.md).

## Where the rules live

| Topic | File |
|-------|------|
| Brand, folders, how we work, deploy checklist | [CLAUDE.md](CLAUDE.md) |
| Design rules and components | [DESIGN.md](DESIGN.md) |
| Token values | [`website/pages/design-system/tokens.css`](website/pages/design-system/tokens.css) |
| Decisions about one page | [`docs/pages/`](docs/pages/) |
| Images, handoff, WordPress | [`docs/guides/`](docs/guides/) |
