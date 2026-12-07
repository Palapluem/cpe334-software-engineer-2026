# PocketLedger — CPE334 Group Project

จุดเริ่มต้นของ PocketLedger ตั้งแต่ Deliverable 1 ผ่าน Labs 5–7, Deliverable 2 และ Final ใช้ทีม แอป และ product repository เดียวกันตลอดโครงการ เอกสารในโฟลเดอร์นี้เป็นใบงาน/ไฟล์เตรียมงานใน **course repository** ส่วนโค้ดอยู่ใน independent checkout `project/pocket-ledger/` ซึ่ง course Git ignore ทั้งโฟลเดอร์

## ทีมและหัวข้อที่ยืนยันแล้ว

| สมาชิก | Student ID | GitHub |
| --- | --- | --- |
| Wisit Suwannao | 67070501042 | Palapluem |
| Natthawat Primsirikunawut | 67070501027 | N0TAW00D |

หัวข้อที่เลือกตามคำยืนยันของทีมเมื่อ 3 พฤศจิกายน 2026 คือ **Theme 7: Personal Money and Expense Logging System** เลือกได้จากรหัสนักศึกษาของ Natthawat ที่ลงท้ายด้วย 7 ตาม master specification §6

ทีมยืนยันชื่อผลิตภัณฑ์ **PocketLedger**, repo **[Palapluem/pocket-ledger](https://github.com/Palapluem/pocket-ledger)** และกลุ่ม LEB2 **2-Nor** แล้ว ส่วน baseline ที่ยอมรับสำหรับ Sprint 1 อยู่ใน release `265c995`; ปัจจุบัน product `main` อยู่ที่ `48ff93b` หลัง PR #73 ซึ่งรวม Sprint 2 และ F-08. รายงาน PDF ของ PD1, Lab 5, Lab 7 และ PD2 อยู่ในโฟลเดอร์รายงานของงานแต่ละชิ้น; สถานะการอัปโหลด LEB2 ต้องตรวจจากใบรับส่งนอก Git

สำหรับแผนทำงาน ลำดับ dependency และสถานะของ **PD1, Lab 5, Lab 6, Lab 7, PD2 และ Final Delivery** ให้ใช้ [PocketLedger Team Work Plan](pocketledger-team-work-plan.md) ส่วน rubric และเงื่อนไขส่งให้ยึด handout ของแต่ละงาน

## แยกสอง repo อย่างไร

| ที่เก็บ | เก็บอะไร | อัปเดตอย่างไร |
| --- | --- | --- |
| CPE334 course repo (โฟลเดอร์นี้) | ใบงาน/lecture, preparation, report templates และ PDF ฉบับส่ง | commit/push material/report change ที่ตรวจแล้วใน course Git |
| `project/pocket-ledger/` → `Palapluem/pocket-ledger` | canonical product specs/contracts, code, tests, migrations, config/workflows และ release records | Issue → feature/fix/docs branch → teammate-reviewed staging PR → integration → reviewed main release |
| `_private/pocket-ledger/` | raw logs/evidence/temporary work ที่ต้องเก็บเฉพาะเครื่อง | course ignore; สร้างเฉพาะเมื่อมีงานจริงและลบ temp เมื่อจบ |

Nested checkout ไม่ใช่ submodule ห้าม force-add หรือ push source จาก PocketLedger เข้า CPE334 ก่อนทุก Git write ให้ตรวจ root/remote/status ของ repo ที่ตั้งใจ ดู [workspace rules](../AGENTS.md) และ [product contribution rules](https://github.com/Palapluem/pocket-ledger/blob/main/CONTRIBUTING.md)

เอกสารวิศวกรรมฉบับหลักอยู่ใน product repo: `docs/decisions.md`, `srs.md`, `features.md`, `traceability.md`, `system-sds.md` และ `docs/sprints/`. ตรวจเมื่อ 7 ธ.ค. แล้ว product `main` ยังอยู่ที่ `48ff93b` (PR #73); `sprint-2-staging` อยู่ที่ `fc67461` หลัง PR #77 เพิ่มชุดเตรียม independent UAT สำหรับ Final Delivery เมื่อ 3 ธ.ค. PR #77 ระบุว่าไม่มี UAT case ใดบันทึกเป็น PASS. Issue #76 ยังเปิดเพื่อบันทึกข้อตกลงเรื่อง F-06 monthly report, F-02 scope และ D1; D-05 Origin/CSRF ตัดสินให้ defer แล้ว. Health check ล่าสุดที่อ้างใน PR #77 วันที่ 3 ธ.ค. ตรงกับ `48ff93b` และฐานข้อมูลปกติ; ควรตรวจ release จริงอีกครั้งก่อนส่ง Final Delivery

แหล่งทำรายงานที่ผู้เรียนกำหนดปัจจุบันแยกตามนี้: [Project Deliverable 1](https://docs.google.com/document/d/1LvDrVanne23Pgj6LH7AoiacwpgOu-sGl7Hyr6pycZCo/edit?tab=t.241qhfcdhce3), [Lab 5](https://docs.google.com/document/d/1LvDrVanne23Pgj6LH7AoiacwpgOu-sGl7Hyr6pycZCo/edit?tab=t.s9umabyrevqi), [Lab 6](https://docs.google.com/document/d/14TrMKq9JJyxGIvxZAyTehJEF9BwBkF4oGrN9Y05kXA0/edit?tab=t.uhs47dish96h), [Lab 7](https://docs.google.com/document/d/1uCim_YKnvSYcuHqFucfsFPI5ZRQQ-nURf_jKsS9OpEk/edit?tab=t.bkrijj5hg344), [Project Deliverable 2](https://docs.google.com/document/d/1uCim_YKnvSYcuHqFucfsFPI5ZRQQ-nURf_jKsS9OpEk/edit?tab=t.amnwb9uwd0u0). จัดทำ PDF ผ่าน Print หลังเนื้อหาและหลักฐานพร้อม และอย่าใช้ผลหรือภาพ TokTickIT เป็นหลักฐาน PocketLedger; ตรวจว่าแต่ละแท็บมีเนื้อหาของงานนั้นจริงก่อนใช้

## อ่านและทำตามลำดับนี้

1. ใช้ [decision register](https://github.com/Palapluem/pocket-ledger/blob/main/docs/decisions.md), SRS, feature inventory and Sprint 1 contracts เป็น baseline ที่ยอมรับแล้ว; ทำ change control หากทีมต้องการเปลี่ยนกติกา
2. ตรวจ [บันทึกรายงาน PD1](Project%20Deliverable%201/README.md) และยืนยันการอัปโหลดไฟล์ PDF ใน LEB2; ห้ามสับสนรายงานฉบับพิมพ์กับ product source
3. ใช้ [แม่แบบ feature contract](Project%20Deliverable%201/feature-contract-template.md) กับฟีเจอร์ใหม่ และใช้ [แผนที่รายงาน PD1](Project%20Deliverable%201/report-outline.md) ตรวจเนื้อหา/ตำแหน่งหลักฐานของ PDF ฉบับสุดท้าย
4. ใช้รายงานและหลักฐาน Lab 5 ใน [คู่มือ Lab 5](../labs/Lab05/README.md) เป็นบันทึกผลจริง; อย่าใช้ workflow สถานะรออนุมัติจากบันทึกเก่าแทนผล deployment ที่เกิดภายหลัง
5. Lab 6, Lab 7 และ PD2 ผ่านกำหนดส่งแล้ว; ตรวจผลและหลักฐานจากรายงานแต่ละงานก่อนแก้. สำหรับ [Final Delivery](Final%20Delivery/README.md), ปิดข้อตกลง Issue #76, จัด independent UAT จากชุด PR #77 และยืนยันผลบน release/version จริงก่อนสรุป readiness

```mermaid
flowchart TD
  A["Whole-product baseline: SRS, features, system SDS, sprint plan"] --> B["Sprint 1 feature contracts: SDS, AC, STS, DoD"]
  B --> C["Meaningful tests, implementation and teammate review"]
  C --> D["Sprint integration and reviewed release to main"]
  D --> E["PD1: locally tested Sprint 1 release"]
  D --> F["Lab 5: Docker + PR CI + GCP deployment"]
  D --> S["Sprint 2 implementation + Sprint 3 progress"]
  F --> G["Lab 6: partner UAT on deployed Sprint 1"]
  S --> P["PD2: integrated deployed candidate (29 Nov)"]
  F --> P
  G --> P
  F --> H["Lab 7: D-08 maintenance released (28 Nov)"]
  H -. "include Lab 7 evidence through the PD2 cutoff" .-> P
  P --> K["Final Delivery: complete Sprint 3 + final release (13 Dec)"]
```

แผนภาพแสดง dependency ในช่วงทำงาน ไม่ได้หมายความว่าต้องรอให้งานหนึ่งเสร็จทั้งหมดก่อนเริ่มอีกงาน: Lab 6 ทดสอบ deployed Sprint 1, PD2 รวม Sprint 2 กับความคืบหน้า Sprint 3, และ Lab 7 เปลี่ยนพฤติกรรม Sprint 1 ที่มีอยู่ ทั้งสามงานส่งวันที่ 29 พ.ย. ตามข้อมูลที่มี; ขณะนี้งานต่อคือ Final Delivery. ลำดับ CI/CD แยกกัน: PR CI ทำบน GitHub Actions runner (หรือระบบเทียบเท่า); CD ส่ง release ที่ผ่าน review บน `main` ไป GCP. ไม่ได้บังคับให้เขียนโค้ด รันทุก test หรือใช้ Compute Engine VM บน GCP; คู่มือแนะนำ Cloud Run สำหรับแอปและ Cloud SQL สำหรับฐานข้อมูล. Lab 7 มี handout ฉบับละเอียดแล้วใน `labs/Lab07/`.

## เอกสารต้นทาง

| เอกสาร | ใช้ตัดสินเรื่องใด |
| --- | --- |
| [Group Work Specification](group_work_specs_v1.pdf) | ทีม 2 คน, Theme 7 (PDF หน้า 7–8), baseline ทั้งผลิตภัณฑ์, SDD/TDD/Git และความต่อเนื่องของโครงการ |
| [Project Deliverable 1](Project%20Deliverable%201/project_deliverable_1_v1.pdf) | ข้อกำหนด Sprint 1 และการส่ง PDF Parts A–F แบบ self-contained |
| [Project Deliverable 2](Project%20Deliverable%202/project_deliverable_2_v1.pdf) | งานส่งรอบ Sprint 2 และความคืบหน้า Sprint 3 |
| [Final Delivery](Final%20Delivery/project_final_delivery_v1.pdf) | งานส่งและการตรวจผลิตภัณฑ์ฉบับสุดท้าย |
| [Lab 5 handout](../labs/Lab05/01_SE_Lab_5_updated.pdf) | R-01–R-12, C-01–C-06, rubric และข้อกำหนด GCP ของ Lab 5 |
| [Student Guide V1.1](../labs/Lab05/03_Student-Guide-GCP-Deployment-and%20CI%20CD-V1_1.pdf) | ขั้นตอน Episodes 0–10; ปรับคำสั่งและชื่อ resource ให้ตรงกับแอปจริง |
| [Lecture 11](../lectures/Week%2011/CPE334_Lecture11%20-%20Cloud%20Deployment%20and%20Delivery%20to%20Users.pdf) | SDD หน้า 8; commit → image → revision หน้า 36; workflow นักศึกษา หน้า 37; deployment/smoke หน้า 40–41 |

PDF ทั้งสี่ไฟล์ใน `project/` ตรงกับสำเนาที่มากับ Week 10 ทุกไบต์ จึงเป็นการจัดหมวดใหม่ของเอกสารเดิม ไม่ใช่ handout ฉบับปรับปรุงใหม่ เก็บสำเนา Week 10 ไว้เพื่อรักษาชุดเอกสารการเรียนและลิงก์เดิม

**จุดต่างของแหล่งข้อมูลที่ต้องระวัง:** master PDF ระบุ “Draft for instructor review” และ Deliverable 1 อ้าง `group_work_specs.docx` ซึ่งยังไม่มีในชุดไฟล์นี้ ใช้ handout ราย assessment สำหรับรายละเอียดการส่งของงานนั้น โดย Deliverable 1 §4 ให้ใส่เอกสารวิศวกรรมครบใน PDF แม้ master §9 จะกล่าวถึง evidence index แบบกระชับ หากมีประกาศหรือ master ฉบับอนุมัติใหม่ ให้เทียบความต่างก่อนปรับ baseline

Lab 5 §6 ให้ยึด handout เมื่อขัดกับคู่มือหรือ starter kit และ Lecture 11 หน้า 37 กำหนด workflow นักศึกษาแบบ feature → reviewed staging PR → integration → reviewed release PR → main การสาธิตของ TA ที่เข้า `main` โดยตรงใช้แทนข้อกำหนดนี้ไม่ได้

## กำหนดส่งจากเอกสารที่มีอยู่

| งาน | กำหนดส่ง | คะแนน / น้ำหนักรายวิชา |
| --- | --- | --- |
| Deliverable 1 | 8 พ.ย. 2026 เวลา 23:59 ตาม handout; นักศึกษาเคยแจ้ง cutoff ที่เลื่อนเป็น 15 พ.ย. | 80 / 8%; PDF อยู่ใน repo แต่ไม่มีหลักฐานยืนยัน LEB2 receipt |
| Lab 5 | 15 พ.ย. 2026 เวลา 23:59 ตาม handout; เลื่อนเป็น 22 พ.ย. ตามที่นักศึกษาแจ้ง | 100 / 5%; PDF อยู่ใน repo, ผล C-01–C-06 บันทึกในคู่มือ; ไม่มี LEB2 receipt ใน Git |
| Lab 6 | 22 พ.ย. 2026 เวลา 23:59 ตาม handout; เลื่อนเป็น 29 พ.ย. ตามที่นักศึกษาแจ้ง | 100 / 5%; PR #51 บันทึก acceptance ของคู่ทดสอบต่อ release `37593da`; ไม่พบ PDF/receipt ใน course repo |
| Deliverable 2 | 29 พ.ย. 2026 เวลา 23:59 ตาม handout §4 | 70 / 7%; PDF 81 หน้าอยู่ใน repoและบันทึก candidate `48ff93b`; ไม่มี LEB2 receipt ใน Git |
| Lab 7 | 29 พ.ย. 2026 เวลา 23:59 ตาม handout ฉบับละเอียด | 100 / 5%; PDF 13 หน้าอยู่ใน repoและบันทึก D-08 release/checks ตามเวอร์ชันในรายงาน; ไม่มี LEB2 receipt ใน Git |
| Final Delivery | 13 ธ.ค. 2026 เวลา 23:59 ตาม handout §4 | 100 / 10%; กำลังดำเนินการ; ยังไม่มี final release, final independent UAT result หรือ video ที่ยืนยันใน repo |

วันของ Lab 5 และ Lab 6 ที่เลื่อนมาจาก handout เป็นข้อมูลที่นักศึกษาแจ้ง; เก็บประกาศ LEB2 ไว้ยืนยันหากต้องตรวจวันส่งย้อนหลัง. Lab 7 ใช้วันและคะแนนจาก handout ฉบับละเอียดในโฟลเดอร์. PDF ใน Git แสดงว่าไฟล์ถูกเก็บใน repo เท่านั้น ไม่ยืนยันว่าอัปโหลด LEB2 แล้ว; ตรวจ receipt จากระบบส่งงานแยกต่างหาก. Final Delivery เป็นงานเดียวที่ยังมีกำหนดส่งถัดไป

อ่าน handout Deliverable 2 และ Final ครบแล้ว Final §2 กับ §3.5 ขัดกันเรื่องวิดีโอไม่เกิน 10/4 นาที อีกทั้ง master แบ่งคะแนน video/release-summary ต่างจาก Final handout ให้เก็บ instructor clarification ก่อนบันทึกวิดีโอ โดยใช้ [Final preparation](Final%20Delivery/README.md) ติดตามประเด็นนี้

## สกิลที่ใช้และจังหวะใช้งาน

สกิลเป็นเครื่องมือช่วยทำงาน ไม่ใช่ requirement เพิ่มของรายวิชา และไม่มีผลแทนหลักฐานจากแอปจริง

| สกิล | ใช้ทำอะไร | รอบนี้ |
| --- | --- | --- |
| `pdf` | อ่าน rubric, ตาราง, ข้อยกเว้น และตรวจ PDF เมื่อเริ่มทำรายงาน | อ่านเอกสารต้นทาง |
| `thai-study-assistant` | อธิบายข้อกำหนดเป็นไทยโดยรักษา required/recommended และเงื่อนไข | ใช้เขียนคู่มือเตรียมงาน |
| `wayfinder` | ใช้เฉพาะเมื่อผู้เรียนพิมพ์ /wayfinder โดยตรง | ไม่เรียกอัตโนมัติ; งานปัจจุบันใช้ decision register เดียวและ sprint plan |
| `domain-modeling` | แยกศัพท์การเงินที่สับสนและบันทึกความหมายให้ตรงกัน | ใช้ [product GLOSSARY](https://github.com/Palapluem/pocket-ledger/blob/main/GLOSSARY.md) |
| `tdd` | วาง expected results และจุดทดสอบ behavior ก่อนทำทีละ slice | เตรียมแนวทดสอบ; ยังไม่เขียนหรือรันทดสอบแอป |
| `code-review` | ตรวจ diff เทียบมาตรฐานและ contract เมื่อมี implementation/PR จริง | ใช้เมื่อถึงรอบ review |
| `agent-browser` | ตรวจ UI และ user journey จริง รวมถึง smoke/persistence evidence | ใช้เมื่อมีแอปที่รันได้ |
| `google-drive:google-docs` | อ่านหรือแก้เฉพาะแท็บ assessment ที่ผู้เรียนระบุและอนุญาต | ใช้ rubric ของงานนั้น; เว้นหลักฐานที่ยังไม่เกิดขึ้น และ export ผ่าน Print เมื่อผู้เรียนสั่ง |
| `supabase-postgres-best-practices` | ตรวจ schema/query/transaction เมื่อทีมเลือก PostgreSQL | ใช้เมื่อเริ่มออกแบบหรือแก้ฐานข้อมูล |

ไม่ต้องเรียกสกิลของบริการหรือเทคโนโลยีที่ทีมไม่ได้ใช้ และไม่เพิ่ม Kubernetes, microservices, external bank integration หรือ quota ของ UML/test/commit ที่ใบงานไม่ได้กำหนด

## กติกาทำงานต่อ

- ทั้งสองคนร่วม requirements/design, testing, implementation, supervision, review และ delivery สลับผู้ทำกับผู้รีวิวตามงาน ไม่แบ่งถาวรว่าคนหนึ่งเขียนเอกสาร อีกคนเขียนโค้ด
- ใช้ Issue ที่อ้าง feature/contract, branch จาก sprint staging, review แบบระบุสิ่งที่ตรวจ และ release เมื่อ integration พร้อม ไม่มี self-approval
- เก็บ contract/test-design history และหลักฐาน red → green ที่มีความหมาย ไม่เพิ่ม PR เพียงเพื่อบันทึกว่า PR ก่อนหน้า merge แล้ว ใช้ release SHA/tag ที่คงที่เป็นจุดอ้างอิง
- บันทึก AI-use สั้น ๆ ตามจริงใน assessment; ไม่เพิ่ม AI-credit, `Co-Authored-By` หรือ generated-by line ใน commit/PR/Issue/comment และไม่แก้ pushed history
- รายงานใช้ professional English, Sarabun สำหรับเนื้อความ, Consolas สำหรับโค้ด/คำสั่ง, จัดชิดขอบสำหรับ prose และ caption สีน้ำเงินตัวเอียงตามรูปแบบเดิมของผู้เรียน ตาราง โค้ด และภาพใช้ alignment ที่อ่านง่าย
- เก็บหลักฐานเป็นชุดเดียวต่อเรื่อง ภาพต้องไม่ขาด ID/ข้อความ ไม่มี cursor ของเครื่องมือ และอ่านได้ที่ 100% รายงานแต่ละงานใช้ความครบ/ความกระชับตาม handout ของงานนั้น

**สถานะตรวจ 7 ธันวาคม 2026:** product `main` อยู่ที่ `48ff93b`; PR #73 รวม Sprint 2/F-08 แล้ว และผล health ล่าสุดที่บันทึกใน PR #77 ตรงกับ revision `pocket-ledger-00008-cvx`. Lab 6 partner UAT บันทึก Accepted สำหรับ release `37593da` เมื่อ 27 พ.ย. ใน PR #51. Lab 7 D-08 ถูก release ผ่าน PR #55 และบันทึก deployment ใน PR #56. PR #77 เพิ่มชุด UAT สำหรับ Final Delivery แต่ยังไม่มี independent UAT result ที่เป็น PASS; Issue #76 ยังเปิด. ตรวจ [PocketLedger Team Work Plan](pocketledger-team-work-plan.md), [Lab 6](../labs/Lab06/README.md), [Lab 7](../labs/Lab07/README.md), [PD2](Project%20Deliverable%202/README.md) และ [Final Delivery](Final%20Delivery/README.md) สำหรับรายละเอียดและข้อค้าง. รายงาน PDF ใน Git ไม่ใช่หลักฐานการส่ง LEB2
