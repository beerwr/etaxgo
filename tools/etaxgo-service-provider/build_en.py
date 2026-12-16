# -*- coding: utf-8 -*-
"""Build website/pages/etaxgo-service-provider/en.html from th.html.

Same method as tools/etaxgo-home/build_en.py: every Thai string outside the <style> blocks is
swapped for its English pair, so the <style> blocks stay byte-identical and TH/EN CSS parity holds.
Each pair must be found; any Thai left outside <style> fails the build. Wording shared with Home
(compare table, certificate logos, CTA trust list) uses Home's English.
TH is the source of truth: change th.html, then re-run:  python3 tools/etaxgo-service-provider/build_en.py
"""
import os, re

S = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.abspath(os.path.join(S, '..', '..', 'website', 'pages', 'etaxgo-service-provider'))
NB = '&nbsp;'
STD = 'Standard provider'
LIST = 'https://www.etda.or.th/th/Our-Service/edsp/list_provider.aspx'

PAIRS = [
 ('<html lang="th">', '<html lang="en">'),
 ('<title>eTaxGo ผู้ให้บริการ e-Tax ระดับ Advanced ที่ ETDA รับรอง | eTaxGo</title>',
  '<title>eTaxGo, an ETDA-certified Advanced-level e-Tax Service Provider | eTaxGo</title>'),
 ('content="eTaxGo เป็น 1 ใน 17 ผู้ให้บริการที่ ETDA รับรองให้จัดทำและนำส่งข้อมูล e-Tax Invoice &amp; e-Receipt (EMG) ตามมาตรฐาน ขมธอ. 35-2567 ใช้ CA ของ eTaxGo ได้ทันที ดูแลครบตั้งแต่จัดทำจนถึงเก็บรักษา"',
  'content="eTaxGo is one of 17 providers certified by ETDA to create and submit e-Tax Invoice &amp; e-Receipt data (EMG) under ETDA Recommendation 35-2567. Use eTaxGo\'s CA right away, with everything handled from creation to storage."'),
 # comments
 # hero
 ('<h1 id="hero-h1"><span class="hero__line"><span class="nb">eTaxGo ผู้ให้บริการ e-Tax</span></span> <span class="hero__line"><em class="nb">ระดับ Advanced</em></span> <span class="hero__line"><span class="nb">ที่ได้รับการรับรองจาก ETDA</span></span></h1>',
  '<h1 id="hero-h1"><span class="hero__line"><span class="nb">eTaxGo, an</span> <em class="nb">Advanced-level</em></span> <span class="hero__line"><span class="nb">e-Tax provider</span></span> <span class="hero__line"><span class="nb">certified by ETDA</span></span></h1>'),
 ('<p class="hero__lead"><span class="nb">ดูแลเอกสาร e-Tax ให้ครบ</span> <span class="nb">ตั้งแต่จัดทำจนถึงเก็บรักษา</span> <span class="nb">โดยคุณไม่ต้องขอใบรับรองเอง</span></p>',
  '<p class="hero__lead">We handle your e-Tax documents from creation to storage, and you never need to get your own' + NB + 'certificate.</p>'),
 ('<span class="ic i-calendar" aria-hidden="true"></span>คุยกับผู้เชี่ยวชาญ</a>', '<span class="ic i-calendar" aria-hidden="true"></span>Talk to an expert</a>'),
 ('<span class="ic i-file-check" aria-hidden="true"></span>หนังสือรับรอง สพธอ.69-021<span class="sr-only"> (ไฟล์ PDF บนเว็บไซต์ ETDA)</span>',
  '<span class="ic i-file-check" aria-hidden="true"></span>ETDA certificate 69-021<span class="sr-only"> (PDF on the ETDA website)</span>'),
 # about
 ('<h2 id="what-h"><span class="nb">ผู้ให้บริการที่ ETDA</span> <span class="nb">ตรวจประเมินและรับรอง</span> <em><span class="nb">ให้ทำงานเอกสาร e-Tax</span> <span class="nb">แทนธุรกิจได้</span></em></h2>',
  '<h2 id="what-h">A provider assessed and certified by ETDA <em>to handle e-Tax documents for your' + NB + 'business</em></h2>'),
 ('<p>ธุรกิจที่ออก <span class="nb">e-Tax Invoice &amp; e-Receipt</span> <span class="nb">ต้องจัดทำ ส่งมอบ นำส่ง</span> <span class="nb">และเก็บรักษาเอกสาร</span><span class="nb">ตามเกณฑ์กรมสรรพากร</span> <span class="nb">Service Provider <span class="nb">คือผู้ให้บริการ</span></span><span class="nb">ที่ผ่านการตรวจประเมินระบบจาก ETDA</span> <span class="nb">และได้รับการรับรอง</span><span class="nb">ให้ทำหน้าที่เหล่านี้แทนธุรกิจได้</span> <span class="nb">ธุรกิจจึงไม่ต้องลงทุนวางระบบเอง</span></p>',
  '<p>A business that issues <span class="nb">e-Tax Invoice &amp; e-Receipt</span> must create, deliver, submit and store its documents to Revenue Department rules. A Service Provider is a company whose system ETDA has assessed and certified to do this work for you, so you don\'t have to build the system' + NB + 'yourself.</p>'),
 ('<h3 class="about-sub">หน้าที่ที่ eTaxGo ทำแทนคุณ</h3>', '<h3 class="about-sub">What eTaxGo does for you</h3>'),
 ('<h3>จัดทำ</h3><p>สร้าง XML และ PDF/A-3 <span class="nb">ตามสเปกสรรพากร</span></p>',
  '<h3>Create</h3><p>XML and PDF/A-3 built to Revenue Department' + NB + 'specs</p>'),
 ('<h3>ลงนามและส่งมอบ</h3><p>ลงลายมือชื่อดิจิทัล <span class="nb">แล้วส่งให้ผู้ซื้อ</span></p>',
  '<h3>Sign and deliver</h3><p>Digitally signed, then sent to your' + NB + 'buyer</p>'),
 ('<h3>นำส่ง</h3><p>ส่งข้อมูลถึงกรมสรรพากร<span class="nb">พร้อมแจ้งผล</span></p>',
  '<h3>Submit</h3><p>Data sent to the Revenue Department, with the' + NB + 'result</p>'),
 ('<h3>เก็บรักษา</h3><p>เก็บใน DocOne <span class="nb">ค้นหาย้อนหลังได้ทุกเมื่อ</span></p>',
  '<h3>Store</h3><p>Kept in the DocOne document vault, searchable any' + NB + 'time</p>'),
 # new standard
 ('<h2 id="std-h"><span class="nb">มาตรฐานใหม่เข้มงวดขึ้น</span> <em><span class="nb">และ eTaxGo</span> <span class="nb">ผ่านการรับรองแล้ว</span></em></h2>',
  '<h2 id="std-h">A stricter new standard, <em>and eTaxGo is already' + NB + 'certified</em></h2>'),
 ('<p><span class="nb">ตั้งแต่ 1 เม.ย. 2568</span> <span class="nb">ETDA ใช้มาตรฐาน ขมธอ. 35-2567</span> <span class="nb">ที่คุมเข้มเรื่องความปลอดภัยของข้อมูลมากขึ้น</span> <span class="nb">ผู้ให้บริการทุกราย</span><span class="nb">ต้องผ่านการตรวจประเมินใหม่</span> <span class="nb">และ eTaxGo ผ่านการรับรอง</span><span class="nb">ในประเภทจัดทำและนำส่งข้อมูล (EMG)</span></p>',
  '<p>Since <span class="nb">1 April 2025,</span> ETDA has applied <span class="nb">ETDA Recommendation 35-2567,</span> with tighter data security rules. Every provider had to be assessed again, and eTaxGo is certified in the data creation and submission category' + NB + '(EMG).</p>'),
 ('<h3>ตัวแทนยื่นแบบภาษี</h3><p>จัดทำและยื่นแบบแสดงรายการภาษี<span class="nb">แทนผู้เสียภาษี</span></p>',
  '<h3>Tax filing agent</h3><p>Prepares and files tax returns for' + NB + 'taxpayers</p>'),
 ('<h3><span class="nb">ตัวแทนอากรแสตมป์</span></h3><p>จัดทำและยื่นขอเสียอากรแสตมป์<span class="nb">เป็นตัวเงิน</span></p>',
  '<h3><span class="nb">Stamp duty agent</span></h3><p>Prepares and files stamp duty paid in' + NB + 'cash</p>'),
 ('<h3>นำส่งข้อมูล e-Tax</h3><p>นำส่งข้อมูลใบกำกับภาษี<span class="nb">และใบรับอิเล็กทรอนิกส์</span></p><span class="sp-types__count">ได้รับการรับรอง <b class="num">2</b> ราย</span>',
  '<h3>e-Tax data submission</h3><p>Submits e-Tax Invoice and e-Receipt' + NB + 'data</p><span class="sp-types__count"><b class="num">2</b> providers certified</span>'),
 ('<h3><span class="nb">จัดทำและนำส่ง</span><span class="nb">ข้อมูล e-Tax</span></h3><p>จัดทำและนำส่งข้อมูลใบกำกับภาษี<span class="nb">และใบรับอิเล็กทรอนิกส์</span> <span class="nb">หรือ Service Provider Advanced</span></p><span class="sp-types__tag"><span class="ic i-badge-check" aria-hidden="true"></span><span><span class="nb">eTaxGo คือ 1 ใน 17 บริษัทในไทย</span> <span class="nb">ที่ ETDA รับรองมาตรฐาน EMG</span></span></span>',
  '<h3>e-Tax data creation and submission</h3><p>Creates and submits e-Tax Invoice and e-Receipt data, also called <span class="nb">Service Provider Advanced</span></p><span class="sp-types__tag"><span class="ic i-badge-check" aria-hidden="true"></span><span>eTaxGo is one of 17 companies in Thailand certified by ETDA for' + NB + 'EMG</span></span>'),
 ('<p class="sec-note"><span class="nb">จำนวนผู้ได้รับการรับรองจาก</span><span class="nb"><a class="tx-link" href="' + LIST + '" target="_blank" rel="noopener">รายชื่อบนเว็บไซต์ ETDA</a> ณ พ.ย. 2569</span></p>',
  '<p class="sec-note">Counts from the <a class="tx-link" href="' + LIST + '" target="_blank" rel="noopener">provider list on the ETDA website</a>, as of November' + NB + '2026</p>'),
 # compare
 ('<h2 id="cmp-h"><span class="nb">Service Provider ทั่วไป</span> <span class="nb">กับ Service Provider</span> <span class="nb">Advanced <em class="keep">ต่างกันอย่างไร</em></span></h2>',
  '<h2 id="cmp-h">How a standard Service Provider <em>differs from Service Provider' + NB + 'Advanced</em></h2>'),
 ('<p class="adv-lead"><span class="nb">ทั้งสองแบบได้รับการรับรอง</span><span class="nb">ให้นำส่งข้อมูล e-Tax ได้</span> <span class="nb">แต่ขอบเขตงาน ค่าใช้จ่าย</span> <span class="nb">และมาตรฐานความปลอดภัยต่างกันมาก</span></p>',
  '<p class="adv-lead">Both are certified to submit e-Tax data, but their scope, costs and security standards are very' + NB + 'different.</p>'),
 ('aria-label="เปรียบเทียบ Service Provider Advanced (eTaxGo) กับ Service Provider ทั่วไป"',
  'aria-label="Service Provider Advanced (eTaxGo) compared with a standard Service Provider"'),
 ('<span class="sr-only">หัวข้อ</span>', '<span class="sr-only">Topic</span>'),
 ('<small>ผู้ให้บริการจัดทำและนำส่งข้อมูล (EMG)</small>', '<small>Creates and submits data (EMG)</small>'),
 ('<b>Service Provider ทั่วไป</b><small>ผู้ให้บริการนำส่งข้อมูล (EMD)</small>', '<b>Standard Service Provider</b><small>Submits data only (EMD)</small>'),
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
 # why Advanced
 ('<h3 class="dk-head"><span class="nb">ทำไมต้องเลือก</span><span class="nb">ผู้ให้บริการระดับ Advanced</span></h3>',
  '<h3 class="dk-head">Why choose an Advanced-level' + NB + 'provider</h3>'),
 ('<p class="dk-sub">เพราะคุณได้มากกว่าการนำส่งข้อมูล</p>', '<p class="dk-sub">Because you get more than data' + NB + 'submission</p>'),
 ('<h3>เลือก CA ได้ตามต้องการ</h3><p>ใช้ใบรับรองของ eTaxGo <span class="keep">ได้ทันที</span> <span class="nb">หรือใช้ใบรับรอง</span><span class="nb">ในนามบริษัทของคุณเอง</span></p>',
  '<h3>Choose your CA</h3><p>Use eTaxGo\'s certificate right away, or one in your company\'s' + NB + 'name</p>'),
 ('<h3>ไม่มีค่าใช้จ่าย CA เพิ่ม</h3><p>เมื่อใช้ CA ของ eTaxGo <span class="nb">ไม่ต้องจ่ายค่าขอใบรับรอง</span> <span class="nb">หรือลงทุน HSM เอง</span></p>',
  '<h3>No extra CA cost</h3><p>With eTaxGo\'s CA, you don\'t pay for a certificate or invest in your own' + NB + 'HSM</p>'),
 ('<h3>ครบวงจรในเจ้าเดียว</h3><p>จัดทำจนถึงเก็บรักษา<span class="keep">อยู่ที่ eTaxGo</span> <span class="nb">มีปัญหาไม่ต้องประสานหลายฝ่าย</span></p>',
  '<h3>One provider, end to end</h3><p>Creation to storage all sits with eTaxGo, so there\'s one team to call if anything goes' + NB + 'wrong</p>'),
 ('<h3>ปลอดภัยกว่าระดับพื้นฐาน</h3><p>ผ่านข้อกำหนด<span class="keep">ระดับสูง</span><span class="nb">ที่ครอบคลุมมากกว่า</span><span class="nb">ผู้ให้บริการนำส่งข้อมูล</span></p>',
  '<h3>Safer than the basic level</h3><p>Meets higher requirements that cover more than a data-submission' + NB + 'provider</p>'),
 # security
 ('<h2 id="sec-h"><span class="nb">มาตรฐานความปลอดภัย</span> <em><span class="nb">ที่สถาบันการเงินชั้นนำ</span><span class="nb">ไว้วางใจ</span></em></h2>',
  '<h2 id="sec-h">Security standards <em>trusted by leading financial' + NB + 'institutions</em></h2>'),
 ('<p><span class="nb">ทุกเอกสารลงลายมือชื่อดิจิทัล</span><span class="nb">และตรวจสอบต้นฉบับได้</span> <span class="nb">ข้อมูลของคุณได้รับการปกป้อง</span><span class="nb">ตามข้อกำหนดระดับสูงของ ETDA</span></p>',
  '<p>Every document is digitally signed and can be verified as the original. Your data is protected to ETDA\'s higher' + NB + 'requirements.</p>'),
 ('aria-label="มาตรฐานและการรับรอง"', 'aria-label="Standards and certifications"'),
 ('alt="Service Provider สำหรับ e-Tax Invoice &amp; e-Receipt"', 'alt="Service Provider for e-Tax Invoice &amp; e-Receipt"'),
 ('alt="ATSI สมาคมอุตสาหกรรมซอฟต์แวร์ไทย"', 'alt="ATSI, Association of Thai Software Industry"'),
 ('<h3>ลายมือชื่อดิจิทัลมาตรฐาน PKI</h3><p>ลงนามทั้งไฟล์ XML (XAdES) <span class="nb">และ PDF (PAdES) ผ่าน HSM</span></p>',
  '<h3>PKI digital signature</h3><p>Both XML (XAdES) and PDF (PAdES) files signed through an' + NB + 'HSM</p>'),
 ('<h3>PDF/A-3 ฝังไฟล์ XML</h3><p>เอกสารไฟล์เดียวครบ <span class="nb">ตรวจสอบต้นฉบับได้</span><span class="nb">ตามเกณฑ์กรมสรรพากร</span></p>',
  '<h3>PDF/A-3 with embedded XML</h3><p>One complete file you can verify as the original, to Revenue Department' + NB + 'rules</p>'),
 ('<h3>นำส่งผ่าน ebXML</h3><p>เชื่อมต่อระบบกรมสรรพากร<span class="keep">ตามข้อกำหนด</span> <span class="nb">พร้อมรับผลการตรวจรับกลับ</span></p>',
  '<h3>Submission over ebXML</h3><p>Connects to the Revenue Department system as required and receives the acceptance' + NB + 'result</p>'),
 ('<h3><span class="nb">ISO/IEC 27001</span> <span class="nb">และ ISO/IEC 29110</span></h3><p>ระบบบริหารความมั่นคงปลอดภัยสารสนเทศ<span class="nb">และกระบวนการพัฒนาซอฟต์แวร์</span><span class="nb">ได้มาตรฐานสากล</span> <span class="nb">พร้อมผ่านการตรวจประเมินจาก ETDA</span> <span class="nb">ตาม ขมธอ. 35-2567</span></p>',
  '<h3><span class="nb">ISO/IEC 27001</span> and <span class="nb">ISO/IEC 29110</span></h3><p>Information security management and software development to international standards, assessed by ETDA under <span class="nb">ETDA Recommendation 35-2567</span></p>'),
 ('<h3>เก็บประวัติทุกการเปลี่ยนแปลง</h3><p>ตรวจสอบย้อนหลังได้ว่า<span class="keep">เอกสารแต่ละใบ</span><span class="nb">ถูกสร้าง ส่ง และนำส่งเมื่อไร</span></p>',
  '<h3>Every change on record</h3><p>See when each document was created, delivered and' + NB + 'submitted</p>'),
 ('<h3>รองรับงานปริมาณสูง</h3><p>ระบบพร้อมให้บริการ<span class="keep">ตลอด 24 ชม.</span> <span class="nb">ประมวลผลกว่า <span class="num">1.5</span> ล้าน</span><span class="nb">ธุรกรรมต่อเดือน</span></p>',
  '<h3>Built for high volume</h3><p>Available 24 hours a day, processing over <span class="nb"><span class="num">1.5</span> million</span> transactions a' + NB + 'month</p>'),
 # steps
 ('<h2 id="steps-h"><span class="nb">เริ่มใช้ e-Tax กับ eTaxGo</span> <em class="nb">ใน 4 ขั้นตอน</em></h2>',
  '<h2 id="steps-h">Start e-Tax with eTaxGo <em class="nb">in 4 steps</em></h2>'),
 ('<h3>ยื่นแบบคำขอ บ.อ.01</h3><p>ยื่นกับกรมสรรพากรเพื่อขออนุมัติ <span class="nb">ผู้เชี่ยวชาญของเรา</span><span class="nb">แนะนำขั้นตอนให้</span></p>',
  '<h3>File Form Bor.Or.01</h3><p>Apply to the Revenue Department for approval. Our experts guide you' + NB + 'through</p>'),
 ('<h3>เลือกใบรับรอง</h3><p>ใช้ CA ของ eTaxGo <span class="keep">ได้ทันที</span> <span class="nb">หรือใช้ของบริษัทคุณเอง</span></p>',
  '<h3>Choose a' + NB + 'certificate</h3><p>Use eTaxGo\'s CA right away, or your company\'s' + NB + 'own</p>'),
 ('<h3>ตั้งค่าและเชื่อมระบบ</h3><p>ตั้งค่าบริษัท สาขา <span class="nb">และเลือกช่องทางส่งข้อมูล</span><span class="nb">ที่เหมาะกับทีม</span></p>',
  '<h3>Set up and connect</h3><p>Set up your company and branches, and pick the data channel that suits your' + NB + 'team</p>'),
 ('<h3><span class="nb">เริ่มออกเอกสาร</span></h3><p>eTaxGo จัดทำ ลงนาม <span class="keep">ส่งมอบ</span> <span class="nb">นำส่ง และเก็บรักษาให้</span></p>',
  '<h3><span class="nb">Start issuing</span></h3><p>eTaxGo creates, signs, delivers, submits and stores for' + NB + 'you</p>'),
 # FAQ
 ('<h2 id="faq-h">คำถามเกี่ยวกับ Service Provider</h2>', '<h2 id="faq-h">Service Provider' + NB + 'questions</h2>'),
 ('<p>ไม่พบคำตอบที่ต้องการ? โทร <a', '<p>Can\'t find your answer? Call <a'),
 ('aria-controls="fa0">EMG คืออะไร?<span', 'aria-controls="fa0">What is EMG?<span'),
 ('<p>EMG คือประเภทผู้ให้บริการจัดทำและนำส่งข้อมูลใบกำกับภาษีและใบรับอิเล็กทรอนิกส์ตามมาตรฐาน ขมธอ. 35-2567 ซึ่งตลาดเรียกกันว่า Service Provider Advanced และ eTaxGo ได้รับการรับรองในประเภทนี้</p>',
  '<p>EMG is the category of provider that creates and submits e-Tax Invoice and e-Receipt data under ETDA Recommendation 35-2567, known in the market as Service Provider Advanced. eTaxGo is certified in this category.</p>'),
 ('aria-controls="fa1">ใช้ใบรับรองอิเล็กทรอนิกส์ (CA) ของบริษัทเองได้ไหม?<span', 'aria-controls="fa1">Can I use my company\'s own digital certificate (CA)?<span'),
 ('<p>ได้ คุณเลือกได้ว่าจะใช้ CA ของ eTaxGo ซึ่งไม่มีค่าใช้จ่ายเพิ่ม หรือใช้ CA ในนามบริษัทของคุณเอง</p>',
  '<p>Yes. You can use eTaxGo\'s CA at no extra cost, or a CA in your company\'s own name.</p>'),
 ('aria-controls="fa2">ต้องยื่นอะไรกับกรมสรรพากรก่อนเริ่มใช้?<span', 'aria-controls="fa2">What do I file with the Revenue Department first?<span'),
 ('<p>ต้องยื่นแบบคำขอ บ.อ.01 และได้รับอนุมัติจากกรมสรรพากร ผู้เชี่ยวชาญของ eTaxGo แนะนำขั้นตอนให้ตั้งแต่ต้น</p>',
  '<p>File Form Bor.Or.01 with the Revenue Department and get it approved. eTaxGo experts guide you through it from the start.</p>'),
 ('aria-controls="fa3">ตรวจสอบใบรับรองของ eTaxGo ได้ที่ไหน?<span', 'aria-controls="fa3">Where can I check eTaxGo\'s certification?<span'),
 ('<p>ดูได้จาก<a class="tx-link" href="' + LIST + '" target="_blank" rel="noopener" aria-label="รายชื่อผู้ได้รับการรับรองบนเว็บไซต์ ETDA">รายชื่อผู้ได้รับการรับรองบนเว็บไซต์ ETDA</a> ภายใต้หนังสือรับรองเลขที่ สพธอ.69-021 ในนามบริษัท โกไฟว์ จำกัด</p>',
  '<p>In the <a class="tx-link" href="' + LIST + '" target="_blank" rel="noopener" aria-label="List of certified providers on the ETDA website">list of certified providers on the ETDA website</a>, under certificate no. 69-021 in the name of Gofive Co.,' + NB + 'Ltd.</p>'),
 # closing CTA
 ('<h2 id="cta-h"><span class="nb">ใช้ e-Tax กับผู้ให้บริการ</span> <em class="nb">ระดับ Advanced</em></h2>',
  '<h2 id="cta-h">Run e-Tax with a provider <em>certified at Advanced' + NB + 'level</em></h2>'),
 ('<p><span class="nb">ทดลองใช้ฟรี</span> <span class="nb">หรือคุยกับผู้เชี่ยวชาญเรื่อง บ.อ.01</span> <span class="nb"><span class="nb">และการเลือกใบรับรอง</span><span class="nb">ที่เหมาะกับธุรกิจคุณ</span></span></p>',
  '<p>Start a free trial, or talk to an expert about Form Bor.Or.01 <span class="nb">and the right certificate for your business.</span></p>'),
 ('rel="noopener">ทดลองใช้ฟรี<span class="ic i-arrow-right"', 'rel="noopener">Start free trial<span class="ic i-arrow-right"'),
 ('<span class="ic i-calendar" aria-hidden="true"></span>ขอ Demo 30 นาที</a>', '<span class="ic i-calendar" aria-hidden="true"></span>Book a 30-min demo</a>'),
 ('<b>ETDA Service Provider</b>ระดับ Advanced</span>', '<b>ETDA Service Provider</b>Advanced level</span>'),
 ('<b>ISO/IEC 27001</b>มาตรฐานความปลอดภัยข้อมูล</span>', '<b>ISO/IEC 27001</b>Information security' + NB + 'standard</span>'),
 ('<b class="num">10+ ปี</b>ให้บริการ e-Tax</span>', '<b class="num">10+ years</b>providing e-Tax</span>'),
 # shared script
 ("f.format(n) + ' ใบต่อเดือน'", "f.format(n) + ' documents per month'"),
]


