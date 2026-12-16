# -*- coding: utf-8 -*-
"""Build website/pages/etaxgo-home/en.html from th.html (the empeo build_en.py pattern).

TH is the source of truth. EN is made by swapping every Thai string for its English pair; every
<style> block is copied byte for byte, so TH/EN CSS stay identical (Thai design notes in CSS comments
included). Each pair must be found, and no Thai may be left outside <style>. Fix EN copy or line
breaks here, never in en.html. Run:  python3 tools/etaxgo-home/build_en.py
"""
import os, re

S = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.abspath(os.path.join(S, '..', '..', 'website', 'pages', 'etaxgo-home'))
THAI = re.compile('[฀-๿]')
NB = '&nbsp;'

TRIAL = 'Start free trial'
DEMO = 'Book a 30-min demo'
STD = 'Standard provider'

PAIRS = [
 ('<html lang="th">', '<html lang="en">'),
 ('<title>e-Tax Invoice ครบ จบ ในระบบเดียว กับผู้ให้บริการระดับ Advanced | eTaxGo</title>',
  '<title>e-Tax Invoice end to end, in one system with an Advanced-level provider | eTaxGo</title>'),
 ('content="eTaxGo ผู้ให้บริการ e-Tax Invoice & e-Receipt ระดับ Service Provider Advanced ดูแลตั้งแต่จัดทำ ลงลายมือชื่อดิจิทัล ส่งให้ลูกค้า นำส่งกรมสรรพากร จนถึงเก็บรักษา ไม่ต้องขอ CA เอง เริ่มต้น 990 บาท/เดือน"',
  'content="eTaxGo is an e-Tax Invoice &amp; e-Receipt Service Provider Advanced. We handle creation, digital signature, delivery to your customers, submission to the Revenue Department and storage. No need to get your own CA. From 990 THB/month."'),

 # hero
 ('<h1 id="hero-h1"><span class="nb">ครบ จบ เรื่อง e-Tax Invoice</span><br class="h1br--m"> <span class="nb">ในระบบเดียว</span><br class="h1br--d"> <span class="nb">กับผู้ให้บริการ</span><br class="h1br--m"><em class="nb">ระดับ Advanced</em></h1>',
  '<h1 id="hero-h1"><span class="nb">e-Tax Invoice,</span> <span class="nb">end to end,</span> <span class="nb">in one system</span><br class="h1br--d"> <span class="nb">with an</span> <em class="nb">Advanced-level provider</em></h1>'),
 ('<p class="hero__lead">ตั้งแต่จัดทำเอกสาร <span class="nb">ลงลายมือชื่อดิจิทัล</span> <span class="nb">ส่งมอบให้ลูกค้า</span> <span class="nb">นำส่งกรมสรรพากร</span> <span class="nb">จนถึงเก็บรักษา</span> eTaxGo ดูแลครบทุกขั้นตอน<span class="nb">ตามหลักเกณฑ์ของกรมสรรพากร</span> ธุรกิจของคุณ<span class="nb">ไม่ต้องขอใบรับรองอิเล็กทรอนิกส์ (CA)</span> และ<span class="nb">ไม่ต้องลงทุนวางระบบเอง</span></p>',
  '<p class="hero__lead">From creating the document, digital signature and delivery to your customer, to submission to the Revenue Department and storage, eTaxGo handles every step under Revenue Department rules. Your business doesn\'t need its own digital certificate (CA) or its own system' + NB + 'setup.</p>'),
 ('rel="noopener">ทดลองใช้ฟรี<span', 'rel="noopener">' + TRIAL + '<span'),
 ('</span>ขอ Demo 30 นาที</a>', '</span>' + DEMO + '</a>'),
 ('<li>เริ่มต้น <span class="num">990</span> บาท/เดือน</li>', '<li>From <span class="num">990</span> THB/month</li>'),
 ('<li>รับรองโดย ETDA <span class="nb">(สพธอ.69-021)</span></li>', '<li>Certified by ETDA <span class="nb">(No. 69-021)</span></li>'),
 ('<li>มาตรฐาน ISO/IEC 27001</li>', '<li>ISO/IEC 27001 certified</li>'),
 ('<li>เชื่อมระบบบัญชีเดิมได้ทันที</li>', '<li>Works with your current accounting system</li>'),
 ('aria-label="หน้าจอจริงของระบบ eTaxGo สลับให้ดู 4 หน้า: เอกสารทั้งหมด ส่งกรมสรรพากร สรุปรายเดือน และ DocOne"',
  'aria-label="Real eTaxGo screens, cycling through 4 views: all documents, Revenue Department submissions, monthly summary and DocOne"'),

 # stats
 ('>eTaxGo ในตัวเลข</h2>', '>eTaxGo in numbers</h2>'),
 ('<h3><span class="nb">ปี ประสบการณ์</span><wbr><span class="nb">ด้านเอกสาร</span><wbr><span class="nb">ภาษีอิเล็กทรอนิกส์</span></h3>',
  '<h3>years of experience in electronic tax' + NB + 'documents</h3>'),
 ('<h3>องค์กรใหญ่<span class="nb">ที่เลือกใช้ eTaxGo</span></h3>', '<h3>large organizations use' + NB + 'eTaxGo</h3>'),
 ('<h3>ธุรกรรมต่อเดือน</h3>', '<h3>transactions a month</h3>'),
 ('<h3>ธุรกรรมที่ผ่านระบบแล้ว</h3>', '<h3>transactions processed to date</h3>'),
 ('<p class="stats-note"><span class="nb">สถาบันการเงิน บริษัทหลักทรัพย์</span> <span class="nb">พลังงาน และเทคโนโลยีชั้นนำ</span> <span class="nb">ไว้วางใจให้ eTaxGo</span> <span class="nb">ดูแลเอกสารภาษี</span></p>',
  '<p class="stats-note">Leading financial institutions, securities firms, energy and technology companies trust eTaxGo with their tax' + NB + 'documents</p>'),

 # what is e-Tax
 ('<h2 id="what-h"><span class="nb">ใบกำกับภาษี</span><wbr><span class="nb">ในรูปแบบอิเล็กทรอนิกส์</span> <em><span class="nb">มีผลทางกฎหมาย</span><wbr><span class="nb">เทียบเท่าเอกสารกระดาษ</span></em></h2>',
  '<h2 id="what-h">Electronic tax invoices <em>with the same legal standing as' + NB + 'paper</em></h2>'),
 ('<p class="what-lead"><span class="nb">e-Tax Invoice &amp; e-Receipt</span> คือใบกำกับภาษีและใบเสร็จรับเงิน<span class="nb">ที่จัดทำเป็นไฟล์ XML และ PDF/A-3</span> <span class="nb">ตามข้อกำหนดของกรมสรรพากร</span> และ<span class="nb">ลงลายมือชื่อดิจิทัล</span><wbr><span class="nb">รับรองความถูกต้อง</span> <span class="nb">ส่งถึงลูกค้าได้ทันที</span> และ<span class="nb">นำส่งข้อมูลให้กรมสรรพากร</span><wbr><span class="nb">โดยอัตโนมัติ</span> <span class="nb">ไม่ต้องพิมพ์</span> <span class="nb">ไม่ต้องส่งไปรษณีย์</span> <span class="nb">ไม่ต้องเก็บแฟ้ม</span></p>',
  '<p class="what-lead"><span class="nb">e-Tax Invoice &amp; e-Receipt</span> are tax invoices and receipts created as XML and PDF/A-3 files to Revenue Department specifications, with a digital signature that proves they are genuine. They reach your customer instantly, and the data goes to the Revenue Department automatically. No printing, <span class="nb">no posting, no' + NB + 'filing.</span></p>'),
 ('alt="ใบกำกับภาษีอิเล็กทรอนิกส์ที่ลูกค้าได้รับ เปิดดูบนมือถือ"', 'alt="An electronic tax invoice as the customer receives it, opened on a phone"'),
 ('<h3><span class="nb">ก่อนเริ่มออก e-Tax</span> <span class="nb">ธุรกิจต้องมี 3 สิ่งนี้</span></h3>',
  '<h3>Before you issue e-Tax, your business needs these' + NB + '3' + NB + 'things</h3>'),
 ('<b>แบบคำขอ บ.อ.01 <span class="nb">ที่กรมสรรพากรอนุมัติ</span></b><span>ผู้เชี่ยวชาญของ eTaxGo <span class="nb">แนะนำขั้นตอนให้ตั้งแต่ต้น</span></span>',
  '<b>Form Bor.Or.01, approved by the Revenue Department</b><span>eTaxGo experts guide you through it from the' + NB + 'start</span>'),
 ('<b>ใบรับรองอิเล็กทรอนิกส์ (CA)</b><span>ใช้ CA ของ eTaxGo ได้ทันที <span class="nb">ไม่ต้องขอเอง</span></span>',
  '<b>A digital certificate (CA)</b><span>Use eTaxGo\'s CA right away, with no need to apply for' + NB + 'one</span>'),
 ('<b>ผู้ให้บริการที่ ETDA รับรอง</b><span>eTaxGo ได้รับการรับรอง<span class="nb">ระดับ <span class="nb">Service Provider Advanced</span></span></span>',
  '<b>An ETDA-certified service provider</b><span>eTaxGo is certified as a <span class="nb">Service Provider Advanced</span></span>'),

 # 4 steps
 ('(user, 2026-12-08: "ควรแยกออกมา ไม่ได้อยู่ในพื้นเทา")', '(user, 2026-12-08: should be its own section, not on the grey sheet)'),
 ('<h2 id="steps-h"><span class="nb">eTaxGo ดูแลให้ครบ</span><wbr><em><span class="nb">ทั้ง 4 ขั้นตอน</span><wbr><span class="nb">ที่กรมสรรพากรกำหนด</span></em></h2>',
  '<h2 id="steps-h">eTaxGo handles <em>all 4 steps the Revenue Department' + NB + 'requires</em></h2>'),
 ('<h3>จัดทำ</h3><p>สร้างเอกสารเป็น XML และ PDF/A-3 <span class="nb">ตามสเปกสรรพากร</span></p>',
  '<h3>Create</h3><p>Documents built as XML and PDF/A-3 to Revenue Department' + NB + 'specs</p>'),
 ('<h3>ลงนามและส่งมอบ</h3><p>ลงลายมือชื่อดิจิทัล <span class="nb">แล้วส่งให้ลูกค้า</span><wbr><span class="nb">ทางอีเมลหรือ LINE</span></p>',
  '<h3>Sign and' + NB + 'deliver</h3><p>Digitally signed, then sent to your customer <span class="nb">by email or LINE</span></p>'),
 ('<h3>นำส่งสรรพากร</h3><p>นำส่งข้อมูลแทนคุณ <span class="nb">พร้อมแจ้งผล</span><wbr><span class="nb">ว่าสรรพากรรับแล้ว</span></p>',
  '<h3>Submit</h3><p>We submit the data for you and tell you when the Revenue Department accepts' + NB + 'it</p>'),
 ('<h3>เก็บรักษา</h3><p>เก็บ PDF และ XML ใน DocOne <span class="nb">ไม่จำกัดพื้นที่</span></p>',
  '<h3>Store</h3><p>PDF and XML kept in DocOne with unlimited' + NB + 'storage</p>'),

 # why now
 ('<h2 id="now-h">ทำไมควรเริ่มใช้ <em class="nb">e-Tax ตอนนี้</em></h2>', '<h2 id="now-h">Why start <em class="nb">e-Tax now</em></h2>'),
 ('<h3>ลดต้นทุนเอกสาร<span class="nb">ได้ตั้งแต่เดือนแรก</span></h3><p>ตัดค่ากระดาษ ค่าพิมพ์ ค่าส่ง <span class="nb">และค่าเช่าที่เก็บแฟ้ม</span> ธุรกิจที่ออกเอกสาร <span class="nb"><span class="num">1,000</span> ใบต่อเดือน</span><wbr><span class="nb">ประหยัดได้หลักหมื่นบาททุกเดือน</span></p><a class="card-link" href="../etaxgo-benefit/th.html#calc">คำนวณต้นทุนของคุณ',
  '<h3>Cut document costs from the first' + NB + 'month</h3><p>No more paper, printing, postage or rented file storage. A business issuing <span class="nb"><span class="num">1,000</span> documents</span> a month saves tens of thousands of baht every' + NB + 'month</p><a class="card-link" href="../etaxgo-benefit/en.html#calc">Calculate your costs'),
 ('<h3>หักรายจ่ายค่าระบบ e-Tax <span class="nb">ได้ 2 เท่า</span></h3><p>สำหรับรายจ่ายตั้งแต่ <span class="nb">1 ม.ค. 2569</span> ถึง <span class="nb">31 ธ.ค. 2570</span> <span class="nb">ตามมาตรการที่<span class="nb">คณะรัฐมนตรี</span>เห็นชอบ*</span></p><p class="fn">*ใช้สิทธิ์ตามพระราชกฤษฎีกาที่ประกาศใช้</p>',
  '<h3>Deduct e-Tax system costs <span class="nb">2 times over</span></h3><p>For expenses from <span class="nb">1 Jan 2026</span> to <span class="nb">31 Dec 2027</span>, under a measure approved by the' + NB + 'Cabinet*</p><p class="fn">*Claimed under the Royal Decree as' + NB + 'enacted</p>'),
 ('rel="noopener">อ่านรายละเอียดมาตรการ<span', 'rel="noopener">Read about the measure<span'),
 ('<h3>พร้อมรับยอดขาย<span class="nb">ช่วงโครงการรัฐ</span></h3><p>ลูกค้าจะลดหย่อนภาษีจาก <span class="nb">Easy e-Receipt</span> ได้ <span class="nb">ต้องได้ e-Tax Invoice จากร้าน</span> <span class="nb">เตรียมระบบให้พร้อม</span><wbr><span class="nb">ก่อนโครงการรอบหน้า</span> <span class="nb">ไม่เสียยอดขายให้ร้านอื่น</span></p>',
  '<h3>Ready for sales during government' + NB + 'schemes</h3><p>To claim the <span class="nb">Easy e-Receipt</span> tax deduction, customers need an e-Tax Invoice from the shop. Get set up before the next round so you don\'t lose sales <span class="nb">to other shops</span></p>'),

 # Service Provider Advanced
 ('<h2 id="adv-h"><span class="nb">ผู้ให้บริการ e-Tax</span> <span class="nb">มีหลายราย</span> <span class="nb">แต่มีเพียง 17 ราย</span><wbr><span class="nb">ที่ ETDA รับรอง</span> <em><span class="nb">ให้จัดทำและนำส่งข้อมูล</span><wbr><span class="nb">แทนธุรกิจได้ครบวงจร</span></em></h2>',
  '<h2 id="adv-h">There are many e-Tax providers, but only 17 are certified by ETDA <em>to create and submit for businesses end to' + NB + 'end</em></h2>'),
 ('<p class="adv-lead"><span class="nb">ผู้ให้บริการบางรายทำได้แค่นำส่งข้อมูล</span> <span class="nb">คุณยังต้องขอใบรับรองอิเล็กทรอนิกส์</span> <span class="nb">ลงนามเอง และหาที่เก็บเอกสารเอง</span><br class="h1br--d"> <span class="nb">eTaxGo เป็น Service Provider Advanced</span> <span class="nb">ดูแลให้ครบวงจร</span> <span class="nb">ตั้งแต่จัดทำจนถึงเก็บรักษา</span></p>',
  '<p class="adv-lead">Some providers only submit data. You still have to get a digital certificate, sign documents yourself and find somewhere to store them.<br class="h1br--d"> eTaxGo is a <span class="nb">Service Provider Advanced</span> and handles everything, from creation to' + NB + 'storage.</p>'),
 ('aria-label="เปรียบเทียบ Service Provider Advanced (eTaxGo) กับ Service Provider ทั่วไป"',
  'aria-label="Service Provider Advanced (eTaxGo) compared with a standard Service Provider"'),
 ('<span class="sr-only">หัวข้อ</span>', '<span class="sr-only">Topic</span>'),
 ('<b>Service Provider ทั่วไป</b><small>นำส่งข้อมูลอย่างเดียว</small>', '<b>Standard Service Provider</b><small>Submits data only</small>'),
 ('<span class="vcmp__who">Service Provider ทั่วไป</span>', '<span class="vcmp__who">' + STD + '</span>'),
 ('role="rowheader">ใบรับรองอิเล็กทรอนิกส์ (CA)</div>', 'role="rowheader">Digital certificate (CA)</div>'),
 ('role="rowheader">การลงลายมือชื่อดิจิทัล</div>', 'role="rowheader">Digital signature</div>'),
 ('role="rowheader">ค่าใช้จ่ายเรื่อง CA</div>', 'role="rowheader">CA cost</div>'),
 ('role="rowheader">ขอบเขตบริการ</div>', 'role="rowheader">Scope of service</div>'),
 ('role="rowheader">มาตรฐานความปลอดภัย</div>', 'role="rowheader">Security standard</div>'),
 ('<span class="vcmp__note">ใช้ CA ของ <span class="nb">eTaxGo ได้ทันที</span> <span class="nb">หรือใช้ของคุณเองก็ได้</span></span>',
  '<span class="vcmp__note">Use eTaxGo\'s CA right away, or your' + NB + 'own</span>'),
 ('<span class="vcmp__note"><span class="nb">ต้องขอและใช้</span><wbr><span class="nb">ในนามของคุณเอง</span></span>',
  '<span class="vcmp__note">You apply for one and use it in your own' + NB + 'name</span>'),
 ('<span class="vcmp__note">eTaxGo ลงนามให้</span>', '<span class="vcmp__note">eTaxGo signs for' + NB + 'you</span>'),
 ('<span class="vcmp__note"><span class="nb">ธุรกิจต้อง</span><wbr><span class="nb">ลงนามเอง</span></span>', '<span class="vcmp__note">You sign it' + NB + 'yourself</span>'),
 ('<span class="vcmp__note">ไม่มีค่าใช้จ่ายเพิ่ม <span class="nb">เมื่อใช้ CA ของ eTaxGo</span></span>', '<span class="vcmp__note">No extra cost with eTaxGo\'s' + NB + 'CA</span>'),
 ('<span class="vcmp__note">มีค่าใช้จ่ายในการขอ CA <span class="nb">(ประมาณ <span class="nb"><span class="num">3,000</span> บาท/ปี)</span></span></span>',
  '<span class="vcmp__note">You pay for the CA <span class="nb">(about <span class="num">3,000</span></span> <span class="nb">THB/year)</span></span>'),
 ('<span class="vcmp__note"><span class="nb">ครบวงจร</span> <span class="nb">ตั้งแต่จัดทำ</span> <span class="nb">ลงนาม ส่งมอบ</span> <span class="nb">นำส่ง</span> <span class="nb">จนถึงเก็บรักษา</span></span>',
  '<span class="vcmp__note">End to end: create, sign, deliver, submit and' + NB + 'store</span>'),
 ('<span class="vcmp__note"><span class="nb">จัดการแค่</span><wbr><span class="nb">การนำส่งข้อมูล</span></span>', '<span class="vcmp__note">Data submission' + NB + 'only</span>'),
 ('<span class="vcmp__note"><span class="nb">ข้อกำหนดระดับสูง</span><wbr><span class="nb">ที่ครอบคลุมกว่า</span></span>', '<span class="vcmp__note">Higher, broader' + NB + 'requirements</span>'),
 ('<span class="vcmp__note"><span class="nb">ข้อกำหนด</span><wbr><span class="nb">ระดับพื้นฐาน</span></span>', '<span class="vcmp__note">Basic' + NB + 'requirements</span>'),
 ('<p class="sec-note"><span class="nb">eTaxGo ให้บริการโดย Gofive</span> <span class="nb">ได้รับการรับรองจาก ETDA ระดับ Advanced</span> <a class="tx-link nb" href="https://www.etda.or.th/edsp/69-021.html" target="_blank" rel="noopener">ดูใบรับรอง สพธอ.69-021</a></p>',
  '<p class="sec-note">eTaxGo is provided by Gofive and certified by ETDA at Advanced level. <a class="tx-link nb" href="https://www.etda.or.th/edsp/69-021.html" target="_blank" rel="noopener">View certificate 69-021</a></p>'),
 ('<h3>เริ่มใช้ได้เร็ว</h3><p>ไม่ต้องรอขอใบรับรองอิเล็กทรอนิกส์ <span class="nb">เปิดใช้งานแล้ว<span class="nb">ออกเอกสารได้เลย</span></span></p>',
  '<h3>Start fast</h3><p>No waiting for a digital certificate. Activate your account and start issuing' + NB + 'documents</p>'),
 ('<h3>ประหยัดค่า CA และ HSM</h3><p>ไม่ต้องลงทุนอุปกรณ์<span class="nb">และระบบลงลายมือชื่อดิจิทัลเอง</span></p>',
  '<h3>Save on CA and HSM</h3><p>No need to buy your own digital signature hardware and' + NB + 'software</p>'),
 ('<h3>ดูแลครบในเจ้าเดียว</h3><p>ตั้งแต่จัดทำจนถึงเก็บรักษา <span class="nb">มีคำถามไม่ต้องประสานหลายฝ่าย</span></p>',
  '<h3>One provider for everything</h3><p>From creation to storage, with one team to ask when you have' + NB + 'questions</p>'),

 # one system
 ('<h2 id="sys-h"><span class="nb">ระบบเดียว</span> <em><span class="nb">ครอบคลุมทุกขั้นตอน</span><wbr><span class="nb">ของเอกสารภาษี</span></em></h2>',
  '<h2 id="sys-h">One system <em>for every step of your tax' + NB + 'documents</em></h2>'),
 ('<p><span class="nb">ตั้งแต่รับข้อมูลจากระบบที่ใช้อยู่</span> <span class="nb">จนถึงวันที่ผู้สอบบัญชีขอตรวจเอกสาร</span></p>',
  '<p>From taking data out of the systems you already use to the day your auditor asks to see the' + NB + 'documents</p>'),
 ('<ul aria-label="เอกสารที่รองรับ">', '<ul aria-label="Supported documents">'),
 ('</span>ใบกำกับภาษี</li>', '</span>Tax invoice</li>'),
 ('</span>ใบเสร็จรับเงิน/ใบกำกับภาษี</li>', '</span>Receipt/tax invoice</li>'),
 ('</span>ใบแจ้งหนี้/ใบกำกับภาษี</li>', '</span>Invoice/tax invoice</li>'),
 ('</span>ใบเพิ่มหนี้</li>', '</span>Debit note</li>'),
 ('</span>ใบลดหนี้</li>', '</span>Credit note</li>'),
 ('</span>ใบแทน</li>', '</span>Replacement document</li>'),
 ('</span>ใบแจ้งยกเลิก</li>', '</span>Cancellation notice</li>'),
 ('</span>ใบแจ้งหนี้ (Invoice)</li>', '</span>Invoice</li>'),
 ('alt="หน้าจอภาพรวมเอกสารในระบบ eTaxGo"', 'alt="Document overview screen in eTaxGo"'),
 ('<h3>ออกเอกสารได้จากทุกช่องทาง</h3>', '<h3>Issue documents from any channel</h3>'),
 ('<li>สร้างบนเว็บ หรือนำเข้าจาก Excel <span class="nb">ครั้งละสูงสุด <span class="num">200</span> เอกสาร</span></li><li>เชื่อม ERP หรือโปรแกรมบัญชี<span class="nb">ผ่าน Open API</span></li><li>ส่งไฟล์ปริมาณมากผ่าน SFTP</li><li>ออกใบกำกับภาษีให้ออเดอร์ <span class="nb">Shopee และ Lazada</span></li><li>รองรับการขอใบกำกับภาษีผ่าน LINE</li>',
  '<li>Create on the web or import from Excel, up to <span class="num">200</span> <span class="nb">documents at a time</span></li><li>Connect your ERP or accounting software through Open' + NB + 'API</li><li>Send large volumes of files over' + NB + 'SFTP</li><li>Issue tax invoices for Shopee and Lazada' + NB + 'orders</li><li>Let buyers request tax invoices through' + NB + 'LINE</li>'),
 ('alt="หน้าจอติดตามการนำส่งกรมสรรพากรในระบบ eTaxGo"', 'alt="Revenue Department submission tracking screen in eTaxGo"'),
 ('<h3>ส่งและนำส่งให้อัตโนมัติ</h3>', '<h3>Delivered and <span class="nb">submitted automatically</span></h3>'),
 ('<li>ส่ง PDF ให้ลูกค้าทางอีเมล<span class="nb">ทันทีที่ออกเสร็จ</span></li><li>ส่ง PDF กลับให้ผู้ซื้อ<span class="nb">ที่ขอผ่าน LINE</span></li><li>นำส่งสรรพากรอัตโนมัติ <span class="nb">เลือกรอบนำส่งได้ตามสาขา</span></li><li>เห็นผลการส่งลูกค้า<span class="nb">และผลตรวจรับจากสรรพากร</span><wbr><span class="nb">ในหน้าเดียว</span></li>',
  '<li>Email the PDF to your customer as soon as it\'s' + NB + 'issued</li><li>Send the PDF back to buyers who asked through' + NB + 'LINE</li><li>Submit to the Revenue Department automatically, on a schedule set per' + NB + 'branch</li><li>See customer delivery and Revenue Department acceptance on one' + NB + 'screen</li>'),
 ('alt="หน้าจอคลังเอกสาร DocOne ในระบบ eTaxGo"', 'alt="DocOne document vault screen in eTaxGo"'),
 ('<h3>เก็บ ค้นหา และพร้อมรับการตรวจ</h3>', '<h3>Store, search and stay audit-ready</h3>'),
 ('<li>DocOne คลังเอกสารไม่จำกัดพื้นที่ <span class="nb">ทั้ง PDF และ XML</span></li><li>ค้นหาตามปี เดือน วัน <span class="nb">และดาวน์โหลดเป็น ZIP</span></li><li>Export รายงานรายวัน<span class="nb">และรายเดือนเป็น Excel</span></li><li>ดูประวัติของเอกสารแต่ละใบ<span class="nb">ย้อนหลังได้ครบ</span></li>',
  '<li>DocOne document vault with unlimited storage for PDF and' + NB + 'XML</li><li>Search by year, month or day and download as' + NB + 'ZIP</li><li>Export daily and monthly reports to' + NB + 'Excel</li><li>See the full history of every' + NB + 'document</li>'),

 # why eTaxGo
 ('<h2 id="why-h">มากกว่าการรับรอง<span class="nb">ระดับ Advanced</span> <em><span class="nb">คือระบบ</span><wbr><span class="nb">และทีมผู้เชี่ยวชาญ</span><wbr><span class="nb">ที่ดูแลคุณในทุกขั้นตอน</span></em></h2>',
  '<h2 id="why-h">More than Advanced-level certification: <em>a system and a team of experts with you at every' + NB + 'step</em></h2>'),
 ('aria-label="มาตรฐานและการรับรอง"', 'aria-label="Standards and certifications"'),
 ('alt="Service Provider สำหรับ e-Tax Invoice &amp; e-Receipt"', 'alt="Service Provider for e-Tax Invoice &amp; e-Receipt"'),
 ('alt="ATSI สมาคมอุตสาหกรรมซอฟต์แวร์ไทย"', 'alt="ATSI, Association of Thai Software Industry"'),
 ('<h3>เชื่อมต่อระบบเดิมได้ทุกรูปแบบ</h3><p>Excel, Open API, SFTP, Shopee, Lazada และ LINE <span class="nb">ทีมบัญชีทำงานกับระบบที่คุ้นเคย</span><wbr><span class="nb">ได้ต่อเนื่อง</span> <span class="nb">ไม่ต้องเปลี่ยนวิธีทำงาน</span></p>',
  '<h3>Connects to the systems you already use</h3><p>Excel, Open API, SFTP, Shopee, Lazada and LINE. Your accounting team keeps working in the tools they know, without changing how they' + NB + 'work</p>'),
 ('<h3>หมดกังวลเรื่องพื้นที่เก็บเอกสาร</h3><p>ทุกแพ็กเกจมี DocOne <span class="nb">เก็บ PDF และ XML ได้ไม่จำกัด</span> <span class="nb">ไม่มีค่าเก็บรายเดือนเพิ่ม</span></p>',
  '<h3>No more worrying about storage</h3><p>Every package includes DocOne, with unlimited PDF and XML storage&nbsp;and&nbsp;no extra monthly' + NB + 'fee</p>'),
 ('<h3>บริหารทุกบริษัทและทุกสาขา<span class="nb">ในบัญชีเดียว</span></h3><p>ดูแลทุกนิติบุคคลในเครือจากที่เดียว <span class="nb">ไม่ต้องซื้อหลาย License</span></p>',
  '<h3>Every company and branch in one' + NB + 'account</h3><p>Manage every legal entity in your group from one place, without buying multiple' + NB + 'licenses</p>'),
 ('<h3>ฟอร์มเอกสาร<span class="nb">ตามแบบของบริษัทคุณ</span></h3><p>ทีมเราจัดทำฟอร์ม PDF <span class="nb">ให้เหมือนแบบเดิม</span><wbr><span class="nb">ที่คู่ค้าของคุณคุ้นเคย</span></p>',
  '<h3>Document forms in your company\'s' + NB + 'design</h3><p>Our team builds your PDF form to match the layout your partners already' + NB + 'know</p>'),
 ('<h3><span class="nb">ผู้เชี่ยวชาญ e-Tax</span> <span class="nb">ดูแลตั้งแต่วันแรก</span></h3><p>แนะนำขั้นตอน บ.อ.01 ตั้งค่า <span class="nb">และเชื่อมระบบบัญชี</span> <span class="nb">จนออกเอกสารใบแรกได้จริง</span> <span class="nb">พร้อมทีม Customer Success</span> <span class="nb">ดูแลต่อเนื่อง</span></p>',
  '<h3>e-Tax experts with you from day' + NB + 'one</h3><p>We guide you through Form Bor.Or.01, setup and connecting your accounting system until your first document is issued, and our Customer Success team stays with you after' + NB + 'that</p>'),
 ('<h3>มาตรฐานความปลอดภัยระดับสากล</h3><p>ผ่านการรับรอง <span class="nb">ISO/IEC 27001</span> และ <span class="nb">ISO/IEC 29110</span> <span class="nb">พร้อมผ่านการตรวจประเมินจาก ETDA</span></p>',
  '<h3>International security standards</h3><p>Certified to <span class="nb">ISO/IEC 27001</span> and <span class="nb">ISO/IEC 29110</span>, and assessed by' + NB + 'ETDA</p>'),

 # every sales channel
 ('<h2 id="new-h"><span class="nb">ขายที่ไหน</span> <em><span class="nb">ก็ออก e-Tax ได้</span><wbr><span class="nb">ในระบบเดียว</span></em></h2>',
  '<h2 id="new-h">Wherever you sell, <em>issue e-Tax in one' + NB + 'system</em></h2>'),
 ('<p>eTaxGo ปรับระบบตามหลักเกณฑ์สรรพากร<wbr><span class="nb">และเงื่อนไขของ Marketplace ให้</span> <span class="nb">ทีมบัญชีไม่ต้องตามแก้เอง</span></p>',
  '<p>eTaxGo keeps up with Revenue Department rules and marketplace requirements, so your accounting team doesn\'t have' + NB + 'to</p>'),
 ('<h3><span class="nb">ออกใบกำกับภาษี</span><wbr><span class="nb">ให้อัตโนมัติ</span></h3><p>เชื่อมร้านครั้งเดียว <span class="nb">ระบบออกเอกสารให้ทันที</span><wbr><span class="nb">ที่ผู้ซื้อยืนยันรับสินค้า</span></p>',
  '<h3>Tax invoices issued automatically</h3><p>Connect your shop once, and documents are issued as soon as the buyer confirms' + NB + 'delivery</p>'),
 ('<h3><span class="nb">ยอดตรงกับ</span><wbr><span class="nb">ที่ลูกค้าจ่ายจริง</span></h3><p>ระบบหักโค้ดส่วนลดของร้าน <span class="nb">โค้ดส่วนลด Shopee และ Coins</span> <span class="nb">ออกจากราคาให้อัตโนมัติ</span></p>',
  '<h3>Amounts match what customers actually' + NB + 'paid</h3><p>Shop discount codes, Shopee discount codes and Coins come off the price' + NB + 'automatically</p>'),
 ('<span class="news__tag">ใบแจ้งหนี้</span>', '<span class="news__tag">Invoice</span>'),
 ('<h3><span class="nb">เรียกเก็บเงินแล้ว</span><wbr><span class="nb">ออกใบกำกับภาษีต่อได้ทันที</span></h3><p><span class="nb">ทำได้ในระบบเดียวกัน</span> <span class="nb">ไม่ต้องสลับหลายโปรแกรม</span></p>',
  '<h3>Bill, then issue the tax invoice right' + NB + 'away</h3><p>All in the same system, with no switching between' + NB + 'programs</p>'),
 ('<h3><span class="nb">ส่งเอกสารหลักหมื่นใบ</span><wbr><span class="nb">ในไฟล์เดียว</span></h3><p>ส่งได้สูงสุด <span class="nb"><span class="num">10,000</span> ใบต่อไฟล์</span> <span class="nb">พร้อมรับ PDF, XML</span> <span class="nb">และทะเบียนรายวัน/รายเดือน</span><wbr><span class="nb">กลับอัตโนมัติ</span></p>',
  '<h3>Tens of thousands of documents in one' + NB + 'file</h3><p>Send up to <span class="nb"><span class="num">10,000</span> documents</span> per file and get the PDF, XML and daily/monthly registers back' + NB + 'automatically</p>'),

 # pricing band
 ('<h2 id="price-h">เริ่มต้นเพียง <em class="nb"><span class="num">990</span> บาท/เดือน</em></h2>',
  '<h2 id="price-h">From just <em class="nb"><span class="num">990</span> THB/month</em></h2>'),
 ('<p>ทุกแพ็กเกจรวม<span class="nb">การนำส่งกรมสรรพากร</span> <span class="nb">และ DocOne คลังเอกสาร<span class="nb">ไม่จำกัดพื้นที่</span></span> <span class="nb">เลือกได้ 7 แผน</span><wbr><span class="nb">ตามปริมาณเอกสารของธุรกิจคุณ</span></p>',
  '<p>Every package includes submission to the Revenue Department and the DocOne document vault with unlimited storage. Choose from 7 plans based on how many documents your business' + NB + 'issues</p>'),
 ('<p class="price-band__sub"><span class="nb">ทดลองใช้ฟรี</span> <span class="nb">หรือคุยกับผู้เชี่ยวชาญ 30 นาที</span><wbr><span class="nb">เพื่อดูว่าควรเชื่อมระบบแบบไหน</span></p>',
  '<p class="price-band__sub">Start a free trial, or talk to an expert for 30 minutes to see which connection suits' + NB + 'you</p>'),
 ('<b>ETDA Service Provider</b>ระดับ Advanced</span>', '<b>ETDA Service Provider</b>Advanced level</span>'),
 ('<b>ISO/IEC 27001</b>มาตรฐานความปลอดภัยข้อมูล</span>', '<b>ISO/IEC 27001</b>Information security standard</span>'),
 ('<b class="num">10+ ปี</b>ให้บริการ e-Tax</span>', '<b class="num">10+ years</b>providing e-Tax</span>'),

 # FAQ
 ('<h2 id="faq-h">คำถามที่พบบ่อย</h2>', '<h2 id="faq-h">Frequently asked questions</h2>'),
 ('<p>ไม่พบคำตอบที่ต้องการ? โทร <a', '<p>Can\'t find your answer? Call <a'),
 ('<span><span class="nb">Service Provider</span> กับ <span class="nb">Service Provider Advanced</span> <span class="nb">ต่างกันอย่างไร?</span></span>',
  '<span>What\'s the difference between a Service Provider and a <span class="nb">Service Provider Advanced?</span></span>'),
 ('<p>Service Provider ทั่วไปจัดการแค่การนำส่งข้อมูลที่ธุรกิจจัดทำและลงนามเอง ส่วน Service Provider Advanced อย่าง eTaxGo ดูแลครบตั้งแต่จัดทำ ลงลายมือชื่อดิจิทัล ส่งมอบ นำส่ง จนถึงเก็บรักษา และให้ใช้ CA ของผู้ให้บริการได้ทันที</p>',
  '<p>A standard Service Provider only submits data that the business has created and signed itself. A Service Provider Advanced like eTaxGo handles everything, from creation, digital signature and delivery to submission and storage, and lets you use the provider\'s CA right away.</p>'),
 ('>ต้องขอใบรับรองอิเล็กทรอนิกส์ (CA) เองไหม?<', '>Do I need my own digital certificate (CA)?<'),
 ('<p>ไม่ต้อง ใช้ CA ของ eTaxGo ได้ทันทีโดยไม่มีค่าใช้จ่ายเพิ่ม หรือจะใช้ CA ในนามบริษัทของคุณเองก็ได้</p>',
  '<p>No. You can use eTaxGo\'s CA right away at no extra cost, or use a CA in your own company\'s name.</p>'),
 ('>ก่อนเริ่มใช้ e-Tax ต้องเตรียมอะไรบ้าง?<', '>What do I need before I start with e-Tax?<'),
 ('<p>ยื่นแบบคำขอ บ.อ.01 กับกรมสรรพากรและได้รับอนุมัติ ผู้เชี่ยวชาญของเราแนะนำขั้นตอนให้ตั้งแต่ต้น</p>',
  '<p>File Form Bor.Or.01 with the Revenue Department and get it approved. Our experts guide you through it from the start.</p>'),
 ('>ใช้กับโปรแกรมบัญชีหรือ ERP ที่ใช้อยู่ได้ไหม?<', '>Does it work with my current accounting software or ERP?<'),
 ('<p>ได้ เลือกเชื่อมผ่าน Open API นำเข้าไฟล์ Excel หรือส่งไฟล์ผ่าน SFTP ทีมบัญชีทำงานกับระบบเดิมได้ตามปกติ</p>',
  '<p>Yes. Connect through Open API, import Excel files or send files over SFTP. Your accounting team keeps working in its current system as usual.</p>'),
 ('>ต้องนำส่งข้อมูลให้สรรพากรเองไหม?<', '>Do I have to submit data to the Revenue Department myself?<'),
 ('<p>ไม่ต้อง eTaxGo นำส่งให้อัตโนมัติ เลือกได้ว่าจะนำส่งวันถัดไป ภายใน 3, 5 หรือ 7 วัน หรือรวมส่งในวันที่ 10 ของเดือนถัดไป และแจ้งผลการตรวจรับจากกรมสรรพากรทุกฉบับ</p>',
  '<p>No. eTaxGo submits it automatically. Choose next-day submission, within 3, 5 or 7 days, or one batch on the 10th of the following month. You see the Revenue Department\'s acceptance result for every document.</p>'),
 ('>เอกสารที่ออกไปแล้ว แก้ไขได้ไหม?<', '>Can I edit a document after it\'s issued?<'),
 ('<p>เอกสารภาษีที่ออกแล้วแก้ไขโดยตรงไม่ได้ตามหลักเกณฑ์ของกรมสรรพากร แต่ออกใบเพิ่มหนี้ ใบลดหนี้ ใบแทน หรือยกเลิกเอกสารผ่านระบบได้ โดยเอกสารเดิมยังเก็บไว้ครบเพื่อการตรวจสอบ</p>',
  '<p>Under Revenue Department rules, an issued tax document can\'t be edited directly. You can issue a debit note, credit note or replacement document, or cancel it in the system, and the original stays on file for audit.</p>'),

 # JS
 ("f.format(n) + ' ใบต่อเดือน'", "f.format(n) + ' documents per month'"),
]


