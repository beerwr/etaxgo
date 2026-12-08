# eTaxGo home page

## First build (2026-12-02)

- **Content source:** Claude Artifact "eTaxGo Website Redesign" (`claude.ai/artifact/MGNDbDvEGP9tHtK3JQByTA`), its `#home` view. The user asked for three separate pages from it: home (this page), [service](etaxgo-service.md) and [benefit](etaxgo-benefit.md) (user, 2026-12-02: "จาก artifact นี้ เราจะ build ใหม่ 3 page แยกกัน").
- **Design source:** the two newest highlight pages, [hidden cost](etaxgo-highlight-hidden-cost.md) and [e-Tax Invoice](etaxgo-highlight-e-tax-invoice.md). The full `<style>` of `etaxgo-highlight-hidden-cost/th.html` is copied in (Design System v2 tokens, components, centred photo hero with the `--hero-overlap` app window, stats, how, standards, FAQ, CTA endsheet). A shared block for these three pages is appended after it. All three pages carry that block unchanged, so a change to a shared component goes into all three.
- **Page exception: no navbar and no footer** (user, 2026-12-02: "navbar + footer แยกออกไม่ทำ"). The Artifact's header and footer are left out on all three pages.
- **Page exception: TH only** while iterating (CLAUDE.md rule 4). No `en.html` and no `wp/` until the user asks.
- **Folder:** `etaxgo-home` follows the CLAUDE.md naming. No `asset/etaxgo-home-page/` folder exists yet: every image is reused from the two highlight pages' asset folders (`hero-desk*.webp`, `app-screen-*-full.webp`). Copy them into the page's own folder before WordPress handoff.

### Sections (Artifact order)

