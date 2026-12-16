# -*- coding: utf-8 -*-
"""Build website/pages/etaxgo-service/en.html from th.html.

TH is the source of truth. EN is made by swapping every Thai string for its English pair; every
<style> block is left untouched, so TH/EN CSS stay byte-identical. Each pair must be found, and the
build fails if any Thai is left outside <style>. Never edit en.html by hand: change PAIRS and re-run.

Run:  python3 tools/etaxgo-service/build_en.py
"""
import os, re

S = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.abspath(os.path.join(S, '..', '..', 'website', 'pages', 'etaxgo-service'))
THAI = re.compile('[฀-๿]')

TRIAL = 'Start free trial'
DEMO = 'Book a 30-min demo'

PAIRS = [
 ('<html lang="th">', '<html lang="en">'),
 # head
 ('<title>บริการ e-Tax Invoice & e-Receipt ครบวงจร | eTaxGo</title>',
  '<title>End-to-end e-Tax Invoice & e-Receipt service | eTaxGo</title>'),
 ('content="รับข้อมูลจาก Excel, Web Portal, Open API, SFTP, Shopee, Lazada และ LINE OA ตรวจสอบ ลงลายมือชื่อดิจิทัล ส่งให้ลูกค้า นำส่งกรมสรรพากร และเก็บใน DocOne ไม่จำกัดพื้นที่"',
  'content="Send data from Excel, Web Portal, Open API, SFTP, Shopee, Lazada or LINE OA. eTaxGo checks it, adds a digital signature, sends it to your customer, submits it to the Revenue Department and stores it in DocOne with unlimited space."'),

 # hero
 ('<span class="tx-badge"><span class="ic i-badge-check" aria-hidden="true"></span>บริการ e-Tax Invoice &amp; e-Receipt</span>',
  '<span class="tx-badge"><span class="ic i-badge-check" aria-hidden="true"></span>e-Tax Invoice &amp; e-Receipt service</span>'),
 ('<h1 id="hero-h1"><span class="hero__line"><span class="nb">ระบบ e-Tax Invoice</span> <span class="nb">&amp; e-Receipt ครบวงจร</span></span> <span class="hero__line"><span class="nb">จากข้อมูลการขาย</span> <em><span class="nb">ถึงมือลูกค้า</span><wbr><span class="nb">และสรรพากร</span></em></span></h1>',
  '<h1 id="hero-h1"><span class="hero__line">End-to-end <span class="nb">e-Tax Invoice</span> <span class="nb">&amp; e-Receipt</span></span> <span class="hero__line">from sales data <em>to your customer and the Revenue&nbsp;Department</em></span></h1>'),
 ('<p class="hero__lead">eTaxGo รับข้อมูลจากช่องทางที่คุณใช้อยู่ <span class="nb">ตรวจสอบความถูกต้อง</span> <span class="nb">แปลงเป็นเอกสารตามมาตรฐานสรรพากร</span> <span class="nb">ลงลายมือชื่อดิจิทัล</span> <span class="nb">ส่งให้ลูกค้า</span> <span class="nb">นำส่งกรมสรรพากร</span> และเก็บรักษา<span class="nb">ให้ครบในระบบเดียว</span></p>',
  '<p class="hero__lead">eTaxGo takes data from the channels you already use, checks it, turns it into Revenue Department standard documents, adds a digital signature, sends them to your customer, submits them to the Revenue Department and keeps them safe, all in one&nbsp;system.</p>'),
 ('rel="noopener">ทดลองใช้ฟรี<span class="ic i-arrow-right"', 'rel="noopener">' + TRIAL + '<span class="ic i-arrow-right"'),
 ('<span class="ic i-calendar" aria-hidden="true"></span>ขอ Demo 30 นาที</a>', '<span class="ic i-calendar" aria-hidden="true"></span>' + DEMO + '</a>'),

 # how it works
 ('<h2 id="how-h"><span class="nb">ส่งข้อมูลมาครั้งเดียว</span> <em><span class="nb">ที่เหลือ eTaxGo</span> <span class="nb">ทำให้อัตโนมัติ</span></em></h2>',
  '<h2 id="how-h"><span class="nb">Send your data once.</span> <em>eTaxGo automates <span class="nb">the&nbsp;rest</span></em></h2>'),
 ('<h3>นำเข้าข้อมูล</h3><p>จาก Excel, หน้าเว็บ, Open API, SFTP <span class="nb">หรือร้านค้าออนไลน์</span></p>',
  '<h3>Import data</h3><p>From Excel, the web portal, Open API, SFTP or your online&nbsp;store</p>'),
 ('<h3>ตรวจสอบความถูกต้อง</h3><p>ตรวจข้อมูลภาษีทุกรายการ<span class="nb">ก่อนออกเอกสาร</span></p>',
  '<h3>Check accuracy</h3><p>Every tax detail is checked before a document is&nbsp;issued</p>'),
 ('<h3><span class="nb">แปลงเป็นมาตรฐาน</span></h3><p>สร้างไฟล์ XML และ PDF/A-3 <span class="nb">ตามข้อกำหนดกรมสรรพากร</span></p>',
  '<h3>Convert to&nbsp;standard</h3><p>XML and PDF/A-3 files built to Revenue Department&nbsp;requirements</p>'),
 ('<h3>รับรองเอกสาร</h3><p>ลงลายมือชื่อดิจิทัล<span class="nb">ด้วยใบรับรองของ eTaxGo</span></p>',
  '<h3>Certify</h3><p>Digital signature with eTaxGo&rsquo;s own&nbsp;certificate</p>'),
 ('<h3>ส่งมอบและเก็บรักษา</h3><p>ส่งให้ผู้ซื้อ นำส่งสรรพากร <span class="nb">และเก็บใน DocOne</span></p>',
  '<h3>Deliver and store</h3><p>Sent to the buyer, submitted to the Revenue Department <span class="nb">and stored in&nbsp;DocOne</span></p>'),

 # models
 ('<h2 id="mod-h"><span class="nb">ขายให้องค์กร</span> <span class="nb">หรือขายหน้าร้าน</span><wbr><span class="nb">และออนไลน์</span> <em class="nb">ก็ใช้ eTaxGo ได้</em></h2>',
  '<h2 id="mod-h">Selling to businesses, in store or online? <em><span class="nb">eTaxGo works</span> <span class="nb">for you</span></em></h2>'),
 ('<p>รองรับทั้งธุรกิจ B2B และ B2C <span class="nb">ด้วย 2 รูปแบบการออกเอกสาร</span></p>',
  '<p>Two ways to issue documents, for both B2B and B2C&nbsp;businesses</p>'),
 ('<h3>ธุรกิจออกเอกสารเอง</h3>', '<h3>You issue the documents</h3>'),
 ('<p class="model__desc"><span class="nb">สำหรับธุรกิจที่ขายให้องค์กร</span><wbr><span class="nb">และมีระบบบัญชีหรือ ERP อยู่แล้ว</span> <span class="nb">ส่งข้อมูลการขายจากระบบเดิม</span><wbr><span class="nb">แล้ว eTaxGo <span class="nb">ออกเอกสารให้ทันที</span></span></p>',
  '<p class="model__desc">For businesses that sell to other companies and already have an accounting system or ERP. Send sales data from your current system and eTaxGo issues the documents right&nbsp;away.</p>'),
 ('<ul aria-label="ช่องทางสำหรับ B2B">', '<ul aria-label="Channels for B2B">'),
 ('<h3>ลูกค้าขอใบกำกับภาษีเอง</h3>', '<h3>Customers request their own tax invoices</h3>'),
 ('<p class="model__desc"><span class="nb">สำหรับร้านค้าปลีก ร้านอาหาร</span><wbr><span class="nb">และร้านค้าออนไลน์</span> <span class="nb">ลูกค้าขอใบกำกับภาษีได้เอง</span><wbr><span class="nb">ตลอด 24 ชม.</span> <span class="nb">คุณแค่กดออกเอกสาร</span></p>',
  '<p class="model__desc">For retailers, restaurants and online stores. Customers request a tax invoice themselves, 24 hours a day. <span class="nb">You just click</span> <span class="nb">to issue&nbsp;it.</span></p>'),
 ('<ul aria-label="ช่องทางสำหรับ B2C">', '<ul aria-label="Channels for B2C">'),

 # channels
 ('<h2 id="ch-h"><span class="nb">เชื่อมกับระบบ</span><wbr><span class="nb">ที่คุณใช้อยู่ได้ทันที</span> <em class="nb">ไม่ต้องเปลี่ยนวิธีทำงาน</em></h2>',
  '<h2 id="ch-h">Connect the systems you already use. <em>No&nbsp;change to how you&nbsp;work</em></h2>'),
 ('<p>ใช้หลายช่องทางพร้อมกันได้ในบัญชีเดียว</p>', '<p>Use several channels at once in one&nbsp;account</p>'),
 ('<li>นำเข้าได้ครั้งละสูงสุด <span class="nb"><span class="num">200</span> เอกสาร</span> <span class="nb">(ไฟล์ไม่เกิน 10MB)</span></li><li>ดาวน์โหลด <span class="nb">Template มาตรฐานได้ทันที</span></li><li>Preview และตรวจข้อมูล<span class="nb">ก่อนยืนยันทุกครั้ง</span> <span class="nb">ลดความผิดพลาด</span></li>',
  '<li>Import up to <span class="num">200</span> documents at a time <span class="nb">(files up to&nbsp;10MB)</span></li><li>Download the standard template right&nbsp;away</li><li>Preview and check the data before every confirm, so fewer&nbsp;mistakes</li>'),
 ('<h3>สร้างบน Web Portal</h3>', '<h3>Create on the Web Portal</h3>'),
 ('<li>ออกใบกำกับภาษี ใบเสร็จรับเงิน <span class="nb">ใบเพิ่มหนี้ ใบลดหนี้</span></li><li>Preview ก่อนออกเอกสารจริง</li><li>กรอกเลขผู้เสียภาษี <span class="nb">ระบบดึงชื่อและที่อยู่ให้</span></li>',
  '<li>Issue tax invoices, receipts, debit notes and credit&nbsp;notes</li><li>Preview before you issue the real&nbsp;document</li><li>Enter a tax ID and the name and address fill in for&nbsp;you</li>'),
 ('<li>เชื่อม ERP หรือโปรแกรมบัญชี<span class="nb">กับ eTaxGo โดยตรง</span></li><li>ส่งข้อมูลแล้วระบบออกเอกสารให้อัตโนมัติ <span class="nb">ไม่ต้องคีย์ซ้ำ</span></li><li>ยืนยันตัวตนด้วย OAuth2 <span class="nb">และป้องกันการออกเอกสารซ้ำ</span></li>',
  '<li>Connect your ERP or accounting software directly to&nbsp;eTaxGo</li><li>Send the data and documents are issued automatically, with no&nbsp;re-keying</li><li>OAuth2 authentication and protection against duplicate&nbsp;documents</li>'),
 ('<li>ส่งได้สูงสุด <span class="nb"><span class="num">10,000</span> ใบต่อไฟล์</span></li><li>รับผลกลับพร้อม PDF, XML <span class="nb">และทะเบียนรายวัน/รายเดือน</span></li><li>ทำงานอัตโนมัติ <span class="nb">ไม่ต้องมีคนคอยอัปโหลด</span></li>',
  '<li>Up to <span class="num">10,000</span> documents per&nbsp;file</li><li>Results come back with PDF, XML and daily or monthly&nbsp;registers</li><li>Runs automatically, with no one needed to&nbsp;upload</li>'),
 ('<h3>Shopee และ Lazada</h3>', '<h3>Shopee and Lazada</h3>'),
 ('<h3>LINE OA และ QR Code</h3>', '<h3>LINE OA and QR Code</h3>'),
 ('<li>รองรับการขอใบกำกับภาษีผ่าน LINE</li><li>QR Code แยกตามสาขา <span class="nb">ลูกค้าสแกนที่หน้าร้านได้เลย</span></li><li>ส่ง PDF กลับให้ลูกค้าทาง LINE อัตโนมัติ</li>',
  '<li>Customers can request tax invoices through&nbsp;LINE</li><li>A QR code for each branch that <span class="nb">customers scan in&nbsp;store</span></li><li>The PDF goes back to the customer on LINE&nbsp;automatically</li>'),

 # delivery
 ('<h2 id="dl-h"><span class="nb">ส่งถึงลูกค้าทันที</span> <em><span class="nb">นำส่งสรรพากร</span><wbr><span class="nb">ตามรอบที่คุณเลือก</span></em></h2>',
  '<h2 id="dl-h">Delivered to customers instantly. <em>Submitted to the Revenue Department on your&nbsp;schedule</em></h2>'),
 ('alt="ลูกค้าขอใบกำกับภาษีผ่าน LINE แล้วได้รับ PDF กลับทันที"', 'alt="A customer requests a tax invoice on LINE and gets the PDF back right away"'),
 ('<h3>ส่งเอกสารถึงลูกค้าทันที</h3>', '<h3>Documents reach customers instantly</h3>'),
 ('<li>ส่ง PDF ให้ลูกค้าทางอีเมล<span class="nb">ทันทีที่ออกเสร็จ</span></li><li>ส่งซ้ำได้ครั้งละสูงสุด <span class="nb"><span class="num">50</span> ฉบับจากหน้าเดียว</span></li><li>ส่ง PDF กลับให้ผู้ซื้อที่ขอผ่าน LINE</li><li>ตั้งรหัสผ่าน PDF รายเอกสารได้</li><li>ออกเอกสารเป็นภาษาอังกฤษได้</li>',
  '<li>The PDF is emailed to your customer <span class="nb">as soon as it is&nbsp;issued</span></li><li>Resend up to <span class="num">50</span> documents at once from one&nbsp;page</li><li>The PDF goes back to buyers who asked on&nbsp;LINE</li><li>Set a PDF password per&nbsp;document</li><li>Issue documents in&nbsp;English</li>'),
 ('alt="หน้าจอติดตามการนำส่งกรมสรรพากรในระบบ eTaxGo"', 'alt="eTaxGo screen for tracking Revenue Department submissions"'),
 ('<h3><span><span class="nb">เลือกรอบนำส่ง</span><wbr><span class="nb">กรมสรรพากร</span><wbr><span class="nb">ได้ตามสาขา</span></span></h3>',
  '<h3><span>Choose a Revenue Department submission schedule for each&nbsp;branch</span></h3>'),
 ('<li><b>วันถัดไป</b><span>นำส่งให้อัตโนมัติเวลา <span class="nb"><span class="num">03:00</span> น. ของวันถัดไป</span></span></li>',
  '<li><b>Next day</b><span>Submitted automatically at <span class="nb"><span class="num">03:00</span> the next&nbsp;day</span></span></li>'),
 ('<li><b>กำหนดเอง</b><span>นำส่งภายใน 3, 5 หรือ 7 วัน<span class="nb">หลังออกเอกสาร</span></span></li>',
  '<li><b>Custom</b><span>Submitted within 3, 5 or 7 days after&nbsp;issue</span></li>'),
 ('<li><b>สิ้นเดือน</b><span>นำส่งรวมครั้งเดียว<span class="nb">ในวันที่ 10 ของเดือนถัดไป</span></span></li>',
  '<li><b>Month end</b><span>Submitted together once, on the 10th of the next&nbsp;month</span></li>'),
 ('<span>ระบบแจ้งผลการตรวจรับจากกรมสรรพากร<span class="nb">ทุกฉบับ ไม่ต้องติดตามเอง</span></span>',
  '<span>You are told the Revenue Department&rsquo;s result for every document, so there is nothing to chase&nbsp;yourself</span>'),

 # DocOne
 ('<h2 id="doc-h">DocOne <em class="nb">คลังเอกสารอิเล็กทรอนิกส์</em></h2>', '<h2 id="doc-h">DocOne <em class="nb">document vault</em></h2>'),
 ('<p><span class="nb">เอกสารภาษีทุกใบ</span> <span class="nb">เก็บ ค้นหา และสรุปได้</span><wbr><span class="nb">ในที่เดียว</span></p>',
  '<p>Store, search and summarise every tax document in one&nbsp;place</p>'),
 ('<h3 class="feat2__h">ไม่จำกัดพื้นที่</h3>', '<h3 class="feat2__h">Unlimited storage</h3>'),
 ('<p class="feat2__lead"><span class="nb">เก็บ PDF และ XML ได้ไม่จำกัด</span><wbr><span class="nb">ในทุกแพ็กเกจ</span> <span class="nb">ไม่มีค่าเก็บรายเดือนเพิ่ม</span> <span class="nb">เลิกซื้อแฟ้ม</span> <span class="nb">เลิกเช่าห้องเก็บเอกสาร</span></p>',
  '<p class="feat2__lead">Store unlimited PDF and XML files on every package, with no extra monthly storage fee. No more binders, no more renting a document&nbsp;room.</p>'),
 ('<li><b>ค้นเจอในไม่กี่คลิก</b><span>จัดเก็บให้ตามปี เดือน วัน <span class="nb">ค้นด้วยเลขที่เอกสาร ชื่อลูกค้า หรืออีเมล</span></span></li><li><b>ส่งผู้สอบบัญชีได้ทันที</b><span>ดาวน์โหลดหลายไฟล์ <span class="nb">รวมเป็น ZIP ในครั้งเดียว</span></span></li><li><b>ตรวจย้อนหลังได้ครบ</b><span>ดูประวัติของเอกสารแต่ละใบ <span class="nb">ว่าส่งเมื่อไร ส่งถึงใคร</span></span></li>',
  '<li><b>Found in a few clicks</b><span>Filed by year, month and day. Search by document number, <span class="nb">customer name or&nbsp;email</span></span></li><li><b>Ready for your auditor</b><span>Download many files as one ZIP in a single&nbsp;step</span></li><li><b>A full audit trail</b><span>See each document&rsquo;s history: <span class="nb">when it was sent and to&nbsp;whom</span></span></li>'),
 ('alt="หน้าจอ DocOne ของ eTaxGo: เอกสารจัดเป็นโฟลเดอร์ตามปีและเดือน พร้อมจำนวนเอกสาร"',
  'alt="eTaxGo DocOne screen: documents in folders by year and month, with document counts"'),
 ('<span class="ic i-database" aria-hidden="true"></span>เก็บได้ไม่จำกัด ทุกแพ็กเกจ</span>',
  '<span class="ic i-database" aria-hidden="true"></span>Unlimited on every package</span>'),
 ('<h3 class="feat2__h">รายงานพร้อมใช้</h3>', '<h3 class="feat2__h">Ready-made reports</h3>'),
 ('<p class="feat2__lead"><span class="nb">ยอดขายและภาษีขายสรุปให้อัตโนมัติ</span> <span class="nb">ไม่ต้องรวบรวมจากหลายแหล่ง</span> <span class="nb">ปิดงานบัญชีแต่ละเดือนได้เร็วขึ้น</span></p>',
  '<p class="feat2__lead">Sales and output tax are summarised automatically, with nothing to gather from different places, so you close each month&nbsp;faster.</p>'),
 ('<li><b>เห็นภาพรวมทันที</b><span>สรุปยอดขายรายวัน รายเดือน <span class="nb">และรายปี</span></span></li><li><b>ส่งต่อให้ทีมบัญชีง่าย</b><span>Export รายงานเป็น Excel หรือ CSV</span></li><li><b>ไม่มีเอกสารตกหล่น</b><span>ติดตามสถานะการส่งให้ลูกค้า <span class="nb">และการนำส่งสรรพากร</span></span></li>',
  '<li><b>The big picture at a glance</b><span>Daily, monthly and yearly sales&nbsp;summaries</span></li><li><b>Easy hand-off to accounting</b><span>Export reports to Excel or&nbsp;CSV</span></li><li><b>No missing documents</b><span>Track delivery to customers and Revenue Department&nbsp;submission</span></li>'),
 ('alt="หน้าจอสรุปรายเดือนของ eTaxGo: ยอดขายและภาษีมูลค่าเพิ่มของแต่ละเดือน"',
  'alt="eTaxGo monthly summary screen: sales and VAT for each month"'),
 ('<span class="ic i-table" aria-hidden="true"></span>Export เป็น Excel หรือ CSV</span>',
  '<span class="ic i-table" aria-hidden="true"></span>Export to Excel or CSV</span>'),

 # supported documents
 ('<h2 id="sd-h"><span class="nb">ออกเอกสารภาษีได้</span><em class="nb">ทุกประเภทที่ธุรกิจใช้</em></h2>',
  '<h2 id="sd-h">Issue every tax document <em>your business&nbsp;uses</em></h2>'),
 ('<ul aria-label="เอกสารที่รองรับ">', '<ul aria-label="Supported documents">'),
 ('aria-hidden="true"></span>ใบกำกับภาษี</li>', 'aria-hidden="true"></span>Tax invoice</li>'),
 ('aria-hidden="true"></span>ใบเสร็จรับเงิน/ใบกำกับภาษี</li>', 'aria-hidden="true"></span>Receipt/tax invoice</li>'),
 ('aria-hidden="true"></span>ใบแจ้งหนี้/ใบกำกับภาษี</li>', 'aria-hidden="true"></span>Invoice/tax invoice</li>'),
 ('aria-hidden="true"></span>ใบเพิ่มหนี้</li>', 'aria-hidden="true"></span>Debit note</li>'),
 ('aria-hidden="true"></span>ใบลดหนี้</li>', 'aria-hidden="true"></span>Credit note</li>'),
 ('aria-hidden="true"></span>ใบแทน</li>', 'aria-hidden="true"></span>Replacement document</li>'),
 ('aria-hidden="true"></span>ใบแจ้งยกเลิก</li>', 'aria-hidden="true"></span>Cancellation notice</li>'),
 ('aria-hidden="true"></span>ใบแจ้งหนี้ (Invoice)</li>', 'aria-hidden="true"></span>Invoice</li>'),
 ('alt="ภาพประกอบเอกสารที่มีตราและลายมือชื่อ"', 'alt="Illustration of a document with a seal and signature"'),
 ('<h3>ฟอร์มเอกสาร<span class="nb">ตามแบบของบริษัทคุณ</span></h3><p>ทีมเราจัดทำฟอร์ม PDF <span class="nb">ให้เหมือนแบบเดิม</span><wbr><span class="nb">ที่คู่ค้าของคุณคุ้นเคย</span></p>',
  '<h3>Document forms in your company&rsquo;s own&nbsp;layout</h3><p>Our team builds your PDF form to match the layout your partners already&nbsp;know</p>'),
 ('alt="หน้าจอ eTaxGo พร้อมตัวเลือกบริษัทและสาขาที่มุมซ้ายบน"', 'alt="eTaxGo screen with the company and branch picker at the top left"'),
 ('<h3>บริหารทุกบริษัทและทุกสาขา<span class="nb">ในบัญชีเดียว</span></h3><p>ตั้งเลขที่เอกสาร โลโก้ การส่งอีเมล <span class="nb">และรอบนำส่งสรรพากร</span><wbr><span class="nb">แยกตามสาขาได้</span></p>',
  '<h3>Every company and branch in one&nbsp;account</h3><p>Set document numbers, logos, emails and Revenue Department submission schedules per&nbsp;branch</p>'),
 ('alt="หน้าจอ eTaxGo แสดงผู้ใช้งานและสิทธิ์ที่มุมซ้ายล่าง"', 'alt="eTaxGo screen showing users and permissions at the bottom left"'),
 ('<h3>กำหนดสิทธิ์ผู้ใช้งาน</h3><p>เชิญพนักงานเข้าใช้งาน <span class="nb">และจำกัดให้เห็นเฉพาะบริษัท</span><wbr><span class="nb">ที่รับผิดชอบ</span></p>',
  '<h3>User permissions</h3><p>Invite staff and limit each person to the companies they look&nbsp;after</p>'),

 # CTA
 ('<h2 id="cta-h"><span class="nb">ให้ eTaxGo ดูแล</span><wbr><span class="nb">เอกสารภาษีของคุณ</span> <em class="nb">ตั้งแต่วันนี้</em></h2>',
  '<h2 id="cta-h">Let eTaxGo handle your tax documents, <em class="nb">starting&nbsp;today</em></h2>'),
 ('<p>ทดลองใช้ฟรี <span class="nb">หรือคุยกับผู้เชี่ยวชาญ 30 นาที</span> <span class="nb">เพื่อเลือกช่องทางเชื่อมระบบ</span><wbr><span class="nb">ที่เหมาะกับธุรกิจคุณ</span></p>',
  '<p>Start a free trial, or talk to an expert for 30 minutes to choose the right way to connect your&nbsp;business</p>'),
 ('<span><b>ETDA Service Provider</b>ระดับ Advanced</span>', '<span><b>ETDA Service Provider</b>Advanced level</span>'),
 ('<span><b>ISO/IEC 27001</b>มาตรฐานความปลอดภัยข้อมูล</span>', '<span><b>ISO/IEC 27001</b>Information security standard</span>'),
 ('<span><b class="num">10+ ปี</b>ให้บริการ e-Tax</span>', '<span><b class="num">10+ years</b>providing e-Tax</span>'),

 # JS
 ("f.format(n) + ' ใบต่อเดือน'", "f.format(n) + ' documents per month'"),
]


