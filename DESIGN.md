# eTaxGo Design System v2: follow the app

The home of every design rule for the eTaxGo marketing site. Values live only in `website/pages/design-system/tokens.css`; the live library with demos is `website/pages/design-system/index.html` (same section numbers as here). Component classes use the `tx-` prefix (Thrive-safe).

## 1. Rationale

**Direction (user, 2026-11-26): the website follows the eTaxGo web app** (`app.uat.etaxgo.com`), replacing the earlier "Official Ledger" proposal. A visitor who signs up should land in a product that looks like the site they came from.

- Taken from the app as-is: brand red and its hover/pressed, slate ink, `#F8FAFC` canvas, `#E5E7EB` borders, radius 8 (controls) / 10 (cards), card shadow `0 0 12px rgba(0,0,0,.1)`, red focus (border + 3px halo on inputs), 40px / 14px controls, pill badges with icons, red-underline tabs with count chips, money and document-number formats.
- Changed only where an app colour fails WCAG AA as text: green text `#00C291` (1.92) → `#047857`; danger `#EF4444` (3.76) → `#B91C1C`; red text under 24px `#EB1C26` (4.44) → `#C4161F`; table head text muted → ink.
- Marketing additions the app doesn't have: display/h1–h3 sizes, section rhythm (empeo spacing and layout), inverse ink surface for footer and one closing CTA band, link styles, figure frame for screenshots.
- Trade-off accepted: the site looks like a SaaS product rather than a distinctive editorial brand; distinction comes from the red, the logo and real screenshots.

## 2. Foundation

### F1 Brand

**F1.1 Logo.** Files in `asset/etaxgo/brand/logo/`: horizontal colour (default, on white/`#F8FAFC`), horizontal white (on ink or full red), stacked white, mark, app icons, favicons. Navbar height 28px. Minimum width: horizontal 96px, mark 20px. Clear space ≥ ½ the logo height. On photos, only on a white plate. Never recolour, stretch, rotate, shadow, outline, or retype the wordmark; the mark's gradient belongs to the logo only.

**F1.2 Color.** Components use only semantic `--c-*` tokens.
- Red `#EB1C26`: one primary CTA per section, the emphasised phrase in a heading, totals, icons in tint boxes. Never a section background on the web.
- Red text and links under 24px: `#C4161F` (6.03). Hover `#C4161F`, pressed `#9B0F17`.
- Sections alternate white and `#F8FAFC`; white cards sit on `#F8FAFC`.
- Text: `#0F172A` (17.85), `#475569` (7.58), muted `#6B7280` (4.83; 4.62 on `#F8FAFC`; never on `#F1F5F9`, 4.41). Disabled `#9CA3AF` only for disabled.
- Status text/background: success `#047857`/`#CCF3E9`, warning `#92400E`/`#FEF3C7`, danger `#B91C1C`/`#FEE2E2`, info `#1D4ED8`/`#DBEAFE`. Always with text, never colour alone.
- Inverse `.tx-inverse` (`#0F172A`): footer and one closing CTA band per page. Text white, secondary `#CBD5E1`, small `#94A3B8`, focus outline white.

**F1.3 Typography.** Gofive (stack `'Gofive','Noto Sans Thai',system-ui`), max 700, fixed sizes per breakpoint, no `clamp()`.

| Style | Desktop | Tablet | Mobile |
|---|---|---|---|
| display (hero H1) | 48/64 | 40/56 | 32/44 |
| h1 (section) | 40/56 | 32/44 | 26/36 |
| h2 | 32/44 | 26/36 | 24/34 |
| h3 24/32 · h4 20/30 (app title) · body-lg 18/28 · body 16/24 · sm 14/21 (app UI) · xs 12/18 · stat 28/36 | same at every breakpoint |||

- Headings 700 with `-.01em` from h2 up; buttons and labels 500–600; body 400.
- **Every number uses `font-variant-numeric: tabular-nums`** (Gofive digits are proportional by default).
- Running text ≤ `--measure` 680px; section descriptions and hero lead ≤ 560px; paragraph gap 16px, no first-line indent, no justify.
- Lists: bullets are 6px red dots; ordered lists use a number in a tint circle; feature lists use a green circle-check.
- Eyebrow: TH 14/21 600 red, no tracking or caps; EN 12/18 600 uppercase `.08em`.
- EN pages use the same sizes as TH; check EN at 320px (copy runs 20–30% longer); button labels ≤ 24 characters.

**F1.4 Links.** In running text `.tx-link`: `#C4161F`, 1px underline, offset 3px; hover `#9B0F17` with a 2px underline; no visited colour. "See more" links `.tx-more`: 14/600 red with an arrow that moves 3px on hover. External links: 14px external-link icon, `target="_blank" rel="noopener"`, and "(เปิดในแท็บใหม่)" for screen readers. On ink: white and underlined. Link text names the destination; never "คลิกที่นี่".

