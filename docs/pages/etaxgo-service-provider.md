# eTaxGo Service Provider page

Status: review (user, 2026-12-10)

## First build (2026-12-08)

- **Content source:** Claude Artifact "eTaxGo Website Redesign", its `#service-provider` view (user, 2026-12-08: "ใน artifact น่าจะมี service provider page ด้วย build หน่อย"). The shared decisions (design source, shared CSS block, no navbar and no footer, sheets, radius) are in the [home note](etaxgo-home.md).
- **Folder:** `etaxgo-service-provider`. Body class `pg-sp`; page-only CSS is the "Service Provider page (pg-sp …)" block at the end of the style sheet. No `asset/etaxgo-service-provider-page/` yet: it reuses the Home ETDA badge and the security logos.
- **EN and `wp/`:** see "EN and wp/" below. Last synced with TH on 2026-12-16.
- **Copy:** the Artifact's text, with the middle dot dropped from the hero badge ("Service Provider Advanced (EMG)").
- The "What is a Service Provider" section uses the id `about`, not `what`, because Home's `#what` rules are in the shared CSS.

### Sections

1. **Hero:** near-white background (`#F8FAFC` fading to white), with no photo or dark scrim. From 1024 it has two columns: the copy on the left, aligned left, and the badge on the right (user, 2026-12-08: "ลอง Design 2 column แล้ว bg ด้านบนเอาออก พื้นหลังขาวแทน"). Below 1024 the copy is centred and the badge sits under it. The h1 is three lines: "eTaxGo ผู้ให้บริการ e-Tax" / "ระดับ Advanced" (red) / "ที่ได้รับการรับรองจาก ETDA". The badge is red text on `--red-50`, and the secondary button is white with a border. The buttons are "คุยกับผู้เชี่ยวชาญ" (primary, the demo booking) and "หนังสือรับรอง สพธอ.69-021" (secondary, file-check icon), which opens the certificate PDF `https://www.etda.or.th/edsp/69-021.pdf`. The certificate button replaced "ตรวจสอบรายชื่อบนเว็บไซต์ ETDA" (user, 2026-12-08). The hero container is 1280 wide at most, so its edges line up with the sections below (user, 2026-12-16: "ปรับเป็น 1280"; it was 1440). The page CSS overrides the shared dark-hero rules under `.pg-sp .hero` at the end of the style block.
   - The visual is the glass shield badge from the marketing draft `etaxgo-Web-final-embedded.html`, markup and CSS unchanged (`.trophy-panel`, `.badge`; user, 2026-12-16: "ใช้ element ตาม draft ใหม่", then "ยังไม่ตรงตาม draft visual เอาตาม 100%" after a flat-colour version). It replaced the round seal. It keeps the draft's gradients, red light, glint and floor shadow, and the hero keeps the draft's `#F8FAFC` to white background: this hero is the only exception to the no-gradient rule (see [etaxgo-home](etaxgo-home.md)).
   - The message is "ผู้ให้บริการที่ ETDA รับรอง ระดับ Advanced", not "1 ใน 17" (user, 2026-12-08: "ไม่ต้องเน้น 1 ใน 17"). The "17 providers" point stays in the "New standard" section.
   - It sways 20° each way and floats a little; it stays still under `prefers-reduced-motion`. Under 640 it is scaled to 72%. The hero clips sideways overflow, because the light behind the badge is 520 wide.
   - The text centred under the badge has no label above it and no badge chip (user, 2026-12-08: "ฝั่ง Text ยัง"). It has two lines, "ผู้ให้บริการที่ ETDA รับรอง" and "ระดับ Advanced" (bold), both the same size: 28px, 20px on phones (user, 2026-12-08: "ระดับ Advanced size เท่าด้านบน"). The certificate link moved out of the panel into the hero's secondary button (user, 2026-12-08).
   - Both lines are 18px below 380.
   - The hero lead is a single sentence: "ดูแลเอกสาร e-Tax ให้ครบ ตั้งแต่จัดทำจนถึงเก็บรักษา โดยคุณไม่ต้องขอใบรับรองเอง".
   - It illustrates the facts only. It is not a copy of an ETDA document and carries no official ETDA mark.
   - Nothing hangs over the hero edge: `--hero-overlap` is 0 on this page.
   - The page ends on the red band, with the same `--sheet-inset` margin below it as Service (user, 2026-12-08: "margin bottom หายไป").