# Customer logo marquee label (2026-12-08).
PAIRS += [('aria-label="ลูกค้าที่ใช้ eTaxGo"', 'aria-label="eTaxGo customers"')]

# Tablet line-length fixes on the English output (2026-12-08): later pairs act on the English text.
PAIRS += [('on a schedule set per&nbsp;branch', 'on a schedule set&nbsp;per&nbsp;branch'), ('acceptance on one&nbsp;screen', 'acceptance on&nbsp;one&nbsp;screen'), ('<b>ISO/IEC 27001</b>Information security standard</span>', '<b>ISO/IEC 27001</b>Information security&nbsp;standard</span>')]


# Draft sections (2026-12-16): badge hero, carousel hero, channel map, certificate links.
PAIRS += [
 ('aria-label="ดูหนังสือรับรอง ETDA สพธอ.69-021 (ไฟล์ PDF เปิดในแท็บใหม่)"',
  'aria-label="View the ETDA certificate no. 69-021 (PDF, opens in a new tab)"'),
]


def main():
  th = open(os.path.join(PAGE, 'th.html'), encoding='utf-8').read()
  # Split into alternating [outside, <style>…</style>, outside, …]; only outside parts are translated.
  parts = re.split(r'(<style\b.*?</style>)', th, flags=re.S)
  outside = [i for i in range(0, len(parts), 2)]
  for t, e in PAIRS:
    n = sum(parts[i].count(t) for i in outside)
    assert n, ('not found in th.html', t[:90])
    for i in outside:
      parts[i] = parts[i].replace(t, e)
  left = []
  for i in outside:
    left += [x for x in re.findall(r'[^<>"\n]*[฀-๿][^<>"\n]*', parts[i]) if x.strip()]
  assert not left, ('Thai left in EN', left[:10])
  en = ''.join(parts)
  open(os.path.join(PAGE, 'en.html'), 'w', encoding='utf-8').write(en)
  print('en ok:', len(PAIRS), 'pairs,', len(en), 'bytes')


if __name__ == '__main__':
  main()
