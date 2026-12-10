# etaxgo-free-resource-vat-guide — Free Resource: คู่มือ VAT ฉบับคนทำธุรกิจ

Status: review (user, 2026-12-10)

`website/pages/etaxgo-free-resource-vat-guide/th.html` (TH only, no EN by decision). Built 2026-12-09 on branch `etaxgo-landing-pages`.

- **Planned live path:** `https://www.etaxgo.com/free-resource/vat-guide-for-business/` (canonical, from the source Artifact).
- **Sources:**
  - The user's Artifact "คู่มือ VAT ฉบับคนทำธุรกิจ" supplied the content, the copy and the section order.
  - The empeo free-resource pages supplied the layout and the form pattern: `../empeo/docs/pages/empeo-free-resource-employee-assessment.md` and `empeo-free-resource.md`.
- **Sister page:** `etaxgo-free-resource-e-tax-starter-guide` is built from this page with the content swapped. The layout, modal and line-break rules here apply to both pages; its own note lists only what differs. Each page's "อ่านต่ออีกเล่ม" card links to the other: `/free-resource/e-tax-starter-guide/` and `/free-resource/vat-guide-for-business/`, both taken from the Artifacts' canonical URLs.
- **Visual system:** the site pages' system, not the Artifact's own CSS. That covers the tokens, `tx-` buttons and fields, the FAQ, and the red CTA band.

## No EN (user, 2026-12-09: "ไม่ทำ en")
- **Page exception:** neither free-resource page gets an EN version. `en` stays `null` in `pages.json`, and `wp/` is TH only. The e-books themselves are Thai only.
- **This overrides the CLAUDE.md deploy checklist item "A TH page has an EN page"** for these two pages only.

## What was cut from the Artifact (user, 2026-12-09)
- **The meta row under the download button is gone:** "ไฟล์ PDF 16 หน้า", "อัปเดต ธ.ค. 2569" and "ไม่มีค่าใช้จ่าย".
- **Other mentions of the file size and cost were dropped to match:**
  - The "PDF · 16 หน้า" tag is now "e-book".
  - The "PDF 16 หน้า" line under the ฟรี badge is gone.
  - The JSON-LD `numberOfPages` is gone.
  - The dialog sub line "ใช้เวลาไม่ถึง 1 นาที · ฟรี ไม่มีค่าใช้จ่าย" is gone.
  - The FAQ answer is now "ฟรีจริง ไม่มีเงื่อนไขการซื้อ …".
  - The lead no longer says "ใน 16 หน้า".
- **No footer (user).** There is no nav either: Thrive supplies the site header and footer, as on every eTaxGo and empeo page.
- **Copy rules applied:** middle dots were replaced with words, and "ครับ" was dropped from the FAQ answers, matching the other FAQs.

## Layout
- **Hub header (empeo pattern):**
  - Gift icon plus "Free Resources" in red, at h2 size. It is a `<p>`; the H1 is the book title.
  - One line of description, then a 1px rule.
  - **No "← Resource Library" back link (user, 2026-12-09: removed).**
- **Main, desktop (≥1024):** a grid of 1.05fr and 1fr, gap 48 (40 at 1024–1279).
  - **Left: the cover stage, sticky at top 32.**
    - A pink gradient panel from the Artifact, aspect 1:1.04.
    - The cover is tilted −4°.
    - An ink "ฟรี" disc sits bottom right.
  - **Right: the title card, then three unboxed blocks.**
    - The title card: tags, H1 with a sub line, lead, and a full-width 56px "ดาวน์โหลดฟรี".
    - The blocks: รายละเอียด, ภายใน e-book นี้มีอะไรบ้าง (red check list), เหมาะกับใคร (chips).
    - No second download button or "กรอกข้อมูลไม่ถึง 1 นาที" note after the blocks (user, 2026-12-09: removed as a repeat). The sticky bar covers phones and tablets.
- **Main, below 1024:** the stage comes first and stops being sticky.
  - Aspect 16:9 on tablet, so the download button lands at about 900px on a 768×1024 screen.
  - Aspect 4:3 on phones, so the button lands at about 814px on a 390×844 screen.
- **Sticky download bar below 1024:** cover thumb, title, button. It slides up once the main button has scrolled above the screen.
- **Sections after the main grid:**
  - "จากทีม eTaxGo": a grey sheet with 4 cards: ETDA, ISO/IEC 27001, PDF/A-3 with digital signature, and integrations.
  - "อ่านต่ออีกเล่ม": the e-Tax Starter Guide card.
  - FAQ: the site FAQ, one item open at a time.
  - The closing red band (`.price-band.vis-bg`):
    - Heading "พร้อมเปลี่ยนมาใช้ e-Tax แล้วหรือยัง?".
    - "ขอคำปรึกษาฟรี" goes to the same Calendio booking link as the other pages.
    - "โทร 02-784-5855".
- **Section padding:** 96 desktop, 80 tablet, 56 phone. This is a short lead-gen page, so it uses less than the site pages.

## Form modal (user, 2026-12-09: "modal ปรับให้เหมือนกับ empeo field เอาเหมือนกัน")
- **A 1:1 port of the empeo free-resource modal** (`../empeo/website/pages/empeo-free-resource-employee-assessment/th.html`, rules in its `docs/pages/` note). It replaced the Artifact's modal. Only the colours changed:
  - eTaxGo red instead of flame.
  - The eTaxGo `tx-btn--primary` instead of the empeo gradient button.
  - The send→check animation is recoloured `#EB1C26`.
