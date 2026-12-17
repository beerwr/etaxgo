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


FLEX = re.compile(r'class="[^"]*\b(?:tx-eyebrow|tx-badge|tx-btn|faq-q|card-link)\b')

# Longest Thai string first, so a short pair never cuts into a longer one. English wording: docs/pages/etaxgo-*.md.
PAIRS = [
 ('<html lang="th">',
  '<html lang="en">'),
 ('<title>บริการ e-Tax Invoice & e-Receipt ครบวงจร | eTaxGo</title>',
  '<title>End-to-end e-Tax Invoice & e-Receipt service | eTaxGo</title>'),
 ('eTaxGo รับข้อมูลจากช่องทางที่คุณใช้อยู่ <span class="nb">ตรวจสอบความถูกต้อง</span> <span class="nb">แปลงเป็นเอกสารตามมาตรฐานสรรพากร</span> <span class="nb">ลงลายมือชื่อดิจิทัล</span> <span class="nb">ส่งให้ลูกค้า นำส่งกรมสรรพากร</span> <span class="nb">และเก็บรักษา ให้ครบในระบบเดียว</span>',
  'eTaxGo takes data from the channels you already use, checks it, turns it into Revenue Department standard documents, adds a digital signature, sends them to your customer, submits them to the Revenue Department and stores them, all in one&nbsp;system.'),
 ('<span class="hero__line"><span class="nb">ระบบ e-Tax Invoice &amp; e-Receipt</span> <span class="nb">ครบวงจร</span></span> <span class="hero__line"><span class="nb">จากข้อมูลการขาย</span> <em><span class="nb">ถึงมือลูกค้า</span> <span class="nb">และสรรพากร</span></em></span>',
  '<span class="hero__line">End-to-end <span class="nb">e-Tax Invoice</span> <span class="nb">&amp; e-Receipt</span></span> <span class="hero__line">from sales data <em>to your customer and the Revenue&nbsp;Department</em></span>'),
 ('<span class="nb">สำหรับธุรกิจที่ขายให้องค์กร</span><wbr><span class="nb">และมีระบบบัญชีหรือ ERP อยู่แล้ว</span> <span class="nb">ส่งข้อมูลการขายจากระบบเดิม</span><wbr><span class="nb">แล้ว eTaxGo <span class="keep">ออกเอกสารให้ทันที</span></span>',
  'For businesses that sell to other companies and already have an accounting system or ERP. Send sales data from your current system and eTaxGo issues the documents&nbsp;right&nbsp;away.'),
 ('<span class="nb">สำหรับร้านค้าปลีก ร้านอาหาร</span><wbr><span class="nb">และร้านค้าออนไลน์</span> <span class="nb">ลูกค้าขอใบกำกับภาษีได้เอง</span><wbr><span class="nb">ตลอด 24 ชม.</span> <span class="nb">คุณแค่กดออกเอกสาร</span>',
  'For retailers, restaurants and online stores. Customers request a tax invoice themselves, 24 hours a day. <span class="nb">You just click</span> <span class="nb">to issue&nbsp;it.</span>'),
 ('<img class="lg-light" src="../../asset/etaxgo-service-page/logo-square-lazada.webp" width="192" height="192" alt="" loading="lazy" decoding="async"></span><span>Shopee และ Lazada</span>',
  '<img class="lg-light" src="../../asset/etaxgo-service-page/logo-square-lazada.webp" width="192" height="192" alt="" loading="lazy" decoding="async"></span><span>Shopee and Lazada</span>'),
 ('content="รับข้อมูลจาก Excel, Web Portal, Open API, SFTP, Shopee, Lazada และ LINE OA ตรวจสอบ ลงลายมือชื่อดิจิทัล ส่งให้ลูกค้า นำส่งกรมสรรพากร และเก็บใน DocOne ไม่จำกัดพื้นที่"',
  'content="Send data from Excel, Web Portal, Open API, SFTP, Shopee, Lazada or LINE OA. eTaxGo checks it, adds a digital signature, sends it to your customer, submits it to the Revenue Department and stores it in DocOne with unlimited space."'),
 ('<span class="ic i-calendar" aria-hidden="true"></span><span><b class="num" data-count data-cc data-pre="" data-suf="+ ปี" style="--to:10">10+ ปี</b>ให้บริการ e-Tax</span>',
  '<span class="ic i-calendar" aria-hidden="true"></span><span><b class="num" data-count data-cc data-pre="" data-suf="+ years" style="--to:10">10+ years</b>providing e-Tax</span>'),
 ('ทดลองใช้ฟรี <span class="nb">หรือคุยกับผู้เชี่ยวชาญ 30 นาที</span><wbr><span class="nb">เพื่อเลือกช่องทางเชื่อมระบบ</span><span class="nb">ที่เหมาะกับธุรกิจคุณ</span>',
  'Start a free trial, or talk to an expert for 30 minutes to choose the right way to connect your&nbsp;business'),
 ('<span class="ic i-receipt" aria-hidden="true"></span><span><span class="nb">ใบเสร็จรับเงิน/</span><wbr><span class="nb">ใบกำกับภาษี</span></span>',
  '<span class="ic i-receipt" aria-hidden="true"></span><span>Receipt/tax invoice</span>'),
 ('<span class="nb">เก็บ PDF และ XML ได้ไม่จำกัด</span><wbr><span class="nb">ในทุกแพ็กเกจ</span> <span class="nb">ไม่มีค่าเก็บรายเดือนเพิ่ม</span>',
  'Store unlimited PDF and XML files on every package, with no extra monthly storage&nbsp;fee'),
 ('<span class="ic i-file-text" aria-hidden="true"></span><span><span class="nb">ใบแจ้งหนี้/</span><wbr><span class="nb">ใบกำกับภาษี</span></span>',
  '<span class="ic i-file-text" aria-hidden="true"></span><span>Invoice/tax invoice</span>'),
 ('<span class="nb">ส่งข้อมูลมาครั้งเดียว</span> <em><span class="nb">ที่เหลือ eTaxGo</span> <span class="nb">ทำให้อัตโนมัติ</span></em>',
  '<span class="nb">Send your data once.</span> <em>eTaxGo automates <span class="nb">the&nbsp;rest</span></em>'),
 ('<span class="nb">ส่งถึงลูกค้าทันที</span> <em><span class="nb">นำส่งสรรพากร</span> <span class="nb">ตามรอบที่คุณเลือก</span></em>',
  'Delivered to customers instantly. <em>Submitted to the Revenue Department on your&nbsp;schedule</em>'),
 ('<span class="nb">เชื่อมกับระบบ</span> <span class="nb">ที่คุณใช้อยู่ได้ทันที</span> <em class="nb">ไม่ต้องเปลี่ยนวิธีทำงาน</em>',
  'Connect the systems you already use. <em>No&nbsp;change to how you&nbsp;work</em>'),
 ('<span class="tx-badge"><span class="ic i-badge-check" aria-hidden="true"></span>บริการ e-Tax Invoice &amp; e-Receipt</span>',
  '<span class="tx-badge"><span class="ic i-badge-check" aria-hidden="true"></span>e-Tax Invoice &amp; e-Receipt service</span>'),
 ('<span class="nb">ขายให้องค์กร</span> <span class="nb">หรือขายหน้าร้านและออนไลน์</span> <em class="nb">ก็ใช้ eTaxGo ได้</em>',
  'Selling to businesses, in store or online? <em><span class="nb">eTaxGo works</span> <span class="nb">for you</span></em>'),
 ('<span class="nb">ให้ eTaxGo ดูแล</span><wbr><span class="nb">เอกสารภาษีของคุณ</span> <em class="nb">ตั้งแต่วันนี้</em>',
  'Let eTaxGo handle your tax documents, <em class="nb">starting&nbsp;today</em>'),
 ('ตั้งเลขที่เอกสาร โลโก้ การส่งอีเมล <span class="nb">และรอบนำส่งสรรพากร</span><span class="nb">แยกตามสาขาได้</span>',
  'Set document numbers, logos, emails and Revenue Department submission schedules&nbsp;per&nbsp;branch'),
 ('<span class="ic i-badge-check" aria-hidden="true"></span><span><b>ETDA Service Provider</b>ระดับ Advanced</span>',
  '<span class="ic i-badge-check" aria-hidden="true"></span><span><b>ETDA Service Provider</b>Advanced level</span>'),
 ('<span class="ic i-shield" aria-hidden="true"></span><span><b>ISO/IEC 27001</b>มาตรฐานความปลอดภัยข้อมูล</span>',
  '<span class="ic i-shield" aria-hidden="true"></span><span><b>ISO/IEC 27001</b>Information security&nbsp;standard</span>'),
 ('เชิญพนักงานเข้าใช้งาน <span class="nb">และจำกัดให้เห็นเฉพาะบริษัท</span><span class="nb">ที่รับผิดชอบ</span>',
  'Invite staff and limit each person to the companies they&nbsp;look&nbsp;after'),
 ('<b>วันถัดไป</b> นำส่งให้อัตโนมัติเวลา <span class="nb"><span class="num">03:00</span> น. ของวันถัดไป</span>',
  '<b>Next day</b> Submitted automatically at <span class="nb"><span class="num">03:00</span> the next&nbsp;day</span>'),
 ('<span class="nb">ยอดขายและภาษีขายสรุปให้อัตโนมัติ</span> <span class="nb">ไม่ต้องรวบรวมจากหลายแหล่ง</span>',
  'Sales and output tax are summarized automatically, with nothing to gather from different&nbsp;places'),
 ('นำเข้าได้ครั้งละสูงสุด <span class="nb"><span class="num">200</span> เอกสาร (ไฟล์ไม่เกิน 10MB)</span>',
  'Import up to <span class="num">200</span> documents at a time <span class="nb">(files up to&nbsp;10MB)</span>'),
 ('Lazada <span class="keep">ออกเอกสารให้ทันที</span><span class="nb">ที่ผู้ซื้อยืนยันรับสินค้า</span>',
  'Lazada documents are issued as soon as the buyer confirms&nbsp;delivery'),
 ('สร้างไฟล์ XML และ <span class="keep">PDF/A-3</span> <span class="nb">ตามข้อกำหนดกรมสรรพากร</span>',
  'XML and PDF/A-3 files built to Revenue Department&nbsp;requirements'),
 ('<span class="nb">เอกสารภาษีทุกใบ</span> <span class="nb">เก็บ ค้นหา และสรุปได้ในที่เดียว</span>',
  'Store, search and summarize every tax document in one&nbsp;place'),
 ('<span class="ic i-file-spreadsheet" aria-hidden="true"></span><span>ใบแจ้งหนี้ (Invoice)</span>',
  '<span class="ic i-file-spreadsheet" aria-hidden="true"></span><span>Invoice</span>'),
 ('ส่งซ้ำได้ครั้งละสูงสุด <span class="nb"><span class="num">50</span> ฉบับจากหน้าเดียว</span>',
  'Resend up to <span class="num">50</span> documents at once from one&nbsp;page'),
 ('<b>ไม่มีเอกสารตกหล่น</b> ติดตามสถานะการส่งลูกค้า<span class="nb">และการนำส่งสรรพากร</span>',
  '<b>No missing documents</b> Track delivery to customers and Revenue Department&nbsp;submission'),
 ('<span class="nb">บริหารทุกบริษัทและทุกสาขา</span><wbr><span class="nb">ในบัญชีเดียว</span>',
  'Every company and branch in one&nbsp;account'),
 ('</span><span><span class="nb">LINE OA</span> และ <span class="nb">QR Code</span></span>',
  '</span><span><span class="nb">LINE OA</span> and <span class="nb">QR Code</span></span>'),
 ('<span class="nb">เลือกรอบนำส่งกรมสรรพากร</span><wbr><span class="nb">ได้ตามสาขา</span>',
  'Choose a Revenue Department submission schedule for each&nbsp;branch'),
 ('<span class="pipe__ic"><span class="ic i-landmark"></span></span><span>สรรพากร</span>',
  '<span class="pipe__ic"><span class="ic i-landmark"></span></span><span>Revenue Department</span>'),
 ('ออกใบกำกับภาษีให้ออเดอร์ที่ผู้ซื้อขอ <span class="nb">พร้อมหักส่วนลดให้ถูกต้อง</span>',
  'Issue tax invoices for orders where the buyer asks for one, with discounts applied&nbsp;correctly'),
 ('<b>สิ้นเดือน</b> นำส่งรวมครั้งเดียว <span class="nb">ในวันที่ 10 ของเดือนถัดไป</span>',
  '<b>Month end</b> Submitted together once, <span class="nb">on the 10th</span> of the next&nbsp;month'),
 ('ทีมเราจัดทำฟอร์ม PDF ให้เหมือนแบบเดิม <span class="nb">ที่คู่ค้าของคุณคุ้นเคย</span>',
  'Our team builds your PDF form to match the layout your partners already&nbsp;know'),
 ('<span class="nb">ออกเอกสารภาษีได้</span> <em class="nb">ทุกประเภทที่ธุรกิจใช้</em>',
  'Issue every tax document <em>your business&nbsp;uses</em>'),
 ('<span class="ic i-receipt-text" aria-hidden="true"></span><span>ใบกำกับภาษี</span>',
  '<span class="ic i-receipt-text" aria-hidden="true"></span><span>Tax invoice</span>'),
 ('<span class="nb">ฟอร์มเอกสาร</span><wbr><span class="nb">ตามแบบของบริษัทคุณ</span>',
  "Document forms in your company's&nbsp;design"),
 ('<span class="pipe__ic"><span class="ic i-send"></span></span><span>ผู้ซื้อ</span>',
  '<span class="pipe__ic"><span class="ic i-send"></span></span><span>Buyer</span>'),
 ('<b>กำหนดเอง</b> นำส่งภายใน 3, 5 หรือ 7 วัน <span class="nb">หลังออกเอกสาร</span>',
  '<b>Custom</b> Submitted within 3, 5 or 7 days after&nbsp;issue'),
 ('<span class="ic i-file-plus" aria-hidden="true"></span><span>ใบเพิ่มหนี้</span>',
  '<span class="ic i-file-plus" aria-hidden="true"></span><span>Debit note</span>'),
 ('จาก Excel, หน้าเว็บ, Open API, SFTP <span class="nb">หรือร้านค้าออนไลน์</span>',
  'From Excel, the web portal, Open API, SFTP or your online&nbsp;store'),
 ('รองรับทั้งธุรกิจ B2B และ B2C <span class="nb">ด้วย 2 รูปแบบการออกเอกสาร</span>',
  'Two ways to issue documents, for both B2B and B2C&nbsp;businesses'),
 ('ส่งได้สูงสุด <span class="nb"><span class="num">10,000</span> ใบต่อไฟล์</span>',
  'Up to <span class="num">10,000</span> documents per&nbsp;file'),
 ('ส่งข้อมูลแล้วระบบออกเอกสารให้อัตโนมัติ <span class="nb">ไม่ต้องคีย์ซ้ำ</span>',
  'Send the data and documents are issued automatically, with no&nbsp;re-keying'),
 ('<span class="ic i-file-minus" aria-hidden="true"></span><span>ใบลดหนี้</span>',
  '<span class="ic i-file-minus" aria-hidden="true"></span><span>Credit note</span>'),
 ('<span class="ic i-file-x" aria-hidden="true"></span><span>ใบแจ้งยกเลิก</span>',
  '<span class="ic i-file-x" aria-hidden="true"></span><span>Cancellation notice</span>'),
 ('<b>ค้นเจอในไม่กี่คลิก</b> จัดเก็บให้<span class="nb">ตามปี เดือน วัน</span>',
  '<b>Found in a few clicks</b> Filed by year, month and&nbsp;day'),
 ('<b>ตรวจย้อนหลังได้ครบ</b> ดูว่าส่งเมื่อไร <span class="nb">ส่งถึงใคร</span>',
  '<b>A full audit trail</b> See when each document was sent and to&nbsp;whom'),
 ('ออกใบกำกับภาษี ใบเสร็จรับเงิน <span class="nb">ใบเพิ่มหนี้ ใบลดหนี้</span>',
  'Issue tax invoices, receipts, debit notes and credit&nbsp;notes'),
 ('<span class="ic i-file-check" aria-hidden="true"></span><span>ใบแทน</span>',
  '<span class="ic i-file-check" aria-hidden="true"></span><span>Replacement document</span>'),
 ('รับผลกลับพร้อม PDF, XML <span class="nb">และทะเบียนรายวัน/รายเดือน</span>',
  'Results come back with PDF, XML and daily or monthly&nbsp;registers'),
 ('alt="หน้าจอสรุปรายเดือนของ eTaxGo: ยอดขายและภาษีมูลค่าเพิ่มของแต่ละเดือน"',
  'alt="eTaxGo monthly summary screen: sales and VAT for each month"'),
 ('ยืนยันตัวตนด้วย OAuth2 <span class="nb">และป้องกันการออกเอกสารซ้ำ</span>',
  'OAuth2 authentication and protection against duplicate&nbsp;documents'),
 ('QR Code แยกตามสาขา <span class="nb">ลูกค้าสแกนที่หน้าร้านได้เลย</span>',
  'A QR code for each branch that <span class="nb">customers scan in&nbsp;store</span>'),
 ('<span class="ic i-calendar" aria-hidden="true"></span>ขอ Demo 30 นาที',
  '<span class="ic i-calendar" aria-hidden="true"></span>Book a 30-min demo'),
 ('ทดลองใช้ฟรี<span class="ic i-arrow-right" aria-hidden="true"></span>',
  'Start free trial<span class="ic i-arrow-right" aria-hidden="true"></span>'),
 ('เชื่อม ERP หรือโปรแกรมบัญชี<span class="nb">กับ eTaxGo โดยตรง</span>',
  'Connect your ERP or accounting software directly to&nbsp;eTaxGo'),
 ('ส่งให้ผู้ซื้อ นำส่งสรรพากร <span class="nb">และเก็บใน DocOne</span>',
  'Sent to the buyer, submitted to the Revenue Department and stored in&nbsp;DocOne'),
 ('กรอกเลขผู้เสียภาษี <span class="nb">ระบบดึงชื่อและที่อยู่ให้</span>',
  'Enter a tax ID and the name and address fill&nbsp;in&nbsp;for&nbsp;you'),
 ('ลงลายมือชื่อดิจิทัล <span class="nb">ด้วยใบรับรองของ eTaxGo</span>',
  'Digital signature with eTaxGo&rsquo;s own&nbsp;certificate'),
 ('ส่ง PDF ให้ลูกค้าทางอีเมล <span class="nb">ทันทีที่ออกเสร็จ</span>',
  "Email the PDF to your customer as soon as it's&nbsp;issued"),
 ('<b>ระบบแจ้งผลการตรวจรับจากกรมสรรพากรทุกฉบับ</b> ไม่ต้องติดตามเอง',
  "<b>You see the Revenue Department's acceptance result for every document.</b> Nothing to chase&nbsp;yourself"),
 ('Preview และตรวจข้อมูล<span class="nb">ก่อนยืนยันทุกครั้ง</span>',
  'Preview and check the data before every&nbsp;confirm'),
 ('ตรวจข้อมูลภาษีทุกรายการ <span class="nb">ก่อนออกเอกสาร</span>',
  'Every tax detail is checked before a document is&nbsp;issued'),
 ('<b>ส่งต่อให้ทีมบัญชีง่าย</b> Export รายงานเป็น Excel หรือ CSV',
  '<b>Easy hand-off to accounting</b> Export reports to Excel or&nbsp;CSV'),
 ('<b>เหมาะกับ</b> ธุรกิจที่อยากเริ่มใช้ทันที ไม่ต้องเชื่อมระบบ',
  '<b>Best for</b> businesses that want to start now, with no&nbsp;integration'),
 ('ทำงานอัตโนมัติ <span class="nb">ไม่ต้องมีคนคอยอัปโหลด</span>',
  'Runs automatically, with no one needed to&nbsp;upload'),
 ('<b>ส่งผู้สอบบัญชีได้ทันที</b> ดาวน์โหลดหลายไฟล์รวมเป็น ZIP',
  '<b>Ready for your auditor</b> Download many files as one&nbsp;ZIP'),
 ('<b>เห็นภาพรวมทันที</b> สรุปยอดขายรายวัน รายเดือน และรายปี',
  '<b>The big picture at a glance</b> Daily, monthly and yearly sales&nbsp;summaries'),
 ('<b>เหมาะกับ</b> องค์กรที่มี ERP หรือระบบบัญชีของตัวเอง',
  '<b>Best for</b> companies with an ERP or their own accounting&nbsp;system'),
 ('<b>เหมาะกับ</b> องค์กรที่ออกเอกสารหลักหมื่นใบต่อเดือน',
  '<b>Best for</b> companies issuing tens of thousands of documents a&nbsp;month'),
 ('<b>เหมาะกับ</b> ร้านค้าปลีกและร้านอาหารที่มีหลายสาขา',
  '<b>Best for</b> retailers and restaurants with several&nbsp;branches'),
 ('DocOne <em class="nb">คลังเอกสารอิเล็กทรอนิกส์</em>',
  'DocOne <em class="nb">document vault</em>'),
 ('<b>เหมาะกับ</b> ทีมบัญชีที่ทำงานกับ Excel เป็นหลัก',
  '<b>Best for</b> accounting teams that work mainly in&nbsp;Excel'),
 ('alt="หน้าจอติดตามการนำส่งกรมสรรพากรในระบบ eTaxGo"',
  'alt="Revenue Department submission tracking screen in eTaxGo"'),
 ('<b>เหมาะกับ</b> ร้านค้าออนไลน์บน Marketplace',
  '<b>Best for</b> online stores on&nbsp;marketplaces'),
 ('alt="หน้าจอคลังเอกสาร DocOne ในระบบ eTaxGo"',
  'alt="DocOne document vault screen in eTaxGo"'),
 ('ส่ง PDF กลับให้ลูกค้าทาง LINE อัตโนมัติ',
  'The PDF goes back to the customer on LINE&nbsp;automatically'),
 ('ใช้หลายช่องทางพร้อมกันได้ในบัญชีเดียว',
  'Use several channels at once in one&nbsp;account'),
 ('alt="หน้าจอภาพรวมเอกสารในระบบ eTaxGo"',
  'alt="Document overview screen in eTaxGo"'),
 ('ส่ง PDF กลับให้ผู้ซื้อที่ขอผ่าน LINE',
  'Send the PDF back to buyers who asked through&nbsp;LINE'),
 ('ดาวน์โหลด Template มาตรฐานได้ทันที',
  'Download the standard template right&nbsp;away'),
 ('รองรับการขอใบกำกับภาษีผ่าน LINE',
  'Let buyers request tax invoices through&nbsp;LINE'),
 ('ตั้งรหัสผ่าน PDF รายเอกสารได้',
  'Set a PDF password per&nbsp;document'),
 ('เชื่อมร้านได้จากหน้าตั้งค่า',
  'Connect your store from the settings&nbsp;page'),
 ('ออกเอกสารเป็นภาษาอังกฤษได้',
  'Issue documents in&nbsp;English'),
 ('data-label="ส่งกรมสรรพากร"',
  'data-label="Revenue Department submissions"'),
 ('Preview ก่อนออกเอกสารจริง',
  'Preview before you issue the real&nbsp;document'),
 ('data-label="ภาพรวมเอกสาร"',
  'data-label="Document overview"'),
 ('data-label="สรุปรายเดือน"',
  'data-label="Monthly summary"'),
 ('ส่งเอกสารถึงลูกค้าทันที',
  'Documents reach customers instantly'),
 ('ลูกค้าขอใบกำกับภาษีเอง',
  'Customers request their own tax invoices'),
 ('กำหนดสิทธิ์ผู้ใช้งาน',
  'User permissions'),
 ('data-nav="เลือกหน้าจอที่จะดู"',
  'data-nav="Choose a screen"'),
 ('LINE OA และ QR Code',
  'LINE OA and QR Code'),
 ('ตรวจสอบความถูกต้อง',
  'Check accuracy'),
 ('ส่งมอบและเก็บรักษา',
  'Deliver and store'),
 ('ธุรกิจออกเอกสารเอง',
  'You issue the documents'),
 ('สร้างบน Web Portal',
  'Create on the Web Portal'),
 ('Shopee และ Lazada',
  'Shopee and Lazada'),
 ('แปลงเป็นมาตรฐาน',
  'Convert to&nbsp;standard'),
 ('ไม่จำกัดพื้นที่',
  'Unlimited storage'),
 ('รายงานพร้อมใช้',
  'Ready-made reports'),
 ('นำเข้าข้อมูล',
  'Import data'),
 ('รับรองเอกสาร',
  'Certify'),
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