1. Hero: the red horizontal eTaxGo logo (`asset/etaxgo/brand/logo/etaxgo-logo-horizontal.webp`, 44px tall, 40 tablet, 32 phone) above the H1; it replaced the badge "Service Provider Advanced 1 ใน 17 รายที่ ETDA รับรอง" (user, 2026-12-08). Then H1, lead, two CTAs (register, 30-minute demo), four checks. The visual is the hidden-cost page's real app window that rotates screens (rule 6: the Artifact's drawn invoice mock was not used).
2. Stats (10+ years, 100+ organisations and two more) with a trust line. The stats section has a visually hidden H2 so the outline does not jump from H1 to H3.
3. What is e-Tax Invoice (grey sheet): centred heading with the definition paragraph directly under it (centred from 1024, where it fits in 3 lines; left-aligned below 1024, where it runs longer: user, 2026-12-08), then a split. The "scanned PDF or plain email does not count" note was removed (user, 2026-12-08: "ไม่ชอบอันนี้"). Left: a real e-Tax Invoice (user, 2026-12-08, picked over the earlier 3D certificate illustration, which said "certified" but not "invoice", "electronic" or "paper"): the app's tax invoice on a phone (`asset/etaxgo-highlight-hidden-cost-page/ui-line-invoice.webp`, also used on the service page) always cropped by the bottom edge of the red `.vis-bg` panel, never shown whole (user, 2026-12-08: "ใช้ Crop design ด้านล่าง"; the phone is positioned absolutely so it cannot grow the panel), never wider than 272px because the source is only 549px wide (sharp at 2x; user, 2026-12-08: "ภาพไม่ชัด"; a 3x export, about 1650px wide, would be needed for 3x phones), with dark "XML" and "PDF/A-3" tags beside it, clamped at least 16px inside the panel (12 on phones). The panel is at least 440 tall and matches the requirements column from 1024, 380 on tablet, 300 on phones. The earlier certificate illustration moved to the service page's Supported documents card (`asset/etaxgo-service-page/doc-form-illustration.webp`). Right: the three requirements (บ.อ.01, CA, ETDA-certified provider) as a plain numbered list on the sheet, with no boxes or panel (user, 2026-12-08: "ไม่ต้องใส่กรอบ ไม่ได้ช่วย"): 48px red number circles, 20px titles, 16px descriptions, 32px between items, vertically centred beside the illustration.
3b. The four Revenue Department steps: their own white section (`#steps`, eyebrow "4 steps, all handled", H2 "eTaxGo ดูแลให้ครบ ทั้ง 4 ขั้นตอนที่กรมสรรพากรกำหนด"), grey cards like "Why start now", with no big step numbers (user, 2026-12-08: "ตัวเลขเอาออกเลย"). The heading-to-cards gap is the page standard (32 desktop, 48 phone); a leftover `margin-top:0` had made the cards crowd the heading (user, 2026-12-08: "ชิด card ล่างเกิน"). They were a subhead inside the grey sheet (user, 2026-12-08: "ควรแยกออกมา ไม่ได้อยู่ในพื้นเทา Improve proximity").
4. Why start now: three cards (cost from the first month, 2× deduction, government-scheme readiness). The first card links to the benefit page's calculator (`../etaxgo-benefit/th.html#calc`). Tablet (640–1023, user, 2026-12-04: "tablet ไม่โอเค", the 2-column grid left the third card alone): `.now-grid` puts one card per row, photo on the left (5fr, full height), text on the right (7fr). Cards are filled `--gray-50` (user, 2026-12-08: white cards were invisible on the white section).
5. Service Provider Advanced (ink sheet): intro paragraph in two balanced lines from 1024 (`.adv-lead`, max 880; user, 2026-12-08: "เว้นแปลก"), comparison table, then a note on eTaxGo's own certificate (user, 2026-12-08: "eTaxGo ให้บริการโดย Gofive ได้รับการรับรองจาก ETDA ระดับ Advanced", linking https://www.etda.or.th/edsp/69-021.html; it replaced the link to the ETDA provider list), three benefit cards. The three benefit cards under the table sit 40px below the note (was 48; 24 was tried and felt stuck to the table: user, 2026-12-08: "เว้นกับด้านบนหน่อย ติดกับ table มาก").
6. One system: the header, then the supported-document chips (the service page chips with a red Lucide icon on each; grey fill here because the section is white), then three feature cards. The chips moved here from their own "Supported documents" section, which was removed (user, 2026-12-08). The container is 1440 wide (not 1280) and the card visuals 16:10 (user, 2026-12-08: "max width น้อยไป card ratio ไม่สวย").
7. Why eTaxGo: certificate row, then six cards, with no hover effect (user, 2026-12-08: "ไม่ต้องมี Hover"). The row ends with the ATSI logo (user, 2026-12-08), `asset/etaxgo-home-page/security-atsi.webp`, cut from the supplied PNG with its white background removed by flood fill from the edges. The logos sit straight on the grey sheet with no white tiles (user, 2026-12-08: "logo ลบ BG ไม่ได้หรอ"), centred and wrapping on phones. The ETDA badge was the only logo with a baked-in background; a transparent copy is at `asset/etaxgo-home-page/security-etda-sp-advanced.webp` (the hidden-cost original is untouched).
8. Every sales channel (Artifact update, 2026-12-04; was "Latest updates" with dated news). The cards have no hover lift (user, 2026-12-08: "ไม่ต้องมี Hover"). heading "ขายที่ไหน ก็ออก e-Tax ได้ในระบบเดียว", four cards (Lazada, Shopee, ใบแจ้งหนี้, SFTP) No "ใหม่" badges. Each card opens with a mark (user, 2026-12-08: "ใส่ icon logo"): the Lazada and Shopee wordmarks at 26px tall, and a Lucide icon box plus label for ใบแจ้งหนี้ (`i-receipt`) and SFTP (`i-server`).
9. Price band "เริ่มต้นเพียง 990 บาท/เดือน" is the closing CTA (user, 2026-12-08). Below 1024 everything in it is centred (copy, buttons, trust row); under 640 the trust items stack icon above text (user, 2026-12-08: "align center เถอะ"). The service and benefit pages use the same band and rule. red `.vis-bg` background, white text, a second line "ทดลองใช้ฟรี หรือคุยกับผู้เชี่ยวชาญ 30 นาที…", a white trial button and an outlined "ขอ Demo 30 นาที" button, and the trust row (ETDA, ISO/IEC 27001, 10+ years). The ink CTA end sheet was removed.
10. FAQ, the last section, with the eyebrow "FAQ" (6 questions, one open at a time).

