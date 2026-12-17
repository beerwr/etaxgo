# -*- coding: utf-8 -*-
"""Build website/pages/etaxgo-benefit/en.html from th.html.

Same method as empeo (tools/empeo-customers/build_en.py): every Thai string outside the <style>
blocks is swapped for its English pair, so the <style> blocks stay byte-identical and TH/EN CSS
parity holds. Each pair must be found; any Thai left outside <style> fails the build.
TH is the source of truth: change th.html, then re-run:  python3 tools/etaxgo-benefit/build_en.py
"""
import os, re

S = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.abspath(os.path.join(S, '..', '..', 'website', 'pages', 'etaxgo-benefit'))
THAI = re.compile('[฀-๿]')

FLEX = re.compile(r'class="[^"]*\b(?:tx-eyebrow|tx-badge|tx-btn|faq-q|card-link)\b')

# Longest Thai string first, so a short pair never cuts into a longer one. English wording: docs/pages/etaxgo-*.md.
PAIRS = [
 ('<html lang="th">',
  '<html lang="en">'),
 ('<title>สิทธิประโยชน์ของ e-Tax: ลดต้นทุน และหักค่าใช้จ่ายได้ 2 เท่า | eTaxGo</title>',
  '<title>e-Tax benefits: lower costs and a 2x tax deduction | eTaxGo</title>'),
 ('<span class="nb">มาตรการที่คณะรัฐมนตรีเห็นชอบแล้ว</span> <span class="nb">สำหรับรายจ่ายตั้งแต่ <span class="nw">1 ม.ค. 2569</span></span> <span class="nb">ถึง 31 ธ.ค. 2570</span> <span class="nb">ใช้สิทธิ์ตามพระราชกฤษฎีกา</span><wbr><span class="nb">ที่ประกาศใช้</span>',
  'A measure approved by the Cabinet for expenses from <span class="nb">1 Jan 2026</span> to <span class="nb">31 Dec 2027</span>. Claim it under the Royal Decree once it is&nbsp;issued.'),
 ('<b class="perk-x__n">2<i>×</i></b><span class="perk-x__bars"><span class="perk-x__bar" style="--w:52%"><em>รายจ่ายทั่วไป</em><i>1×</i></span><span class="perk-x__bar is-hi" style="--w:100%"><em>ค่าระบบ e-Tax</em><i>2×</i></span></span>',
  '<b class="perk-x__n">2<i>×</i></b><span class="perk-x__bars"><span class="perk-x__bar" style="--w:52%"><em>Other costs</em><i>1×</i></span><span class="perk-x__bar is-hi" style="--w:100%"><em>e-Tax system fees</em><i>2×</i></span></span>'),
 ('<span class="hero__line"><span class="nb">เปลี่ยนเป็น e-Tax</span> <span class="nb">ลดต้นทุน</span></span> <span class="hero__line">และ<em><span class="nb">ได้สิทธิประโยชน์</span><wbr><span class="nb">ทางภาษี</span></em></span>',
  '<span class="hero__line">Switch to <span class="nb">e-Tax,</span> cut&nbsp;costs</span> <span class="hero__line">and <em>get tax&nbsp;benefits</em></span>'),
 ('ลูกค้าจะลดหย่อนภาษีจาก <span class="nb">Easy e-Receipt</span> ได้ <span class="nb">ต้องได้ e-Tax Invoice จากร้าน</span> <span class="nb">ธุรกิจที่พร้อมก่อน</span><wbr><span class="nb">จึงไม่เสียยอดขายช่วงโครงการ</span>',
  'To claim the <span class="nb">Easy e-Receipt</span> deduction, customers need an e-Tax Invoice from the store. Businesses that are ready first don’t lose sales during the&nbsp;scheme.'),
 ('<span class="calc__num"><input class="calc__field" id="docsNum" type="text" inputmode="numeric" autocomplete="off" value="1,000" maxlength="9" aria-describedby="benefit-calcNote">ใบ</span>',
  '<span class="calc__num"><input class="calc__field" id="docsNum" type="text" inputmode="numeric" autocomplete="off" value="1,000" maxlength="9" aria-describedby="benefit-calcNote">docs</span>'),
 ('<span class="ic i-calendar" aria-hidden="true"></span><span><b class="num" data-count data-cc data-pre="" data-suf="+ ปี" style="--to:10">10+ ปี</b>ให้บริการ e-Tax</span>',
  '<span class="ic i-calendar" aria-hidden="true"></span><span><b class="num" data-count data-cc data-pre="" data-suf="+ years" style="--to:10">10+ years</b>providing e-Tax</span>'),
 ('<span><span class="nb">ให้ผู้เชี่ยวชาญ</span><wbr><span class="nb">เลือกแพ็กเกจที่คุ้มที่สุด</span></span><span class="ic i-arrow-right" aria-hidden="true"></span>',
  '<span>Let an expert pick <span class="nb">the best-value&nbsp;plan</span></span><span class="ic i-arrow-right" aria-hidden="true"></span>'),
 ('ใส่จำนวนเอกสารที่ออกต่อเดือน <span class="nb">แล้วดูว่าเงินส่วนนี้ลดลงได้เท่าไหร่</span><wbr><span class="nb">เมื่อเปลี่ยนเป็น e-Tax</span>',
  'Enter how many documents you issue a month and see how much you save by switching to&nbsp;e-Tax.'),
 ('ค่าเริ่มต้นเป็นต้นทุนเฉลี่ยต่อใบ <span class="nb">ยังไม่รวมค่าแรงพนักงาน</span><wbr><span class="nb">และค่าเสื่อมราคาเครื่องพิมพ์</span>',
  'Defaults are average costs per document, not including staff time or printer&nbsp;depreciation.'),
 ('ทดลองใช้ฟรี <span class="nb">หรือให้ผู้เชี่ยวชาญช่วยประเมินความคุ้มค่า</span><wbr><span class="nb">จากปริมาณเอกสารจริงของคุณ</span>',
  'Start a free trial, or let an expert estimate the value from your real document&nbsp;volume.'),
 ('content="คำนวณต้นทุนเอกสารกระดาษของคุณ ดูสิทธิประโยชน์ทางภาษีเมื่อใช้ e-Tax และประโยชน์สำหรับผู้บริหาร ทีมบัญชี และร้านค้าออนไลน์"',
  'content="Calculate what paper tax documents cost you, see the tax benefits of e-Tax, and what it changes for owners, accounting teams and online stores."'),
 ('<img src="../../asset/etaxgo/brand/logo/etaxgo-logo-horizontal-white.webp" width="1102" height="282" alt="">e-Tax กับ eTaxGo',
  '<img src="../../asset/etaxgo/brand/logo/etaxgo-logo-horizontal-white.webp" width="1102" height="282" alt="">e-Tax on eTaxGo'),
 ('<span class="tx-badge"><span class="ic i-badge-check" aria-hidden="true"></span>สิทธิประโยชน์ของ e-Tax Invoice</span>',
  '<span class="tx-badge"><span class="ic i-badge-check" aria-hidden="true"></span>e-Tax Invoice benefits</span>'),
 ('<span class="nb">เลิกพิมพ์ เลิกส่ง</span> <span class="nb">เลิกค้นแฟ้ม</span> <em class="nb">งานเอกสารเบาลงทันที</em>',
  'No printing, no posting, no digging through files. <em>Paperwork gets lighter right&nbsp;away</em>'),
 ('พิมพ์หรือเลื่อนเพื่อใส่จำนวน<span class="nb">ใบกำกับภาษี/ใบเสร็จ</span><wbr><span class="nb">ที่ออกต่อเดือน</span>',
  'Type or drag to set how many tax invoices and receipts <span class="nb">you issue a&nbsp;month.</span>'),
 ('<span class="nb">ทุกคนที่เกี่ยวกับ</span><wbr><span class="nb">เอกสารภาษี</span> <em class="nb">ทำงานง่ายขึ้น</em>',
  'Everyone who handles tax documents <em class="nb">works more easily</em>'),
 ('<span class="ic i-badge-check" aria-hidden="true"></span><span><b>ETDA Service Provider</b>ระดับ Advanced</span>',
  '<span class="ic i-badge-check" aria-hidden="true"></span><span><b>ETDA Service Provider</b>Advanced level</span>'),
 ('<span class="tx-icobox"><span class="ic i-briefcase" aria-hidden="true"></span></span>เจ้าของกิจการและผู้บริหาร',
  '<span class="tx-icobox"><span class="ic i-briefcase" aria-hidden="true"></span></span>Owners and&nbsp;executives'),
 ('<span class="ic i-shield" aria-hidden="true"></span><span><b>ISO/IEC 27001</b>มาตรฐานความปลอดภัยข้อมูล</span>',
  '<span class="ic i-shield" aria-hidden="true"></span><span><b>ISO/IEC 27001</b>Information security&nbsp;standard</span>'),
 ('ตัดค่ากระดาษ ค่าพิมพ์ <span class="keep">ค่าส่ง</span> <span class="nb">และค่าเก็บเอกสารออกจากต้นทุน</span>',
  'Remove paper, printing, delivery and storage from your&nbsp;costs'),
 ('<span class="ic i-check" aria-hidden="true"></span>ค้นตามปี เดือน วัน <span class="nb">ในไม่กี่คลิก</span>',
  '<span class="ic i-check" aria-hidden="true"></span>Search by year, month or day in a few&nbsp;clicks'),
 ('<span class="tx-icobox"><span class="ic i-store" aria-hidden="true"></span></span>ร้านค้าออนไลน์และ SME',
  '<span class="tx-icobox"><span class="ic i-store" aria-hidden="true"></span></span>Online stores and SMEs'),
 ('<span class="tx-icobox"><span class="ic i-calculator" aria-hidden="true"></span></span>ทีมบัญชี',
  '<span class="tx-icobox"><span class="ic i-calculator" aria-hidden="true"></span></span>Accounting&nbsp;teams'),
 ('มั่นใจว่าเอกสารถูกต้องตามเกณฑ์สรรพากร <span class="nb">ลดความเสี่ยงเมื่อถูกตรวจ</span>',
  'Know your documents meet Revenue Department rules, with&nbsp;less&nbsp;risk in&nbsp;an&nbsp;audit'),
 ('<span class="nb">สิทธิประโยชน์ที่ธุรกิจได้</span> <em class="nb">เมื่อใช้ e-Tax</em>',
  'What your business gets <em class="nb">with e-Tax</em>'),
 ('<span class="ic i-check" aria-hidden="true"></span>ลายมือชื่อดิจิทัลที่ตรวจสอบได้',
  '<span class="ic i-check" aria-hidden="true"></span>Verifiable digital signature'),
 ('ค้นเอกสารย้อนหลังและ Export <span class="nb">ให้ผู้สอบบัญชีได้ในไม่กี่คลิก</span>',
  'Find past documents and export them for your auditor <span class="nb">in a few&nbsp;clicks</span>'),
 ('<span class="nb">เริ่มลดต้นทุนเอกสาร</span> <em class="nb">ตั้งแต่เดือนนี้</em>',
  'Start cutting document costs <em class="nb">this month</em>'),
 ('พร้อมทำงานกับคู่ค้าองค์กรใหญ่<span class="nb">และภาครัฐที่ต้องการ e-Tax</span>',
  'Ready to work with large companies and government agencies <span class="nb">that require e-Tax</span>'),
 ('<span class="ic i-check" aria-hidden="true"></span>สร้างและเก็บบนระบบออนไลน์',
  '<span class="ic i-check" aria-hidden="true"></span>Created and stored online'),
 ('เริ่มต้นเพียง <span class="nb"><span class="num">990</span> บาท/เดือน</span>',
  'From just <span class="nb"><span class="num">990</span> THB/month</span>'),
 ('รายละเอียดมาตรการ<span class="ic i-arrow-right" aria-hidden="true"></span>',
  'About the measure<span class="ic i-arrow-right" aria-hidden="true"></span>'),
 ('<span class="ic i-file-plus" aria-hidden="true"></span>การจัดทำและจัดเก็บ',
  '<span class="ic i-file-plus" aria-hidden="true"></span>Creating and storing'),
 ('<span class="ic i-check" aria-hidden="true"></span>DocOne ไม่จำกัดพื้นที่',
  '<span class="ic i-check" aria-hidden="true"></span>DocOne with unlimited storage'),
 ('<span class="ic i-file-text" aria-hidden="true"></span>ใบกำกับภาษีกระดาษ',
  '<span class="ic i-file-text" aria-hidden="true"></span>Paper invoices'),
 ('<span class="ic i-check" aria-hidden="true"></span>อีเมลหรือ LINE ทันที',
  '<span class="ic i-check" aria-hidden="true"></span>Email or LINE, instantly'),
 ('ไม่ต้องคีย์ข้อมูลซ้ำ <span class="nb">ดึงจากระบบที่ใช้อยู่ได้เลย</span>',
  'No double entry: pull data straight from the systems you already&nbsp;use'),
 ('ลูกค้าขอใบกำกับภาษีเองผ่าน LINE <span class="nb">ได้ตลอด 24 ชม.</span>',
  'Customers request tax invoices on LINE <span class="nb">24 hours a&nbsp;day</span>'),
 ('<span class="ic i-check" aria-hidden="true"></span>Export จากที่เดียว',
  '<span class="ic i-check" aria-hidden="true"></span>Exported from one place'),
 ('เห็นสถานะการส่งลูกค้าและสรรพากร<span class="nb">ครบในหน้าเดียว</span>',
  'See delivery to customers and the Revenue Department <span class="nb">on one&nbsp;page</span>'),
 ('<span class="ic i-calendar" aria-hidden="true"></span>ขอ Demo 30 นาที',
  '<span class="ic i-calendar" aria-hidden="true"></span>Book a 30-min demo'),
 ('ทดลองใช้ฟรี<span class="ic i-arrow-right" aria-hidden="true"></span>',
  'Start free trial<span class="ic i-arrow-right" aria-hidden="true"></span>'),
 ('<span class="ic i-clock" aria-hidden="true"></span>การค้นหาย้อนหลัง',
  '<span class="ic i-clock" aria-hidden="true"></span>Finding past documents'),
 ('<span class="ic i-archive" aria-hidden="true"></span>พื้นที่จัดเก็บ',
  '<span class="ic i-archive" aria-hidden="true"></span>Storage space'),
 ('ออกใบกำกับภาษีให้ออเดอร์ <span class="nb">Shopee และ Lazada</span>',
  'Issue tax invoices for Shopee and Lazada&nbsp;orders'),
 ('ต่อเดือน หรือ <b><span id="costYear">255,000</span> บาท</b> ต่อปี',
  'a month, or <b><span id="costYear">255,000</span>&nbsp;THB</b> a&nbsp;year'),
 ('<span class="ic i-send" aria-hidden="true"></span>การส่งให้ลูกค้า',
  '<span class="ic i-send" aria-hidden="true"></span>Sending to customers'),
 ('ลูกค้าได้รับเอกสารทันที <span class="nb">ไม่ต้องรอไปรษณีย์</span>',
  'Customers get documents instantly, <span class="nb">with no wait</span> <span class="nb">for the&nbsp;post</span>'),
 ('ต้นทุนเฉลี่ยต่อใบ (บาท)<span>ปรับให้ตรงกับธุรกิจของคุณได้</span>',
  'Average cost per document (THB)<span>Adjust to match your business</span>'),
 ('<span class="ic i-table" aria-hidden="true"></span>รายงานภาษีขาย',
  '<span class="ic i-table" aria-hidden="true"></span>Output tax report'),
 ('ปิดรอบบัญชีได้เร็วขึ้น <span class="nb">3–5 วันต่อเดือน</span>',
  'Close the books <span class="nb">3–5 days</span> faster each&nbsp;month'),
 ('ดูภาพรวมทุกบริษัทในเครือ<span class="nb">จากบัญชีเดียว</span>',
  'See every company in your group from one&nbsp;account'),
 ('พร้อมรับลูกค้า<span class="nb">ช่วงโครงการลดหย่อนภาษี</span>',
  'Ready for customers during the tax deduction scheme'),
 ('หักค่าบริการระบบ <span class="nw">e-Tax</span> <span class="nb">ได้ 2 เท่า</span>',
  '2x tax deduction on <span class="nb">e-Tax system fees</span>'),
 ('<span class="ic i-pen" aria-hidden="true"></span>การลงนาม',
  '<span class="ic i-pen" aria-hidden="true"></span>Signing'),
 ('<span id="costMonth">21,250</span><small>บาท</small>',
  '<span class="nb"><span id="costMonth">21,250</span><small>THB</small></span>'),
 ('เปรียบเทียบใบกำกับภาษีกระดาษ กับ e-Tax กับ eTaxGo',
  'Paper tax invoices compared with e-Tax on eTaxGo'),
 ('aria-label="เลื่อนเพื่อเลือกจำนวนเอกสารต่อเดือน"',
  'aria-label="Drag to choose documents per month"'),
 ('<span>ต้นทุนเอกสารกระดาษที่ลดได้ต่อเดือน</span>',
  '<span>Paper document costs you save each month</span>'),
 ('<span>ค่าจัดส่ง</span><b id="b-ship">20,000</b>',
  '<span>Delivery</span><b id="b-ship">20,000</b>'),
 ('<span>ค่าหมึกพิมพ์</span><b id="b-ink">500</b>',
  '<span>Printer ink</span><b id="b-ink">500</b>'),
 ('<span>ค่าจัดเก็บ</span><b id="b-store">150</b>',
  '<span>Storage</span><b id="b-store">150</b>'),
 ('<span>ค่ากระดาษ</span><b id="b-paper">600</b>',
  '<span>Paper</span><b id="b-paper">600</b>'),
 ('<span class="sr-only">หัวข้อ</span>',
  '<span class="sr-only">Topic</span>'),
 ('alt="ลูกค้าขอใบกำกับภาษีผ่าน LINE"',
  'alt="A customer requests a tax invoice on LINE"'),
 ('พิมพ์และเก็บเป็นแฟ้มกระดาษ',
  'Printed and kept in paper&nbsp;files'),
 ('จำนวนเอกสารและต้นทุนต่อใบ',
  'Documents and cost per document'),
 ('ไปรษณีย์หรือแมสเซนเจอร์',
  'Post or messenger'),
 ('ห้องหรือโกดังเก็บเอกสาร',
  'A room or warehouse for&nbsp;documents'),
 ('จำนวนเอกสารต่อเดือน',
  'Documents per month'),
 ('รวบรวมจากหลายแหล่ง',
  'Gathered from many&nbsp;sources'),
 ('ค้นแฟ้มทีละเล่ม',
  'Searching one binder at&nbsp;a&nbsp;time'),
 ('data-unit="ใบต่อเดือน"',
  'data-unit="documents a month"'),
 ('ค่าหมึกพิมพ์',
  'Printer ink'),
 ('ลายเซ็นปากกา',
  'Pen signature'),
 ('ค่าจัดเก็บ',
  'Storage'),
 ('ค่ากระดาษ',
  'Paper'),
 ('ค่าจัดส่ง',
  'Delivery'),
]


