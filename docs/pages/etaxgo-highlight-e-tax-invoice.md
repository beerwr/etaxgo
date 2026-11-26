# eTaxGo e-Tax Invoice landing page

Lead-generation landing page: "ขอคำปรึกษาฟรี" form above the fold. TH only while iterating (`th.html`); no `en.html` or `wp/` yet.

## Source

Built 2026-11-26 from two drafts the user shared as claude.ai artifacts: "eTaxGo LP — Variant A (Form-first)" (`claude.ai/artifact/V87KfjXnB1aMkNteP3xQtN`) and "Variant B (Story-led)" (`claude.ai/artifact/3SN38dbivhGDFJ1KhZ2ySz`). The user asked to pick one; **A was chosen** because:
- B is built on fake product UI (a dashboard mock, a LINE chat mock, a multi-company panel, a code sample), which CLAUDE.md rule 6 forbids.
- B's cost calculator uses assumed unit costs (20 baht per document posted, and so on) with no source.
- A puts the form in the hero, which suits paid-traffic landing pages.

Copy is A's. B added two FAQ items: "e-Tax ต่างจากกระดาษอย่างไร" and "ข้อมูลปลอดภัยแค่ไหน".

Slug: `highlight` follows empeo's campaign landing pages; `e-tax-invoice` is the main search term.

## Decisions

- **Rebuilt on design system v2.** It uses the tokens and `tx-` components, not the drafts' own CSS or fonts. The drafts loaded Google Fonts; this page uses local Gofive only.
- **Section order:** hero with form (subtle) → stats (white) → use cases (subtle) → how it works with the Revenue Code sections (white) → standards (subtle) → testimonial (white) → onboarding (subtle) → FAQ (white) → closing CTA band and footer (inverse).
- **Hero padding is 80/64/40 at the top and 120/80/64 at the bottom.** The hero is shorter than the 180/120/80 section padding so the form stays above the fold.
- **Page exception: the navbar collapses to a menu button below 1024px, not 640px.** C6 says 640, but the 4 anchor links, the phone number and the CTA don't fit at 640–1023. Below 640 the nav CTA is hidden, because the form sits right under the hero copy.
- **Hero badge reads "ETDA · Service Provider Advanced".** The full agency name would overflow at 320px. The full name, "สำนักงานพัฒนาธุรกรรมทางอิเล็กทรอนิกส์ (สพธอ.)", first appears in the Standards section.
- **Line breaks:** `text-wrap: balance` on headings and short lines, and `pretty` on paragraphs (as empeo does), plus `.nb` on trailing phrases. `handoff-check` reports zero orphans at 320–1440.
- **The form is not wired to a backend.** It validates on blur and on submit (C2), shows a loading state, then a success alert. Developers must POST it to the CRM: see the `Dev:` comment in the script.

## Needs confirmation (user)

The following facts all come from the drafts and are unverified. C3 says real pages use sourced figures only, and trust marks need proof sources.
- **Stats:** 10+ years, 100+ organisations, 1.5M transactions per month, 150M total.
- **Certifications:** ETDA Service Provider Advanced, ISO/IEC 27001, ISO/IEC 29110.
- **Testimonial:** the Rocks Group quote and the customer's permission to use their name.
- **Price:** "เริ่มต้น 990 บาท/เดือน, 7 แผน". Does it include VAT? F4.4 needs "ราคายังไม่รวม VAT 7%" if it doesn't.
- **Contact details:** phone 02-784-5855, email hello@etaxgo.com, and the office address.
- **Privacy policy URL:** `https://www.etaxgo.com/privacy-policy/` is a guess.