- **Desktop:** a centred box of 560px that rises 40px as it opens. Esc, ✕ or a backdrop click closes it, and page scroll is locked while it is open.
- **Under 640:** a bottom sheet with a grabber.
  - Drag it down to close: past 25% of its height (max 120px), or a flick.
  - The heading is part of the drag zone.
- **Heading only:** "กรอกข้อมูลเพื่อดาวน์โหลดคู่มือ VAT ฉบับคนทำธุรกิจ". There is no cover thumbnail and no sub line.
- **Fields (empeo compact 44px, floating labels):** all four are required.
  - ชื่อ-นามสกุล.
  - ชื่อบริษัท.
  - อีเมลองค์กร and เบอร์ติดต่อ, 2-up on desktop.
- **Field behaviour:**
  - A green tick shows when a field is valid.
  - Errors come with an icon and a shake.
  - The email gets typo suggestions.
  - The phone auto-formats.
  - An alert shows when offline, and the button shows "กำลังส่ง…" while sending.
- **Cut from the Artifact's form to match empeo:**
  - the optional ตำแหน่ง and ใบกำกับภาษีต่อเดือน selects;
  - the marketing-consent checkbox;
  - the cross-sell for the e-Tax Starter Guide in the success view, along with its FAQ item;
  - the FAQ line "หากคุณติ๊กยินยอม".
- **Implied consent:** the `.legal` line under "รับฟรีทันที". **Dev: send `gdpr=1` with the lead.**
- **Success view:**
  - The send→check animation, then "ไฟล์พร้อมแล้ว!" and "ไฟล์เริ่มดาวน์โหลดแล้ว และเราส่งลิงก์ไปที่อีเมล … เรียบร้อยแล้ว".
  - There is no download button: the file starts by itself.
  - "แก้ไขแล้วส่งใหม่" returns to the filled form.
- **Tracking (`dataLayer`):** `resource_form_open` (with the `cta` that opened it), `generate_lead`, `resource_download` and `resource_cta_click`.
- **Where the lead goes is left to dev (user, 2026-12-09).** The page only validates the form and shows the success view after a 1s stand-in. It sends nothing and downloads nothing.
- **Dev TODOs:**
  - `FILE_URL` is empty, so nothing downloads yet.
  - POST the lead (name, company, email, phone, `gdpr=1`) to the endpoint dev chooses, and show the success view when it answers. The `TODO(dev)` comments in the script mark the spot.
  - The og:image.

## wp/ (2026-12-09)
- **Both free-resource pages have a TH-only `wp/`.** The generator config is in `tools/wp-pages.json`:
  - VAT guide: wrapper `.efv-page`, prefix `efv`.
  - e-Tax Starter Guide: wrapper `.efs-page`, prefix `efs`.
- **Two source fixes were needed so wp/ matches the standalone page.** Both are in both pages.
  - **Scroll lock:** the modal also sets `overflow:hidden` inline on `<html>`. wp/ drops `html` rules, so `html.is-locked` alone did nothing there.
  - **FAQ top padding:** this is the class rule `.tx-section.fr-faq{padding-top:0}`, not an inline style. wp/ makes section padding `!important`, and that beat the inline style (wp/ was 96/80/56px taller).
- **Checked against the standalone page in a test harness (body margin 0, `preview-fonts.css`):**
  - Page height matches exactly at 320, 390, 768, 1024 and 1440 on both pages.
  - Nothing overflows.
  - Every reveal block shows.
  - The fonts are the gofive-* families.
  - The modal works: open, validate, success, Esc, and scroll lock.
  - The FAQ works.
  - No script errors.
- **Not tested inside real WordPress/Thrive.**

## Images
- `asset/etaxgo-free-resource-vat-guide-page/hero-visual.webp` is the VAT guide cover (400×566). `related-thumbnail.webp` is the e-Tax Starter Guide cover (398×566). Both were taken from the Artifact as-is.
- **They are 1× files.** The desktop cover shows at about 300px, so it looks soft on retina screens. Ask the designer for 3× exports (1200×1698).

## Line breaks
- **In flex rows (buttons, FAQ questions) the text sits in one span, and buttons carry no `.keep`.** A `.keep` span directly inside a flex row becomes its own flex item and swallows the space beside it ("e-bookฟรีจริงไหม", user 2026-12-09).
- Phrases are grouped with `.nb`. Under 380px `.nb` wraps normally.
- `.keep` never wraps. It is used on:
  - every hyphenated Latin word (`e-book`, `e-Tax`), so it never breaks at the hyphen;
  - short closing phrases that would otherwise be left alone on a line at 320.

## Contrast (tools/contrast-check.py, 2026-12-09)
- White on the red button is 4.44. The user accepted this for button labels.
- The red band's text and its white focus ring are flagged at 1:1 because the tool cannot read the band's gradient. The text is white on red. Home has the same flags.

## Claims to confirm
- "เนื้อหาอ้างอิงข้อมูล ณ เดือนธันวาคม 2569" (FAQ) and the support hours "จ.–ศ. 09:00–18:00" come from the Artifact.
- The trust cards come from the Artifact: ETDA, ISO/IEC 27001, PDF/A-3, and the Shopee, Lazada and Excel integrations.
