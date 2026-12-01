# eTaxGo hidden cost landing page

## Rebuild from the full Artifact (2026-11-27)

The first two builds missed most of the Artifact: its sections fade in on scroll and its audience tabs render on click, so the earlier read saw only the hero, the calculator note, and the online-store tab. The page was rebuilt after scrolling the whole Artifact and opening every tab.

- Content source: Claude Artifact `eTaxGo LP — Variant B (Story-led)`. Section order and copy follow it: hero → value strip → hidden cost (3 figures + slider calculator) → solutions (4 tabs, each with its own visual) → how it works (4 steps) → why eTaxGo (stats, standards, customer voices) → 3 steps to start → FAQ (6) → lead form → footer.
- Visual source: `website/pages/etaxgo-highlight-e-tax-invoice/th.html`. Its full CSS (Design System v2 tokens and components), nav, photo hero, reveal motion, FAQ accordion, dropdown, and lead-form validation are copied in; page-only styles are appended under `Page: etaxgo-highlight-hidden-cost`.
- Product visuals follow the real app in `new-etaxgo-main repo`: the hero window uses the labels of `apps/web` DocumentCountCard (ใบกำกับภาษี, ใบเสร็จรับเงิน, ใบลดหนี้ (CN), ใบเพิ่มหนี้ (DN)), DocumentTable columns, StatusBadge states (สำเร็จ, กำลังดำเนินการ) and colours. The LINE example uses the `apps/liff` RequestForm pattern (seller stripe, badge "ขอใบกำกับภาษีอิเล็กทรอนิกส์", บุคคลธรรมดา / นิติบุคคล toggle). Numbers and document numbers in the mockups are example data and labelled as such.
- Calculator: slider 100–20,000 documents (default 1,000), cost per document ฿1.25 (paper 0.60 + ink 0.50 + storage 0.15) plus ฿20 when "ส่งเอกสารให้ลูกค้าทางไปรษณีย์ / แมสเซนเจอร์" is ticked; shows month and year totals as in the Artifact.
- Lead form: Artifact fields (name, phone, company email, company, documents per month). The Artifact's volume options could not be read, so the reference page's options are used. The consent checkbox is replaced by the Design System's implied-consent line under the button, keeping the Artifact's wording and privacy-policy link. The form is not connected to a CRM; submit only shows the success state.
- Per-tab CTAs come from the Artifact where it shows one (online store, multi-company). The ERP and standards tabs had no visible CTA, so they use "ขอคำปรึกษาเรื่องการเชื่อมระบบ" and "ขอคำปรึกษาเรื่องมาตรฐาน".
- Unverified claims kept from the Artifact: starting price ฿990/month, 3–5 days/month, 10+ years, 100+ organisations, 1.5M transactions/month, 150M transactions, ISO/IEC 27001 and 29110, the Rocks Group quotes, contact 02-784-5855 and hello@etaxgo.com.

## Round 4 (2026-11-27)

- New photos made with Magnific (AI-generated, not real customer photos) in `website/asset/etaxgo-highlight-hidden-cost-page/`: `hero-paper-desk.webp` (desktop hero), `hero-paper-desk-mobile.webp` (mobile hero), `photo-paper-archive.webp` (hidden cost section).
- Icons added to the hidden-cost figures and the four stats.
- Stats moved out of the ink "why" block into their own section with the reference page's `.stats` design. Standards and the customer quotes became their own sections in the reference page's standards-card and voice-card designs.
- "เปลี่ยนมาใช้ e-Tax ได้ใน 3 ขั้นตอน" uses the reference onboarding design: ink sheet, document badges, numbered stepper.
- Footer removed (the reference page has none); FAQ is a plain section as on the reference page.

- **Icons (user, 2026-11-27):** every icon points to the repo Lucide files in `website/asset/icon/lucide/` (`--i:url(../../asset/icon/lucide/<name>.svg)`), like the e-Tax Invoice page; `tools/inline-icons.py` embeds them from those files as marked data URIs so the page also shows icons over file:// (user, 2026-11-27). No hand-written `data:` SVG.

## Round 5 (2026-11-27)

- Eyebrows follow the reference page: plain red English `.tx-eyebrow`, no pill or icon.
- Stats: icons removed, number + label only (reference `.stats`).
- Standards: empeo security-band design (empeo-highlight-payroll-outsourcing `.security`): centred heading and paragraph, then a row of marks. ISO/IEC 27001 and ISO/IEC 29110 badges are copied from the empeo assets; confirm they cover eTaxGo before publishing. ETDA and "อัปเดตตามเกณฑ์สรรพากร" have no logo file, so they are shown as text marks.
- Hidden cost: archive photo removed; the three figures are a short one-line strip and the calculator is the focus (bigger type and padding).
- CTA: a consultant photo was tried and removed at the user's request; the section has copy + form only.
- Icons are inlined as data URIs at build time so they show when the file is opened from disk.

## Solutions visuals (2026-11-27)

- Each tab: a real photo (the reference page's `photo-usecase-*.webp`) with the real product UI on top. Online store: the LINE/LIFF request mock (from `apps/liff` RequestForm). Accounting / ERP: crop of the real monthly summary screen + an API chip. Government standards: crop of the real "ส่งกรมสรรพากร" screen (pending / RD reply / approved / rejected). Multi-company: crop of the real dashboard with the company and branch switcher.
- UI crops live in `website/asset/etaxgo-highlight-hidden-cost-page/ui-*.webp`; they bleed off the right edge so the text stays readable. Visual column is 7/12 from 1024 px.
- Borders removed across the page (user, 2026-11-27): fills and soft shadows instead; form inputs keep their outline. The slider and checkbox are custom-styled with no border.