Phones (<640, user, 2026-12-08: "ต้องกำหนด max width"): hero and price-band buttons are capped at 320px (both centred) instead of running edge to edge.

### Left out of the Artifact

- Customer logo wall: there are no logo assets.
- "ดูแพ็กเกจทั้งหมด" and the Service Provider list page link: those pages don't exist yet. The ETDA note links to eTaxGo's own certificate page.

### Claims from the Artifact (confirmed by the user, 2026-12-04)

฿990/month starting price; "1 ใน 17 ราย"; ETDA certificate number สพธอ.69-021; the stats (10+ years, 100+ organisations); the 2× deduction for 1 Jan 2569 to 31 Dec 2570; CA cost about ฿3,000/year; the Lazada, Shopee, invoice and SFTP capabilities; ISO/IEC 27001 and 29110; phone 02-784-5855; `app.etaxgo.com` in the window bar.

### Line breaks

Thai lines are controlled with `.nb` groups. A space must sit between a Latin word that ends one group and the Thai group after it ("eTaxGo</span> <span class="nb">"), otherwise the words run together. "e-Tax" is kept inside one group wherever a line could break at its hyphen.

## Supporting-visual background (2026-12-02)

User, 2026-12-02: "อยากทำ BG visual ประมาณแบบนี้ section Building Blocks … แต่ทำสีให้เหมาะกับ eTaxGo แทน เวลาใส่พวก Visual ประกอบ" (reference: Venio `venio-features-marketing-automation`, `#steps` `.fv.dv`).

- `.vis-bg` is in the shared block of all three pages. Put it on any panel that holds a supporting visual (a real app capture or an illustration). Photo cards and the hero keep their own treatment.
- Recipe (user, 2026-12-02: "มันดูชืด ๆ ลองใส่สีอื่น … เช่นส้ม", "อยากให้ออกโทนแดงมากกว่า", a photo of a laptop with the macOS-style wallpaper: "เอาตามสีจอนี้ แต่ให้ปรับ vibrant ใหม่", then "ลองเพิ่มน้ำเงินฟ้าแซมไปด้วย ไม่เอาวงขาวๆ"): our own gradients, not the Apple image. Brand-red base (`#E8175A` → `#EB1C26` → `#C4161F`, 155°), a magenta-pink glow top left (`#F5338A`), a sky-to-blue glow fading through violet top right (`#5CC8FF` → `#3B82F6` → `#7C3AED`), an orange-to-amber dune bottom right (`#FFC93D` → `#FF9A1F` → `#FF5A1F`), and a fine white grain (`--grain`, an inline SVG noise tile, its `url(#n)` percent-encoded so `handoff-check` does not read it as a file). No white sheen ring. Radius `--panel-r`. Replaced a pale-pink-to-dark-red ramp (colour hid behind the screens) and an amber-to-red sweep (not red enough).
- The white UI on it gets a red-tinted shadow (`0 24px 48px` `#9B0F17` at 32%).
- Used on the service page's DocOne and reports panels (`.feat2__vis`). Padding 40 desktop, 24 tablet, 16 phone.

## Radius and card visuals (2026-12-02)

User, 2026-12-02: "หลายอัน round radius เยอะไป การ์ดไม่ได้ใหญ่มาก ทำให้ดูไม่สวย" and "มีแต่ Plain ไม่มีภาพประกอบทำให้งานดูไม่น่าสนใจ".

- **Radius follows card size** (shared block, all three pages): small cards (feature, standards, news, channels, flow columns) 16; wide panels (`--panel-r`: reqs, models, perks, roles, deliver, costcard, flow, `.vis-bg`, plus `.cmp` and `.calc`) 24 desktop, 20 tablet, 16 phone (were 40/32/24); inner rows, notes, FAQ items and chips 12. Full-width sheets keep `--sheet-r`.
- **Card visuals (`.cv`)**: a visual at the top of a card, in place of its icon box. Real material only (rule 6):
  - `.cv.vis-bg`: a real app screen on the red background, cropped from its top-left corner (`--w` sets the zoom, default 170%).
  - `.cv--phone.vis-bg`: a real LINE phone capture, cropped at the bottom.
  - `.cv--photo`: a photo.