**F1.5 Iconography.** Lucide (from empeo, same as the app), 2px stroke, files in `asset/icon/lucide/`, coloured via CSS mask. Sizes: 16 (badges, links), 18–20 (buttons, menus), 22 inside a 44px tint box. Concept map: document `file-text`, receipt `receipt`, issued `file-check`, submit `send`, Revenue Department `landmark`, standard `shield-check`, buyer `users`, product `package`, report `chart-bar`, download `download`. Icon-only buttons need `aria-label`; decorative icons `aria-hidden`.

**F1.6 Illustration & imagery.** The main image type is a real app screenshot (F2.5). The 404 illustration set is used for errors and empty states. The app's mascot has no files or rules yet, so it is not used on the web.

### F2 Layout

**F2.1 Breakpoints.** mobile < 640 (`max-width:639px`), tablet 640–1023, desktop ≥ 1024, wide ≥ 1280. No other breakpoints. Check 320 · 390 · 640 · 768 · 1024 · 1440.

**F2.2 Spacing (empeo).** 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48 · 64 · 80 · 120 · 180 (`--sp-*`). In components: icon↔text 4–8, label↔input 6, between fields 16–20, card padding 24 (20 under 640). Section head: eyebrow→heading 8, heading→description 12, description→buttons 24, head→content 48.

**F2.3 Grid & cards per row (empeo).** `.tx-grid` + `--cols`; gap 24/20/16. 2 cards: 2/2/1. 3: 3/3 (1 if copy > 3 lines)/1. 4: 4 at ≥1280, 2×2 at 1024–1279 and tablet, 1 on mobile. 6: 3×2/2×3/1. Stat tiles: 4 per row, 2×2 on mobile. Max 4 text cards per row; equal heights; a short last row is centred.

**F2.4 Container, sections & nav.** Container `max-width:1280px; margin:0 auto; padding:0 var(--gutter)`; gutter 40 (16 under 640). Section padding 180/120/80. Sticky navbar, white with bottom border, height `--nav-h` 72 (64 under 1024); every anchor target gets `scroll-margin-top: var(--scroll-offset)` (96/88). No gradients, no dividers between alternating sections. Footer on ink with the white logo.

**F2.5 Media ratios & screenshots.** 16:9 screenshots and video, 4:3 feature-split visuals, 1:1 icons/logos, 1200×630 social share. Screenshots go in `.tx-figure`: radius 10, card shadow, no fake browser chrome, 12px muted caption. Screenshots are real app exports with clean sample data: no real customer names, no test data (e.g. "SMOKE T01 Buyer"), no popups.

### F3 Style

**F3.1 Radius (app).** xs 4 checkbox · md 8 button, input, tile, tag, segmented · lg 10 card, table, modal, figure · xl 16 large hero panel · round badge, count, radio, avatar. Buttons are not pills.

**F3.2 Borders & elevation.** Cards, tables and lists: `--shadow-card`, no border, on `#F8FAFC`. Inside a card (tiles, inputs, row dividers): 1px `#E5E7EB`, no stacked shadows. Linked card hover: `--shadow-hover`, no lift or scale. `--shadow-float` menus, popovers, toasts; `--shadow-overlay` modal, drawer.

**F3.3 Motion.** 120ms hover/press/colour · 180ms tabs, toggles, card shadow · 280ms modal, drawer, reveal. `--ease-out` for entering, `--ease-in-out` for moving. Animate only opacity, transform, colour, shadow. `prefers-reduced-motion`: durations 0, looping animations (spinner, shimmer) off. No bounce.

**F3.4 Layers.** `--z-sticky` 10 · `--z-nav` 50 · `--z-menu` 60 · `--z-overlay` 100 · `--z-toast` 200. No raw z-index numbers.

### F4 Quality

**F4.1 States & focus.** Every interactive component has each relevant state:
- hover: red button → `#C4161F`; white button → `#F8FAFC` + `#CBD5E1` border; linked card → hover shadow.
- pressed: red → `#9B0F17`; others → `#F1F5F9`.
- focus-visible: buttons, links, tabs 2px `#EB1C26` outline, offset 2; inputs red border + 3px `rgba(235,28,38,.12)` halo (app); white outline on ink.
- disabled: `#F1F5F9` background, `#9CA3AF` text, `not-allowed`; never opacity.
- loading: same size, spinner, `aria-busy`; tables use skeleton rows.
- error: danger border + halo + icon + a message that says how to fix; `aria-invalid` + `aria-describedby`.
- selected: tab/segmented `#C4161F` text with red underline or red outline + tint; table row tint.
- empty: icon + title + one-line reason + action.