# Tablet line-length fixes on the English output (2026-12-08): later pairs act on the English text.
PAIRS += [('the companies they look&nbsp;after', 'the companies they&nbsp;look&nbsp;after'), ('submission schedules per&nbsp;branch', 'submission schedules&nbsp;per&nbsp;branch'), ('issues the documents right&nbsp;away.', 'issues the documents&nbsp;right&nbsp;away.'), ('address fill in for&nbsp;you', 'address fill&nbsp;in&nbsp;for&nbsp;you'), ('so you close each month&nbsp;faster.', 'so&nbsp;you&nbsp;close each&nbsp;month&nbsp;faster.'), ('<b>ISO/IEC 27001</b>Information security standard</span>', '<b>ISO/IEC 27001</b>Information security&nbsp;standard</span>')]


# Draft sections (2026-12-16): badge hero, carousel hero, channel map, certificate links.
PAIRS += [
 ('data-label="ภาพรวมเอกสาร"',
  'data-label="Document overview"'),
 ('data-label="ส่งกรมสรรพากร"',
  'data-label="Revenue Department submissions"'),
 ('data-label="สรุปรายเดือน"',
  'data-label="Monthly summary"'),
 ('alt="หน้าจอภาพรวมเอกสารในระบบ eTaxGo"',
  'alt="eTaxGo document overview screen"'),
 ("'เลือกหน้าจอที่จะดู'",
  "'Choose a screen to view'"),
 ('aria-label="ข้อมูลจาก Excel Import, Web Portal, Open API, SFTP, Shopee, Lazada, LINE OA และ QR Code เข้าสู่ eTaxGo แล้วส่งต่อให้ผู้ซื้อ สรรพากร และเก็บใน DocOne"',
  'aria-label="Data from Excel Import, Web Portal, Open API, SFTP, Shopee, Lazada, LINE OA and QR Code goes into eTaxGo, then on to the buyer and the Revenue Department, and is stored in DocOne"'),
 ('<span class="nb">Shopee และ</span> <span class="nb">Lazada</span>',
  '<span class="nb">Shopee and</span> <span class="nb">Lazada</span>'),
 ('<span class="nb">LINE OA และ</span> <span class="nb">QR Code</span>',
  '<span class="nb">LINE OA and</span> <span class="nb">QR Code</span>'),
 ('<span>ผู้ซื้อ</span>',
  '<span>Buyer</span>'),
 ('<span>สรรพากร</span>',
  '<span>Revenue Department</span>'),
 ('<b>เหมาะกับ</b> ทีมบัญชี<span class="nb">ที่ทำงานกับ Excel เป็นหลัก</span></p>',
  '<b>Best for</b> accounting teams that work mainly in&nbsp;Excel</p>'),
 ('<b>เหมาะกับ</b> ธุรกิจที่อยากเริ่มใช้ทันที <span class="nb">ไม่ต้องเชื่อมระบบ</span></p>',
  '<b>Best for</b> businesses that want to start now, with no&nbsp;integration</p>'),
 ('<b>เหมาะกับ</b> องค์กรที่มี ERP <span class="nb">หรือระบบบัญชีของตัวเอง</span></p>',
  '<b>Best for</b> companies with an ERP or their own accounting&nbsp;system</p>'),
 ('<b>เหมาะกับ</b> องค์กรที่ออกเอกสาร<span class="nb">หลักหมื่นใบต่อเดือน</span></p>',
  '<b>Best for</b> companies issuing tens of thousands of documents a&nbsp;month</p>'),
 ('<b>เหมาะกับ</b> <span class="nb">ร้านค้าออนไลน์</span><wbr><span class="nb">บน Marketplace</span></p>',
  '<b>Best for</b> online stores on&nbsp;marketplaces</p>'),
 ('<b>เหมาะกับ</b> ร้านค้าปลีก<wbr><span class="nb">และร้านอาหาร</span><wbr><span class="nb">ที่มีหลายสาขา</span></p>',
  '<b>Best for</b> retailers and restaurants with several&nbsp;branches</p>'),
 ('<li>เชื่อมร้านได้จากหน้าตั้งค่า</li><li>ออกใบกำกับภาษีให้ออเดอร์<wbr><span class="nb">ที่ผู้ซื้อขอ</span> <span class="nb">พร้อมหักส่วนลดให้ถูกต้อง</span></li><li>Lazada ออกเอกสารให้ทันที<span class="nb">ที่ผู้ซื้อยืนยันรับสินค้า</span></li>',
  '<li>Connect your store from the settings&nbsp;page</li><li>Issue tax invoices for orders where the buyer asks for one, with discounts applied&nbsp;correctly</li><li>Lazada documents are issued as soon as the buyer confirms&nbsp;delivery</li>'),
]


def main():
  th = open(os.path.join(PAGE, 'th.html'), encoding='utf-8').read()
  parts = re.split(r'(<style\b.*?</style>)', th, flags=re.S)  # odd indexes are style blocks
  for t, e in PAIRS:
    n = sum(parts[i].count(t) for i in range(0, len(parts), 2))
    assert n, ('not found in th.html', t[:90])
    for i in range(0, len(parts), 2):
      parts[i] = parts[i].replace(t, e)
  en = ''.join(parts)
  outside = ''.join(parts[0::2])
  left = [x.strip() for x in re.findall(r'[^<>"\n]*[฀-๿][^<>"\n]*', outside) if x.strip()]
  assert not left, ('Thai left in EN', left[:10])
  open(os.path.join(PAGE, 'en.html'), 'w', encoding='utf-8').write(en)
  print('en ok', len(PAIRS), 'pairs', len(en), 'bytes')


if __name__ == '__main__':
  main()