2. **What a Service Provider is:** a centred heading and paragraph, then "หน้าที่ที่ eTaxGo ทำแทนคุณ" with the 4 duties placed around the eTaxGo mark, arrows running clockwise (`.cycle`, `.duties`, from the marketing draft; user, 2026-12-16: "1 กับ 3"). It replaced the horizontal stepper. Below 1024 the mark sits on top and the duties are one list. The arrows stay still under reduced motion.
   - The gap from the hero to this section is clearly larger than the gaps inside it (proximity): 152 on desktop, 128 on tablet, 96 on phone, against 40–56 inside (user, 2026-12-08: "Proximity หน่อย เว้นกับอันบนเพิ่ม").
3. **New standard (grey sheet):** 4 provider-type cards (`.sp-types`): e-Filing, e-Stamp, EMD and EMG.
   - The lead is 760 wide from 1024, so it takes 3 lines on desktop (user, 2026-12-08: "เพิ่ม max width ขยายให้เหลือ 3 บรรทัด desktop").
   - EMG is ours. It has a red ring, a red code pill, and one line at the bottom in place of the count: "eTaxGo คือ 1 ใน 17 บริษัทในไทยที่ ETDA รับรองมาตรฐาน EMG" (user, 2026-12-08).
   - The cards are 4 across on desktop, 2×2 on tablet and 1 column on phones.
4. **Compare (ink sheet):** Home's `.vcmp` table, with the column subtitles "ผู้ให้บริการจัดทำและนำส่งข้อมูล (EMG)" and "ผู้ให้บริการนำส่งข้อมูล (EMD)".
   - Below it is "ทำไมต้องเลือกผู้ให้บริการระดับ Advanced", with 4 `.dk-grid--4` cards: 4 across on desktop, 2×2 on tablet.
5. **Security and standards:** Home's `.certrow` logos (the ETDA logo links to the certificate PDF, as on Home), then 6 feature cards.
6. **4 steps to start (grey sheet):** `.how` cards: บ.อ.01, choose a CA, set up and connect, start issuing.
7. **FAQ:** 4 questions.
8. **Closing CTA:** the red `price-band`, as on Service and Benefit.

### Responsive (review 2026-12-08)

- **1024–1279 (small desktop):** hero columns 1.2fr / 1fr with a 48px gap and h1 at 40/56, so the h1 clears the badge and both hero buttons stay on one row. The type cards (`.sp-types`) and the four "why" cards (`.dk-grid--4`) go 2 × 2 in this range; four across overflowed. Four across starts at 1280.
- **`.keep` (page class, always `white-space:nowrap`, unlike `.nb` which wraps under 380):** used on short Thai words that the browser was splitting mid-word: ต่างกันอย่างไร, ได้ทันที, ส่งมอบ, อยู่ที่ eTaxGo, ระดับสูง, ตามข้อกำหนด, เอกสารแต่ละใบ, ตลอด 24 ชม.
- Checked at 320, 390, 640, 768, 1024, 1152, 1279, 1440: no sideways scroll, no text outside its card, zero orphans.

### EN and wp/ (2026-12-08)

- EN is generated by `tools/etaxgo-service-provider/build_en.py` (TH/EN pairs; wording shared with Home, such as the compare table, certificate alts and CTA trust list, reuses Home's English). After any TH change, re-run it.
- The script also wraps every hyphenated word inside `<main>` (e-Tax, e-Receipt, Advanced-level, data-submission…) in `.keep`, so English never breaks at a hyphen.
- English wording choices: ขมธอ. 35-2567 → "ETDA Recommendation 35-2567"; สพธอ.69-021 → "ETDA certificate 69-021"; dates in CE (1 April 2025, November 2026); the CTA heading is "Run e-Tax with a provider certified at Advanced level" (the literal "Advanced-level provider" left "provider" alone on the last line at 320).
- `wp/` wrapper `.esp-page`, keyframe prefix `esp`. Generated by `tools/wp-handoff.py`; checked against the standalone page at 390, 1024 and 1440 (identical heights, no errors).
- **Hero badge contrast (accepted by the user, 2026-12-16: "คงตาม draft"):** "ETDA Certified" 10px 3.57, ribbon number 13px 3.76, stars 9px 2.61 (decoration). Below AA 4.5; kept as in the draft, do not change. The certificate name and number are also in the button next to it.

### Claims

Confirmed earlier, on Home (2026-12-04):
- 1 ใน 17
- สพธอ.69-021
- CA about ฿3,000/year
- ISO/IEC 27001 and 29110
- 1.5M transactions a month

Taken from the Artifact and not yet confirmed by the user:
- "EMD ได้รับการรับรอง 2 ราย"
- the new standard starting on 1 เม.ย. 2568
- the e-Filing and e-Stamp provider types
- signing XAdES/PAdES through an HSM
- "24 ชม."