# Draft sections (2026-12-16): badge hero, carousel hero, channel map, certificate links.
PAIRS += [
 ('aria-label="ดูหนังสือรับรอง ETDA สพธอ.69-021 (ไฟล์ PDF เปิดในแท็บใหม่)"',
  'aria-label="View the ETDA certificate no. 69-021 (PDF, opens in a new tab)"'),
 ('unchanged (user, 2026-12-16: "เอาตาม 100%")',
  'unchanged (user, 2026-12-16)'),
 ('<span>สพธอ.69-021</span>',
  '<span>No. 69-021</span>'),
 ('<span class="nb">ผู้ให้บริการที่ ETDA รับรอง</span> <em class="nb">ระดับ Advanced</em>',
  '<span class="nb">ETDA-certified provider</span> <em class="nb">Advanced level</em>'),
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
  # Wrap each one in text nodes inside <main> with the page class .keep (always nowrap).
  a, b = en.index('<main'), en.index('</main>')
  bits = re.split(r'(<[^>]+>)', en[a:b])
  for i in range(0, len(bits), 2):
    bits[i] = re.sub(r'(?<![\w/-])([A-Za-z][\w/]*-[A-Za-z][\w-]*)', r'<span class="keep">\1</span>', bits[i])
  en = en[:a] + ''.join(bits) + en[b:]
  open(os.path.join(PAGE, 'en.html'), 'w', encoding='utf-8').write(en)
  print('en ok', len(PAIRS), 'pairs', len(en), 'bytes')


if __name__ == '__main__':
  main()