def main():
  th = open(os.path.join(PAGE, 'th.html'), encoding='utf-8').read()
  parts = re.split(r'(<style\b.*?</style>)', th, flags=re.S)  # odd indexes are <style> blocks
  for t, e in PAIRS:
    n = sum(parts[i].count(t) for i in range(0, len(parts), 2))
    assert n, ('not found in th.html', t[:90])
    for i in range(0, len(parts), 2):
      parts[i] = parts[i].replace(t, e)
  left = [x.strip() for i in range(0, len(parts), 2)
          for x in re.findall(r'[^<>"\n]*[฀-๿][^<>"\n]*', parts[i]) if x.strip()]
  assert not left, ('Thai left in EN', left[:10])
  en = ''.join(parts)
  # English only: a hyphenated word (e-Tax, e-Receipt, Advanced-level, ...) never breaks at its hyphen.
  # Wrap each one in text nodes inside <main> with the page class .keep (always nowrap). Text that sits
  # directly in a flex element (FLEX) stays bare: a span there becomes its own flex item and loses its spaces.
  a, b = en.index('<main'), en.index('</main>')
  bits = re.split(r'(<[^>]+>)', en[a:b])
  stack = []
  for i, x in enumerate(bits):
    if i % 2 == 0:
      if not (stack and stack[-1]):
        bits[i] = re.sub(r'(?<![\w/-])([A-Za-z][\w/]*-[A-Za-z0-9][\w-]*)', r'<span class="keep">\1</span>', x)
    elif x.startswith('</'):
      stack.pop()
    elif not re.match(r'<(?:!|(?:br|wbr|img|input|hr)\b)', x) and not x.endswith('/>'):
      stack.append(bool(FLEX.search(x)))
  en = en[:a] + ''.join(bits) + en[b:]
  open(os.path.join(PAGE, 'en.html'), 'w', encoding='utf-8').write(en)
  print('en ok', len(PAIRS), 'pairs', len(en), 'bytes')


if __name__ == '__main__':
  main()
