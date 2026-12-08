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

PAIRS = [
 ('<html lang="th">', '<html lang="en">'),
 ('<title>สิทธิประโยชน์ของ e-Tax: ลดต้นทุน และหักค่าใช้จ่ายได้ 2 เท่า | eTaxGo</title>',
  '<title>e-Tax benefits: lower costs and a 2x tax deduction | eTaxGo</title>'),
 ('content="คำนวณต้นทุนเอกสารกระดาษของคุณ ดูสิทธิประโยชน์ทางภาษีเมื่อใช้ e-Tax และประโยชน์สำหรับผู้บริหาร ทีมบัญชี และร้านค้าออนไลน์"',
  'content="Calculate what paper tax documents cost you, see the tax benefits of e-Tax, and what it changes for owners, accounting teams and online stores."'),
 # comments
 ('<!-- ═══ Hero: the cost calculator (user, 2026-12-08: "Cost calculator น่าเอามาวางแทน Hero") ═══ -->',
  '<!-- ═══ Hero: the cost calculator (user, 2026-12-08: the cost calculator replaces the hero) ═══ -->'),
 ('<!-- ═══ Closing CTA: the Home page red band (user, 2026-12-08: "CTA Section เอาตามหน้า Home ที่ปรับพื้นหลังแดง") ═══ -->',
  '<!-- ═══ Closing CTA: the Home page red band (user, 2026-12-08) ═══ -->'),
 # hero
 ('<span class="ic i-badge-check" aria-hidden="true"></span>สิทธิประโยชน์ของ e-Tax Invoice</span>',
  '<span class="ic i-badge-check" aria-hidden="true"></span>e-Tax Invoice benefits</span>'),
 ('<h1 id="hero-h1"><span class="hero__line"><span class="nb">เปลี่ยนเป็น e-Tax</span> <span class="nb">ลดต้นทุน</span></span> <span class="hero__line">และ<em><span class="nb">ได้สิทธิประโยชน์</span><wbr><span class="nb">ทางภาษี</span></em></span></h1>',
  '<h1 id="hero-h1"><span class="hero__line">Switch to <span class="nb">e-Tax,</span> cut&nbsp;costs</span> <span class="hero__line">and <em>get tax&nbsp;benefits</em></span></h1>'),
 ('<p class="hero__lead">ใส่จำนวนเอกสารที่ออกต่อเดือน <span class="nb">แล้วดูว่าเงินส่วนนี้ลดลงได้เท่าไหร่</span><wbr><span class="nb">เมื่อเปลี่ยนเป็น e-Tax</span></p>',
  '<p class="hero__lead">Enter how many documents you issue a month and see how much you save by switching to&nbsp;e-Tax.</p>'),
 # calculator
 ('<h2 class="calc__h">จำนวนเอกสารและต้นทุนต่อใบ</h2>', '<h2 class="calc__h">Documents and cost per document</h2>'),
 ('<p>พิมพ์หรือเลื่อนเพื่อใส่จำนวน<span class="nb">ใบกำกับภาษี/ใบเสร็จ</span><wbr><span class="nb">ที่ออกต่อเดือน</span></p>',
  '<p>Type or drag to set how many tax invoices and receipts <span class="nb">you issue a&nbsp;month.</span></p>'),
 ('<label for="docsNum">จำนวนเอกสารต่อเดือน</label>', '<label for="docsNum">Documents per month</label>'),
 ('maxlength="9" aria-describedby="calcNote">ใบ</span>', 'maxlength="9" aria-describedby="calcNote">docs</span>'),
 ('aria-label="เลื่อนเพื่อเลือกจำนวนเอกสารต่อเดือน"', 'aria-label="Drag to choose documents per month"'),
 ('<p>ต้นทุนเฉลี่ยต่อใบ (บาท)<span>ปรับให้ตรงกับธุรกิจของคุณได้</span></p>',
  '<p>Average cost per document (THB)<span>Adjust to match your business</span></p>'),
 ('for="u-paper">ค่ากระดาษ</label>', 'for="u-paper">Paper</label>'),
 ('for="u-ink">ค่าหมึกพิมพ์</label>', 'for="u-ink">Printer ink</label>'),
 ('for="u-store">ค่าจัดเก็บ</label>', 'for="u-store">Storage</label>'),
 ('for="u-ship">ค่าจัดส่ง</label>', 'for="u-ship">Delivery</label>'),
 ('<span>ต้นทุนเอกสารกระดาษที่ลดได้ต่อเดือน</span>', '<span>Paper document costs you save each month</span>'),
 ('<p class="calc__total"><span id="costMonth">21,250</span><small>บาท</small></p>',
  '<p class="calc__total"><span class="nb"><span id="costMonth">21,250</span><small>THB</small></span></p>'),
 ('<p class="calc__year">ต่อเดือน หรือ <b><span id="costYear">255,000</span> บาท</b> ต่อปี</p>',
  '<p class="calc__year">a month, or <b><span id="costYear">255,000</span>&nbsp;THB</b> a&nbsp;year</p>'),
 ('<li><span>ค่ากระดาษ</span><b id="b-paper">', '<li><span>Paper</span><b id="b-paper">'),
 ('<li><span>ค่าหมึกพิมพ์</span><b id="b-ink">', '<li><span>Printer ink</span><b id="b-ink">'),
 ('<li><span>ค่าจัดเก็บ</span><b id="b-store">', '<li><span>Storage</span><b id="b-store">'),
 ('<li class="is-big"><span>ค่าจัดส่ง</span><b id="b-ship">', '<li class="is-big"><span>Delivery</span><b id="b-ship">'),
 ('<span><span class="nb">ให้ผู้เชี่ยวชาญ</span><wbr><span class="nb">เลือกแพ็กเกจที่คุ้มที่สุด</span></span>',
  '<span>Let an expert pick <span class="nb">the best-value&nbsp;plan</span></span>'),
 ('<p class="calc__note" id="calcNote">ค่าเริ่มต้นเป็นต้นทุนเฉลี่ยต่อใบ <span class="nb">ยังไม่รวมค่าแรงพนักงาน</span><wbr><span class="nb">และค่าเสื่อมราคาเครื่องพิมพ์</span></p>',
  '<p class="calc__note" id="calcNote">Defaults are average costs per document, not including staff time or printer&nbsp;depreciation.</p>'),
 # perks
 ('<h2 id="perk-h"><span class="nb">สิทธิประโยชน์ที่ธุรกิจได้</span> <em class="nb">เมื่อใช้ e-Tax</em></h2>',
  '<h2 id="perk-h">What your business gets <em class="nb">with e-Tax</em></h2>'),
 ('<em>รายจ่ายทั่วไป</em>', '<em>Regular expenses</em>'),
 ('<em>ค่าระบบ e-Tax</em>', '<em>e-Tax system fees</em>'),
 ('<h3>หักค่าบริการระบบ e-Tax <span class="nb">ได้ 2 เท่า</span></h3>',
  '<h3>2x tax deduction on <span class="nb">e-Tax system fees</span></h3>'),
 ('<p><span class="nb">มาตรการที่<span class="nb">คณะรัฐมนตรี</span>เห็นชอบแล้ว</span> <span class="nb">สำหรับรายจ่ายตั้งแต่ 1 ม.ค. 2569</span> <span class="nb">ถึง 31 ธ.ค. 2570</span> <span class="nb">ใช้สิทธิ์ตาม<span class="nb">พระราชกฤษฎีกา</span></span><wbr><span class="nb">ที่ประกาศใช้</span></p>',
  '<p>A measure approved by the Cabinet for expenses from <span class="nb">1 Jan 2026</span> to <span class="nb">31 Dec 2027</span>. Claim it under the Royal Decree once it is&nbsp;issued.</p>'),
 ('target="_blank" rel="noopener">อ่านรายละเอียดมาตรการ<span', 'target="_blank" rel="noopener">Read about the measure<span'),
 ('alt="ลูกค้าขอใบกำกับภาษีผ่าน LINE"', 'alt="A customer requests a tax invoice on LINE"'),
 ('<h3>พร้อมรับลูกค้า<span class="nb">ช่วงโครงการลดหย่อนภาษี</span></h3>',
  '<h3>Ready for customers during the <span class="nb">tax deduction&nbsp;scheme</span></h3>'),
 ('<p>ลูกค้าจะลดหย่อนภาษีจาก <span class="nb">Easy e-Receipt</span> ได้ <span class="nb">ต้องได้ e-Tax Invoice จากร้าน</span> <span class="nb">ธุรกิจที่พร้อมก่อน</span><wbr><span class="nb">จึงไม่เสีย<span class="nb">ยอดขาย</span>ช่วงโครงการ</span></p>',
  '<p>To claim the <span class="nb">Easy e-Receipt</span> deduction, customers need an e-Tax Invoice from the store. Businesses that are ready first don’t lose sales during the&nbsp;scheme.</p>'),
 # comparison
 ('<h2 id="cmp-h"><span class="nb">เลิกพิมพ์ เลิกส่ง</span> <span class="nb">เลิกค้นแฟ้ม</span> <em class="nb">งานเอกสารเบาลงทันที</em></h2>',
  '<h2 id="cmp-h">No printing, no posting, no digging through files. <em>Paperwork gets lighter right&nbsp;away</em></h2>'),
 ('<caption class="sr-only">เปรียบเทียบใบกำกับภาษีกระดาษ กับ e-Tax กับ eTaxGo</caption>',
  '<caption class="sr-only">Paper tax invoices compared with e-Tax on eTaxGo</caption>'),
 ('<span class="sr-only">หัวข้อ</span>', '<span class="sr-only">Topic</span>'),
 ('<th scope="col">ใบกำกับภาษีกระดาษ</th>', '<th scope="col">Paper tax invoices</th>'),
 ('alt="">e-Tax กับ eTaxGo</th>', 'alt="">e-Tax on eTaxGo</th>'),
 ('<th scope="row">การจัดทำและจัดเก็บ</th><td>พิมพ์และเก็บเป็นแฟ้มกระดาษ</td>', '<th scope="row">Creating and storing</th><td>Printed and kept in paper files</td>'),
 ('</span>สร้างและเก็บบนระบบออนไลน์</td>', '</span>Created and stored online</td>'),
 ('<th scope="row">การลงนาม</th><td>ลายเซ็นปากกา</td>', '<th scope="row">Signing</th><td>Pen signature</td>'),
 ('</span>ลายมือชื่อดิจิทัลที่ตรวจสอบได้</td>', '</span>Verifiable digital signature</td>'),
 ('<th scope="row">การส่งให้ลูกค้า</th><td>ไปรษณีย์หรือแมสเซนเจอร์</td>', '<th scope="row">Sending to customers</th><td>Post or messenger</td>'),
 ('</span>อีเมลหรือ LINE ทันที</td>', '</span>Email or LINE, instantly</td>'),
 ('<th scope="row">รายงานภาษีขาย</th><td>รวบรวมจากหลายแหล่ง</td>', '<th scope="row">Output tax report</th><td>Gathered from many sources</td>'),
 ('</span>Export จากที่เดียว</td>', '</span>Exported from one place</td>'),
 ('<th scope="row">การค้นหาย้อนหลัง</th><td>ค้นแฟ้มทีละเล่ม</td>', '<th scope="row">Finding past documents</th><td>Searching one binder at a time</td>'),
 ('</span>ค้นตามปี เดือน วัน <span class="nb">ในไม่กี่คลิก</span></td>', '</span>Search by year, month or day in a few&nbsp;clicks</td>'),
 ('<th scope="row">พื้นที่จัดเก็บ</th><td>ห้องหรือโกดังเก็บเอกสาร</td>', '<th scope="row">Storage space</th><td>A room or warehouse for documents</td>'),
 ('</span>DocOne ไม่จำกัดพื้นที่</td>', '</span>DocOne with unlimited storage</td>'),
 # roles
 ('<h2 id="role-h"><span class="nb">ทุกคนที่เกี่ยวกับ</span><wbr><span class="nb">เอกสารภาษี</span> <em class="nb">ทำงานง่ายขึ้น</em></h2>',
  '<h2 id="role-h">Everyone who handles tax documents <em class="nb">works more easily</em></h2>'),
 ('alt="สรุปยอดเอกสารรายเดือนใน eTaxGo"', 'alt="Monthly document summary in eTaxGo"'),
 ('</span>เจ้าของกิจการและผู้บริหาร</h3>', '</span>Owners and&nbsp;executives</h3>'),
 ('<li>ตัดค่ากระดาษ ค่าพิมพ์ ค่าส่ง <span class="nb">และค่าเก็บเอกสารออกจากต้นทุน</span></li>',
  '<li>Remove paper, printing, delivery and storage from your&nbsp;costs</li>'),
 ('<li>มั่นใจว่าเอกสารถูกต้องตามเกณฑ์สรรพากร <span class="nb">ลดความเสี่ยงเมื่อถูกตรวจ</span></li>',
  '<li>Know your documents meet Revenue Department rules, with less risk in an&nbsp;audit</li>'),
 ('<li>พร้อมทำงานกับคู่ค้าองค์กรใหญ่<span class="nb">และภาครัฐ<span class="nb">ที่ต้องการ e-Tax</span></span></li>',
  '<li>Ready to work with large companies and government agencies that require&nbsp;e-Tax</li>'),
 ('<li>ดูภาพรวมทุกบริษัทในเครือ<span class="nb">จากบัญชีเดียว</span></li>',
  '<li>See every company in your group from one&nbsp;account</li>'),
 ('alt="สถานะการนำส่งกรมสรรพากรใน eTaxGo"', 'alt="Revenue Department submission status in eTaxGo"'),
 ('</span>ทีมบัญชี</h3>', '</span>Accounting&nbsp;teams</h3>'),
 ('<li>ไม่ต้องคีย์ข้อมูลซ้ำ <span class="nb">ดึงจากระบบที่ใช้อยู่ได้เลย</span></li>',
  '<li>No double entry: pull data straight from the systems you already&nbsp;use</li>'),
 ('<li>ปิดรอบบัญชีได้เร็วขึ้น <span class="nb">3–5 วันต่อเดือน</span></li>',
  '<li>Close the books <span class="nb">3–5 days</span> faster each&nbsp;month</li>'),
 ('<li>ค้นเอกสารย้อนหลังและ Export <span class="nb">ให้ผู้สอบบัญชีได้<span class="nb">ในไม่กี่คลิก</span></span></li>',
  '<li>Find past documents and export them for your auditor <span class="nb">in a few&nbsp;clicks</span></li>'),
 ('<li>เห็นสถานะการส่งลูกค้าและสรรพากร<span class="nb">ครบในหน้าเดียว</span></li>',
  '<li>See delivery to customers and the Revenue Department <span class="nb">on one&nbsp;page</span></li>'),
 ('alt="รายการเอกสารใน DocOne ของ eTaxGo"', 'alt="Document list in eTaxGo DocOne"'),
 ('</span>ร้านค้าออนไลน์และ SME</h3>', '</span>Online stores and SMEs</h3>'),
 ('<li>ลูกค้าขอใบกำกับภาษีเองผ่าน LINE <span class="nb">ได้ตลอด 24 ชม.</span></li>',
  '<li>Customers request tax invoices on LINE <span class="nb">24 hours a&nbsp;day</span></li>'),
 ('<li>ออกใบกำกับภาษีให้ออเดอร์ <span class="nb">Shopee และ Lazada</span></li>',
  '<li>Issue tax invoices for Shopee and Lazada&nbsp;orders</li>'),
 ('<li>ลูกค้าได้รับเอกสารทันที <span class="nb">ไม่ต้องรอไปรษณีย์</span></li>',
  '<li>Customers get documents instantly, <span class="nb">with no wait</span> <span class="nb">for the&nbsp;post</span></li>'),
 ('<li>เริ่มต้นเพียง <span class="nb"><span class="num">990</span> บาท/เดือน</span></li>',
  '<li>From just <span class="nb"><span class="num">990</span> THB/month</span></li>'),
 # closing CTA
 ('<h2 id="cta-h"><span class="nb">เริ่มลดต้นทุนเอกสาร</span> <em class="nb">ตั้งแต่เดือนนี้</em></h2>',
  '<h2 id="cta-h">Start cutting document costs <em class="nb">this month</em></h2>'),
 ('<p>ทดลองใช้ฟรี <span class="nb">หรือให้ผู้เชี่ยวชาญ<span class="nb">ช่วยประเมินความคุ้มค่า</span></span><wbr><span class="nb">จากปริมาณเอกสารจริงของคุณ</span></p>',
  '<p>Start a free trial, or let an expert estimate the value from your real document&nbsp;volume.</p>'),
 ('rel="noopener">ทดลองใช้ฟรี<span class="ic i-arrow-right"', 'rel="noopener">Start free trial<span class="ic i-arrow-right"'),
 ('<span class="ic i-calendar" aria-hidden="true"></span>ขอ Demo 30 นาที</a>', '<span class="ic i-calendar" aria-hidden="true"></span>Book a 30-min demo</a>'),
 ('<b>ETDA Service Provider</b>ระดับ Advanced</span>', '<b>ETDA Service Provider</b>Advanced level</span>'),
 ('<b>ISO/IEC 27001</b>มาตรฐานความปลอดภัยข้อมูล</span>', '<b>ISO/IEC 27001</b>Information security standard</span>'),
 ('<b class="num">10+ ปี</b>ให้บริการ e-Tax</span>', '<b class="num">10+ years</b>providing e-Tax</span>'),
 # script
 ("f.format(n) + ' ใบต่อเดือน'", "f.format(n) + ' documents per month'"),
]


# Tablet line-length fixes on the English output (2026-12-08): later pairs act on the English text.
PAIRS += [('with less risk in an&nbsp;audit', 'with&nbsp;less&nbsp;risk in&nbsp;an&nbsp;audit'), ('government agencies that require&nbsp;e-Tax', 'government&nbsp;agencies that require&nbsp;<span class="nb">e-Tax</span>'), ('<b>ISO/IEC 27001</b>Information security standard</span>', '<b>ISO/IEC 27001</b>Information security&nbsp;standard</span>')]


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
  open(os.path.join(PAGE, 'en.html'), 'w', encoding='utf-8').write(en)
  print('en ok', len(PAIRS), 'pairs', len(en), 'bytes')


if __name__ == '__main__':
  main()