- Where they are:
  - Home "Why start now": photos (`photo-docs`, `photo-usecase-compliance`, `photo-usecase-shop`).
  - Home "One system": real screens (dashboard, RD submissions, DocOne).
  - Home "Why eTaxGo": a certificate row (`.certrow`: ETDA Service Provider Advanced, RD Service Provider, ebXML, ISO/IEC 27001, 29110, 27701; centred wrap on phones). The ISO badges come from the hidden-cost page; the user confirmed they cover eTaxGo (2026-12-04).
  - Service channels: Shopee, Lazada and LINE wordmarks replace the icon on their cards.
  - Service delivery: the LINE tax-invoice phone and the RD submissions screen.
  - Service supported documents: photos (`photo-docs`, `photo-usecase-branches`, `photo-usecase-compliance`).
  - Benefit perks: `photo-docs` and the LINE request phone.
- **Full bleed (user, 2026-12-02: "รูปเล็ก ต้องขยายขึ้น ลด padding between ลง", then "visual ไม่ต้องมี padding ซ้ายบนขวา fill เต็ม"):** a card that starts with `.cv` drops its top padding and clips to its own corners (`:has(> .cv)`, `overflow:hidden`), and the visual pulls out by the card's side padding (`--cpx`: standards 28/20, feature3 32/24, perks and deliver 40/24 on phones). Heights (user, 2026-12-02: "height visual น้อยไปมาก มอง screen ไม่เห็น"): a screen visual is a 4:3 box (user, 2026-12-02: "ภาพ Visual อื่น ๆ ก็ขยาย height อย่าบีบ height", then "ใหญ่ไป" brought 5:4 back down) and the screen fills it from its top-left corner (`object-fit:cover`, left top, `--w` default 124%), starting 36px from the top and left (20 on phones), so it always reaches the right and bottom edges. Photos are 16:10 at every width. Deliver and perks 340 (300), with the LINE phone capture 320 wide (270 on phones, never wider than the panel minus 32) so the invoice is readable (user, 2026-12-02: "ขยายอีก ดูไม่ออก"); the capture keeps its own aspect (`align-items:flex-start`, after "อย่าบี้ UI สิ").
- Left plain on purpose: channel cards (no real image per item), how-it-works steps and the dark benefit cards (icons carry them).
- All images are reused from the two highlight pages' asset folders.

## Hero visual and headline (2026-12-02)

User, 2026-12-02: "home hero อยากได้เป็น Visual mockup pc มากกว่า", then "ขอเป็น laptop".

- The hero's rotating real app window sits inside a CSS-drawn laptop (`.hero__visual--lt` > `.lt`: dark lid `.lt__lid` with a camera dot, silver base `.lt__base` with a thumb notch, wider than the lid). Only the hardware is drawn; the screen content stays the real captures (rule 6). Max width 1240; the lid is inset 6.5% each side.
- Bezel and base scale down at 1023 and 639 so the screen stays as large as possible on phones.
- It still uses `--hero-overlap`, so the base sits over the top of the stats section.

User, 2026-12-02: "ดูเรื่องการตัดบรรทัดกับขนาดหน่อย อย่าให้เกิน 3 เอาแบบพอดี".

- The H1 never runs past 3 lines, and each line ends at a phrase:
  - From 1024 (2 lines): "ครบ จบ เรื่อง e-Tax Invoice ในระบบเดียว / กับผู้ให้บริการระดับ Advanced".
  - Below 1024 (3 lines): "ครบ จบ เรื่อง e-Tax Invoice / ในระบบเดียว กับผู้ให้บริการ / ระดับ Advanced".
  - The breaks are `<br class="h1br--m">` (below 1024) and `<br class="h1br--d">` (from 1024).
- Sizes fit the widest line (about 11.4em): 48 from 640 (52 from 1280), 28 on phones, 24 under 360. Before this it ran to 5 lines on phones at 34.
- Stats label "ปี ประสบการณ์ด้านเอกสารภาษีอิเล็กทรอนิกส์" is three `.nb` groups ("ปี ประสบการณ์", "ด้านเอกสาร", "ภาษีอิเล็กทรอนิกส์") so it wraps inside its column at 320 without leaving a word alone.

## Service Provider Advanced table (2026-12-02)