**F4.2 Accessibility.** WCAG 2.2 AA: text 4.5:1, large text and UI boundaries 3:1. Never change brand colours to pass; report the ratio and the user decides. Targets ≥ 44×44 (40px and 32px buttons need spacing to reach 44). One `<h1>`, no skipped levels; every `<img>` has alt, width, height. Run `python3 tools/contrast-check.py <page>` before handoff.

**F4.3 Thai line breaks (empeo).** No single word on the last line; last line ≥ 30% of the longest, also per `<br>` segment. Wrap unbreakable phrases in `.nb` (กรมสรรพากร, e-Tax Invoice, amounts with units, dates); use `<wbr>` and `.br-mob`. Checked by `tools/handoff-check.py`.

**F4.4 Numbers, dates & money (app formats).**

| Item | TH | EN | Rule |
|---|---|---|---|
| Money in tables, summaries | ฿16,258,713.50 | same | ฿ first, no space, always 2 decimals, right-aligned |
| Plan price | ฿1,290 /เดือน | ฿1,290 /month | no decimals; line below: "ราคายังไม่รวม VAT 7%" |
| Money in a sentence | 1,290 บาท | THB 1,290 | words, not ฿ |
| Tax labels | VAT 7% · ยอดก่อน VAT · รวมทั้งสิ้น | VAT 7% · Subtotal · Total | app wording |
| Date | 26 พ.ย. 2569 · 26 พฤศจิกายน 2569 | 26 Nov 2026 · 26 November 2026 | TH พ.ศ., EN ค.ศ., no leading zero, never 26/11/2026 on the web |
| Month, range | พฤศจิกายน 2569 · 1–30 พ.ย. 2569 | November 2026 · 1–30 Nov 2026 | en dash, no spaces |
| Time | 14:30 น. | 14:30 | 24-hour |
| Tax ID | 0-1234-56789-01-2 · สาขา 00000 | same | 13 digits grouped 1-4-5-2-1, 5-digit branch; examples are fictitious |
| Document no. | TIV20261100121 | same | as the app issues it, no hyphens |
| Counts | 277 ฉบับ · 1.2 ล้านฉบับ | 277 documents · 1.2M | Arabic digits, comma thousands, space before Thai unit; ล้าน/M only in stats |
| Phone | 02-123-4567 | +66 2 123 4567 | the company's real numbers only |

Number columns right-aligned with the unit in the header. Screenshots may show the app's own date formats.

**F4.5 Glossary.**
- **eTaxGo** (never Etaxgo, E-TaxGo, eTax Go).
- The scheme name **e-Tax Invoice & e-Receipt** exactly.
- **ใบกำกับภาษีอิเล็กทรอนิกส์ (e-Tax Invoice)** and **ใบรับอิเล็กทรอนิกส์ (e-Receipt)**: Thai with the English in brackets the first time on a page, then the English is fine.
- Document types use the app's tab names and codes: ใบแจ้งหนี้ INV, ใบกำกับภาษี TIV, ใบเพิ่มหนี้ DN, ใบลดหนี้ CN, ใบเสร็จรับเงิน RCT.
- **กรมสรรพากร** (The Revenue Department): "สรรพากร" is fine after the first mention; never "RD" to customers.
- **สำนักงานพัฒนาธุรกรรมทางอิเล็กทรอนิกส์ (สพธอ.)** the first time, then สพธอ./ETDA.
- Tax terms:
  - เลขประจำตัวผู้เสียภาษี in forms, เลขผู้เสียภาษี in prose;
  - ภาษีมูลค่าเพิ่ม (VAT);
  - ภาษีหัก ณ ที่จ่าย.
- ลายมือชื่อดิจิทัล and ใบรับรองอิเล็กทรอนิกส์.
- ผู้ซื้อ/ลูกค้า and สินค้า, as in the app's menus.
- Royal Institute spellings:
  - อีเมล, แพ็กเกจ, ซอฟต์แวร์;
  - แอป, เว็บไซต์;
  - อัปโหลด, ดาวน์โหลด, คลิก.
- CTA wording: เข้าสู่ระบบ, ทดลองใช้ฟรี, ขอใบเสนอราคา. Labels are verbs of at most 3 words.

**F4.6 Images & assets.** Procedure in `docs/guides/images-and-assets.md`: WebP exported at 3× from Figma, `asset/<page>-page/`, favicon and self-contained SVG illustrations excepted.

**Next (not written yet):** voice & tone, illustration style, trust marks (need proof sources), full icon-to-concept map. **Not doing:** dark mode, chart palette, performance budget.

## 3. Components

