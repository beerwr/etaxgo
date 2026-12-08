# eTaxGo benefit page

## First build (2026-12-02)

- **Content source:** Claude Artifact "eTaxGo Website Redesign", its `#benefit` view. Built together with the [home](etaxgo-home.md) and [service](etaxgo-service.md) pages. Read the home note for the shared decisions: design source, the shared CSS block, no navbar and no footer, TH only.
- **Folder:** `etaxgo-benefit`. No `asset/etaxgo-benefit-page/` yet. It reuses `hero-paper-desk*.webp` and `ui-line-request.webp` from the hidden-cost page and `app-screen-{monthly,submissions,docone}.webp` from the e-Tax Invoice page.

### Sections (revised 2026-12-08)

1. Hero = calculator (user, 2026-12-08: "Cost calculator น่าเอามาวางแทน Hero"). Paper photo, badge, H1, and the lead "ใส่จำนวนเอกสารที่ออกต่อเดือน แล้วดูว่าเงินส่วนนี้ลดลงได้เท่าไหร่เมื่อเปลี่ยนเป็น e-Tax". No hero buttons and no "คำนวณต้นทุนเอกสารกระดาษของคุณ" heading. The calculator (`#calc`, max 1200) hangs over the perks sheet (`--hero-overlap` 96/120/160). The old cost card and the separate calculator section are gone. Calculator: the hidden-cost page's calculator, extended with the Artifact's four editable unit costs (paper 0.60, ink 0.50, storage 0.15, delivery 20.00 บาท per document) and a per-item breakdown. The document count is a text field synced with the slider (100 to 20,000). Typed values above 20,000 count in the totals while the slider stays at its end. Unit fields accept decimals and are reformatted to two places on blur. Labels are short ("ค่าจัดเก็บ", "ค่าจัดส่ง") so they fit at 320. Its heading is an `h2.calc__h`.
2. Tax benefits: the 2× deduction card and the sales-opportunity card, with a footnote to check with an accountant. No tag pills. The cabinet approval is part of the first card's description, not a separate line (user, 2026-12-08: "เล่าใน Description แทน"). Its visual is a large "2×" in the system display face (not Gofive, allowed by the user, 2026-12-08) over a two-bar comparison: general expenses 1×, e-Tax system 2×. It replaced `photo-docs` (a home duplicate).
3. Paper vs e-Tax comparison table.
4. Benefits by role: three cards with real app screens on `.vis-bg` (3:2, cropped from the top-left), not the office photos the home and service pages use: monthly summary (owners), Revenue Department submissions (accounting) and DocOne (shops). The container is 1440 wide. No footnote, and no asterisk on "3–5 วันต่อเดือน" (user, 2026-12-08).
5. Closing CTA: the Home page red band (`sheet price-band vis-bg`, eyebrow "Get started", white primary button, outlined demo button, trust row; centred below 1024 as on Home), replacing the ink endsheet (user, 2026-12-08).

### Known check result

`handoff-check` flags `p.calc__total` ("21,250 / บาท") as an orphan. The hidden-cost page triggers the same false positive: the number and unit are set apart on purpose.

### Claims from the Artifact (confirmed by the user, 2026-12-04)

The unit costs; the 2× deduction for expenses 1 Jan 2569 to 31 Dec 2570 (cabinet approval, law pending); Easy e-Receipt; "ปิดรอบบัญชีได้เร็วขึ้น 3–5 วันต่อเดือน"; ฿990/month.
- Sheet margins and the 24px in-sheet gutter on phones: as on Home (see [etaxgo-home](etaxgo-home.md)).
- The "2×" mark: the × is 0.85 of the 2 and sits on its baseline, not a small raised × (user, 2026-12-08: "x ใหญ่ขึ้นติดล่าง"). Radius audit: as on Home.
- The note "เงื่อนไขการใช้สิทธิ์เป็นไปตามประกาศของกรมสรรพากร ควรปรึกษาผู้สอบบัญชีของคุณก่อนใช้สิทธิ์" under the perks was removed (user, 2026-12-08).