User, 2026-12-02: "Service Provider Advanced table ดูไม่รู้เรื่อง แก้ไข", then (rejecting a red-outlined table with stacked cards) "ไม่เอาแบบนี้ ยังอยากได้เป็น compare table ที่ดูง่ายอ่านง่าย ลองดู venio repo".

- Built as Venio's comparison grid (`venio-highlight-venio-vs-salesforce`, `.cmp-table`), renamed `.vcmp` so it does not collide with the hidden-cost `.cmp` (the benefit page still uses `.cmp`).
- No white box (user, 2026-12-04: "เอาออกมาวางบนพื้นสีน้ำเงิน"): the rows sit directly on the ink sheet, divided by `--c-inverse-border` hairlines (header divider white 24%).
- A wide topic column (white text), then two narrow centred columns (260 from 1024, 200 below): eTaxGo first, a red-tinted band (`rgba(235,28,38,.12)`, header `.22`) with rounded top and bottom ends, the white horizontal logo and "Service Provider Advanced" in `#FCA5A5`; then "Service Provider ทั่วไป" in white. Each answer is a 28px Lucide circle-check (`#4ADE80`) or circle-x (`#64748B`, not red: red is the brand colour here) with a short note under it: eTaxGo notes white, the others `--c-inverse-muted`.
- Under 640 (user, 2026-12-08: "ไม่ต้องมี Fill เทา เอาออกมาข้างนอกเลย ให้ Card 2 อันข้างใน compare กัน Text header description align left"): no header row. Each topic is a left-aligned heading straight on the ink sheet (no fill), with 32 between topics. Under it the two answers are two separate cards (white 6%, eTaxGo red 16%, card radius), each naming its provider, everything left-aligned. Side by side at every width (user, 2026-12-08: "ให้ card อยู่ข้างกันทุกขนาดเลย ย่อ text ได้"). Under 430 the cards tighten (padding 12, note 12/18, provider label 11, 20px marks); under 380 the `.nb` phrase groups may wrap between words, with `text-wrap:pretty` so no word is left alone (checked at 320).
- Divs with `role="table"`, `row`, `columnheader`, `rowheader` and `cell` keep it readable to screen readers.
- Notes are split into `.nb` groups so no word is cut or left alone (checked at 320 to 1440 by measuring each line).

## Radius scale (user, 2026-12-08: "review round corner entire page make it consistent", then "Keep the page scale")

Home, service and benefit follow the landing-page radius scale in `DESIGN.md` F3.1. The step icon boxes (were 12) and FAQ rows (were 12) were brought onto it.
- Sheet margins (home, service and benefit; user, 2026-12-08: "block div ใหญ่ที่แบ่ง sec อยากเพิ่ม margin อีก", briefly reverted, then restored): `--sheet-inset` is 40 on desktop, 32 on tablet and 12 on phones (was 24, 24, 8). It sets both the side margin of each grey, ink or red sheet and the gap between two sheets in a row. Inside a sheet on phones the container gutter is 24 (not 16) so visuals do not sit tight against the sheet edge (user, 2026-12-08: "อย่าให้ชิดขอบเกิน"). The highlight pages keep the old values.
- Radius (home, service and benefit; user, 2026-12-08: "round corner มีความไม่สม่ำเสมอ", then "card desktop round corner น้อยเกินถ้าเทียบกับกรอบนอก เพิ่มอีกหน่อย แล้วลดตาม responsive"): every surface follows the DESIGN.md F3.1 page scale, set in one block at the end of each page's CSS (`--panel-r`, `--card-r`, `--tile-r`). Desktop / tablet / phone: sheets including the red CTA band 48 / 32 / 24; visual panels (What, DocOne, delivery, comparison, calculator, service hero) 32 / 24 / 20; cards (steps, feature, model, perk, role) 24 / 20 / 16; screenshots inside a panel and FAQ rows 16 / 12 / 12 (FAQ rows are short; user: "คำถามที่พบบ่อย height น้อย ให้ Radius น้อยกว่านี้"). A visual at the top of a card (One system, Supported documents, Why start now) has no radius of its own: the card rounds its top corners and its bottom edge is straight (user: "ถ้าอยู่ใน card ด้านล่างไม่ต้องโค้ง").
