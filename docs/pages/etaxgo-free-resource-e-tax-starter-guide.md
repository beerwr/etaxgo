# etaxgo-free-resource-e-tax-starter-guide — Free Resource: e-Tax Starter Guide

Status: review (user, 2026-12-10)

`website/pages/etaxgo-free-resource-e-tax-starter-guide/th.html` (TH only, no EN by decision: see "No EN" in the VAT guide note). Built 2026-12-09 on branch `etaxgo-landing-pages`.

- **Planned live path:** `https://www.etaxgo.com/free-resource/e-tax-starter-guide/` (canonical, from the source Artifact).
- **Source:** the user's Artifact "e-Tax Starter Guide", which has the same structure as the VAT guide Artifact.
- **Built from the VAT guide page with the content swapped.** The layout, the empeo form modal, the cuts and the line-break rules all live in `docs/pages/etaxgo-free-resource-vat-guide.md`, and they apply here unchanged:
  - no back link, footer or meta row;
  - no repeat download button;
  - the empeo modal;
  - where the lead goes is left to dev.

## What differs from the VAT guide page
- **Tags:** e-Tax Invoice (red), e-book, ภาษาไทย.
- **H1:** "e-Tax Starter Guide", with the sub line "คู่มือเปลี่ยนจากใบกำกับภาษีกระดาษ สู่ e-Tax Invoice".
- **Lead:** "ใน 16 หน้า" was dropped, as on the VAT page.
- **Inside list:** the Artifact's middle dots were replaced with words, e.g. "ค่าพิมพ์ ค่าส่ง ค่าจัดเก็บ และเวลาของทีม".
- **Who:** เจ้าของธุรกิจ, ฝ่ายบัญชี, ฝ่าย IT.
- **อ่านต่ออีกเล่ม:** links to คู่มือ VAT ฉบับคนทำธุรกิจ at `/free-resource/vat-guide-for-business/`.
- **Modal:**
  - Heading "กรอกข้อมูลเพื่อดาวน์โหลด e-Tax Starter Guide".
  - `resource_id` is `etax-starter-guide`.
  - The download file name is `eTaxGo-e-Tax-Starter-Guide.pdf`.
  - `FILE_URL` is empty (TODO dev).

## wp/
- TH-only `wp/`, wrapper `.efs-page`, prefix `efs`. The rules and test results are in the VAT guide note, under "wp/".

## Images
- `asset/etaxgo-free-resource-e-tax-starter-guide-page/hero-visual.webp` is the e-Tax Starter Guide cover (398×566). `related-thumbnail.webp` is the VAT guide cover (400×566). Both come from the Artifact and are the same files the VAT page uses.
- **They are 1× files, so they look soft on retina screens.** Ask the designer for 3× exports.

## Claims to confirm
- The FAQ, trust cards and support hours are the same as on the VAT page, and need the same confirmation.
- The Time Stamp comparison and the "6 ขั้นตอน" count come from the Artifact.