### C1 Button `.tx-btn` + `--primary | --secondary | --ghost | --danger` + `--sm | --lg | --icon`
- Heights 32 / 40 (default, as the app) / 48 (hero, CTA band). Radius 8, 14px/600 (16px at lg).
- One red button per section. The second action is a secondary button: white, with a `#E5E7EB` border.
- Icons go before the label, except a forward arrow. Split button: `.tx-split`.
- On mobile, hero and CTA buttons are `min(280px,100%)` wide and stacked, with primary on top.
- White on `#EB1C26` at rest is 4.44, below AA for 14px; accepted as the app does (user, 2026-11-26). Hover 6.03 and pressed 8.49 pass.

### C2 Input & form controls `.tx-field` > `.tx-label` + `.tx-input` + `.tx-help` / `.tx-error`
- Inputs are 40px, radius 8, 14px, with a `#E5E7EB` border; the border turns `#CBD5E1` on hover.
- The `#E5E7EB` border is 1.24:1 against white, below the 3:1 of WCAG 1.4.11. It is accepted as the app has it (user, 2026-11-26); the visible label carries the field.
- Focus: red border plus halo. Error: danger border plus halo, and an icon message.
- Labels are always visible (14/500). Required fields get a red `*` and `required`.
- Validate on blur and on submit.
- Tax ID and amounts use `.tx-input--num` and `inputmode="numeric"`.
- Checkbox 18px, radius 4. Radio round. Checked state is red.

### C3 Card, tiles & section head
- `.tx-card`: white, radius 10, `--shadow-card`, padding 24. A fully linked card is an `<a>`.
- Card variants:
  - `--feature`: tint icon box, h3 18/28, text 14, then `.tx-more`.
  - `__head` / `__body`: for dashboard-style cards.
- `.tx-tiles` / `.tx-tile`: `#E5E7EB` border, radius 8, centred 28/700 tnum figure.
- `.tx-sum`: summary rows, with the total in red.
- `.tx-sechead`: eyebrow, h2 (one red `<em>` phrase allowed), then a description of at most 560px. Optionally `--center`.
- Example figures are fictitious. Real pages use sourced statistics only.

### C4 Badge, tag & alert
- `.tx-badge`: pill 24px, 12/500, optional 14px icon.
  - Variants: success / warning / danger / info / brand / neutral.
  - Document status: สำเร็จ success, รอ warning, ปฏิเสธ danger, ฉบับร่าง info, ยกเลิก neutral.
- `.tx-count`: tab counter. `.tx-tag`: removable filter chip, radius 8.
- `.tx-alert`: tinted, radius 8, with an icon. Use `role="alert"` only for errors.

### C5 Modal & drawer: native `<dialog>` + `showModal()`
- Modal ≤ 520px wide, radius 10. Drawer opens from the right, ≤ 440px wide (full screen on mobile).
- Structure: head (title and close button), body, foot (secondary button left, primary right; on mobile the primary is on top).
- Esc and a click on the scrim both close it. Closing returns focus to the button that opened it.

### C6 Navbar, tabs & segmented
- `.tx-nav`: sticky, `--nav-h`, logo 28px. The current page has `aria-current` and a 2px red underline. Below 640 it collapses to a menu button.
- `.tx-tab`:
  - Selected: `#C4161F` text, 2px red underline, tinted count.
  - Follows the ARIA tabs pattern (roving tabindex, arrows, Home/End). Scrolls horizontally when it overflows.
- `.tx-seg`: 2–4 options. The selected option has a red outline, a tint and red text.

### C7 Data table & list row
- `.tx-table-wrap` is a card that scrolls horizontally; the page itself never scrolls sideways.
- Header: 44px, `#F1F5F9` background, ink 13/600, no capitals.
- Rows: 56px with `#E5E7EB` dividers. Hover `#F8FAFC`. A selected row is tinted and has `aria-selected`.
- Amounts are right-aligned and tnum. Dates follow F4.4.
- States:
  - Loading: 3 skeleton rows.
  - Empty: `.tx-empty`.
  - Error: an alert with a retry link.
- `.tx-list` / `.tx-list__row`: icon, title and meta, then a trailing icon. Rows sit inside a card.

## 4. Open decisions (user)

1. **The app's own dates are mixed.** Card headers use พ.ศ.; tables use `25/11/2026`. The web uses F4.4 only. Raise this with the app team if one format is wanted everywhere.
2. **404 hover colour.** The shipped 404 handoff uses `#C71F22` on hover; the brand hover is `#C4161F`. Change it only when the handoff is next touched.
3. **Logo SVG.** The logo arrived as PNG only and has been converted to WebP. A vector SVG is still wanted, as is a colour version of the stacked logo.
