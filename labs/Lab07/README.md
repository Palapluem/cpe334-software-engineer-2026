# เตรียม Lab 7: Maintenance, Metrics and Release Readiness

**กำหนดส่ง:** 29 พฤศจิกายน 2026 เวลา 23:59 (เวลาไทย) · **100 คะแนน (5%)**
**ทีม:** 2-Nor · PocketLedger · Wisit Suwannao และ Natthawat Primsirikunawut

คู่มือนี้อิงใบงาน Lab 7 ฉบับละเอียดในโฟลเดอร์นี้และประกาศเปลี่ยนแปลงที่ผู้เรียนส่งมา ประกาศระบุว่าไม่ต้องขอ Instructor/TA approval สำหรับ change request ให้ทั้งสองคนเลือกและตกลง change ที่มีสาระและไม่ trivial ร่วมกัน ข้อความเรื่อง approval ในใบงานจึงถูกยกเว้นเฉพาะจุดนี้; ข้อกำหนดส่วนอื่นของใบงานยังคงใช้ งานนี้ใช้ product repository และกระบวนการ deploy เดียวกับ Lab 5–6 และส่งรายงาน PDF หนึ่งไฟล์ต่อทีมผ่าน LEB2

**สถานะตรวจ 7 ธันวาคม 2026:** กำหนดส่ง Lab 7 ผ่านแล้ว รายงาน export 13 หน้าอยู่ที่ [report_lab07_pocket-ledger.pdf](report_lab07_pocket-ledger.pdf); ไฟล์ใน Git ไม่ยืนยันใบรับส่ง LEB2. รายงานบันทึก D-08 ผ่าน PR #55, deployment/documentation ใน PR #56 และ author-run post-deployment check 12/12; รายงานยังระบุ independent acceptance ว่ารออยู่. Product `main` ล่าสุดคือ `48ff93b` หลัง PR #73; ผล health ล่าสุดที่บันทึกใน PR #77 วันที่ 3 ธ.ค. ตรงกับ revision `pocket-ledger-00008-cvx`.

## กำหนดส่งและสถานะหลัง cutoff

| กำหนดส่ง | งาน | ขอบเขต |
|---|---|---|
| 29 พ.ย. | Lab 6 ตามกำหนดเลื่อนที่ผู้เรียนแจ้ง | ปิด UAT ทั้งสองบทบาทตามเวอร์ชันที่ระบุ บันทึกผลจริงและคำตัดสินจากทีม UAT อิสระ; ใบงาน PDF ยังแสดงวันเดิม 22 พ.ย. |
| 29 พ.ย. 23:59 | PD2 ตามใบงาน | ปิด Sprint 2, แสดงความคืบหน้า Sprint 3 และส่งรายงานตาม candidate จริง |
| 29 พ.ย. 23:59 | Lab 7 | ส่งหลักฐาน maintenance, regression-safe release, metrics และ readiness |
| 13 ธ.ค. 23:59 | Final Delivery | ส่งผลิตภัณฑ์ครบ scope, final release, รายงานและวิดีโอตามข้อกำหนดที่ยืนยันแล้ว |

กำหนดส่ง Lab 5 คือ 22 พ.ย. ตามวันที่ผู้เรียนรายงาน ส่วน Lab 6, PD2 และ Lab 7 ใช้ cutoff 29 พ.ย.; การเตรียม PD2 และ Lab 7 ทำคู่ขนานกันได้. กำหนดส่งเหล่านี้ผ่านแล้ว. สำหรับ Final Delivery ให้ใช้ผลและเวอร์ชันจริงจากรายงานแต่ละงานเป็นประวัติ และรันทดสอบ UAT/regression ซ้ำบน release สุดท้ายแทนการยกผลเก่ามาอ้างเป็นสถานะปัจจุบัน

## Lab 7 ต่างจาก Lab 6 อย่างไร

- **Lab 6 — corrective maintenance:** แก้พฤติกรรมที่ผิดสัญญาหรือไม่ผ่านเกณฑ์เดิม แล้วให้ทีม UAT อิสระ retest เวอร์ชันแก้ไข
- **Lab 7 — requirement change:** เปลี่ยนกติกาหรือพฤติกรรมที่เคยทำถูกต้องตามสัญญา Sprint 1 เพราะ requirement เปลี่ยน ต้องระบุ old rule/new rule และเลือก change ที่มีความซับซ้อนพอ ไม่ใช่การปรับเล็กน้อย ทั้งสองคนตกลงร่วมกันได้โดยไม่ต้องขอ Instructor/TA approval ตามประกาศล่าสุด

การทำ backlog ของ Sprint 2/3 ที่ยังไม่เคย implement ให้เสร็จ **ไม่ใช่** งาน maintenance ของ Lab 7 ห้ามเลือก feature ที่ยังไม่อยู่ใน accepted Sprint 1 behavior มาแทนการเปลี่ยนกติกา

## แผนทำงานทีละช่วง

### ลำดับงานก่อน cutoff 29 พฤศจิกายน (บันทึกย้อนหลัง)

1. **PD2:** ทำ Sprint 2 ต่อทันที; สร้าง contracts ให้ Sprint 3 ครบและทำอย่างน้อยหนึ่ง workflow/rule ให้ implement และ test จริง พร้อม traceability และ candidate ที่ deploy ได้
2. **Lab 6:** ปิด UAT กับทีมภายนอกตาม release/version ที่ระบุ บันทึก expected/actual และ PASS/FAIL/BLOCKED; triage defect จริงและขอ independent retest หลังแก้ ห้ามเขียน acceptance ก่อนคำตัดสินของทีม UAT
3. **Lab 7 โดยยังไม่ลงโค้ด:** ตรวจพฤติกรรม Sprint 1 ที่มีอยู่จริงใน baseline และเวอร์ชันก่อนแก้ แล้วร่าง change request ระบุ old rule, proposed new rule, เหตุผล, ขอบเขต, ผู้ใช้/สิทธิ์ และ acceptance criteria; ทั้งสองคนต้องตกลง change ที่มีสาระและไม่ trivial
4. ระบุ baseline และสถานะ UAT ตามหลักฐานจริงให้ชัด แยกจากการเลือก change; ประกาศล่าสุดยกเว้นเฉพาะ Instructor/TA approval สำหรับ change request ไม่ได้ยกเว้นหลักฐาน baseline, impact analysis หรือข้อกำหนดอื่นของใบงาน

อย่าเลือก change แทนทีมเอง ตัวอย่างในใบงานสำหรับ Personal Finance คือการปรับ payment validation หรือ rounding rule ที่มีอยู่แล้วใน Sprint 1; เลือกเฉพาะกรณีที่พิสูจน์ได้ว่าพฤติกรรมนั้นมีอยู่จริงใน baseline และ change ที่ตกลงกันมีขอบเขต/ความซับซ้อนเพียงพอ

### ก่อน implement: impact analysis และ contract review

1. ระบุ version ที่มีพฤติกรรมเดิมอย่างน้อยสองจุด: accepted Sprint 1 baseline จาก Lab 6 และ **actual pre-change commit/deployed version** ที่จะแก้ พร้อมอธิบายงาน Sprint 2/3 ที่แทรกระหว่างสองเวอร์ชัน
2. ทำตาราง trace จาก requirement → feature → SRS/Feature SDS/System-Level SDS → AC → STS → code/test/data ที่ได้รับผลกระทบ ครอบคลุม callers, UI/API validation, roles/ownership, persistence/history, migration และพฤติกรรมที่ต้องคงเดิม พร้อมเหตุผลสำหรับรายการที่ไม่เกี่ยวข้อง
3. แก้ specification และ STS ก่อนโค้ด เพิ่ม inputs/preconditions, expected result, boundary, invalid case, access expectation และ regression cases พร้อมเลข revision และเหตุผล
4. ให้เพื่อนตรวจ contract ก่อน implement เก็บ comment/approval และ commit/timestamp ที่พิสูจน์ลำดับนี้ไว้

| จุดควบคุม | ต้องตอบให้ชัด |
|---|---|
| Old behavior | ระบบทำอะไรอยู่และผ่าน requirement เดิมข้อใด |
| New behavior | requirement เปลี่ยนเป็นอะไร และมีค่าขอบเขต/ผู้มีสิทธิ์ใดบ้าง |
| Unchanged behavior | อะไรต้องเหมือนเดิม เช่น user isolation, balance consistency และ Administrator ห้ามเห็นข้อมูลการเงิน |
| Impact | requirement, design, API/UI, database/history, callers, migration และ tests ใดได้รับผล |
| Team decision | ทั้งสองคนตกลง change และ criteria revision ใด เมื่อใด |

### หลังทีมตกลง change และ review contract: test-first, implementation, release

1. เพิ่ม automated test สำหรับ behavior ใหม่และ boundary ที่สำคัญ โดย contract/test ต้องอยู่ก่อน implementation ในประวัติ
2. รัน test กับ **implementation เดิมจริง** และเก็บ RED output/version ความล้มเหลวต้องเกิดเพราะกติกาใหม่ยังไม่มี ไม่ใช่ compile/setup/fixture พัง
3. implement change แบบจำกัดขอบเขต แล้วรัน test เดิมให้ GREEN พร้อมแสดง assertion และ diff ที่เกี่ยวข้อง
4. รัน regression ที่ครอบคลุม dependent behavior, financial rules, persistence และ authorization ตาม impact analysis ระบุ command, version และ pass/fail/skip; ห้ามลบหรือทำ test เดิมให้อ่อนลง
5. ทำ teammate review, CI และ staging integration ตาม workflow ปกติ จากนั้น reviewed release เข้า `main` และ deploy ด้วย Lab 5 pipeline ระบุ commit, image/revision และผลจริง แยก Lab 7 change ออกจากงาน Sprint 2/3 ที่ไม่เกี่ยวข้อง
6. หลัง deploy ทดสอบ changed behavior และ path สำคัญที่ต้องคงอยู่ เช่น user แยกข้อมูลกัน และ Administrator ถูกปฏิเสธจาก finance APIs ใช้ข้อมูลสังเคราะห์เท่านั้น

ไม่ต้องสร้าง branch แยกที่บังคับให้ repo ย้อนเป็น Sprint 1 ล้วน ใบงานอนุญาตให้ทำบน product repository ที่กำลังพัฒนาอยู่ แต่รายงานต้องระบุ baseline, actual pre-change version, test version, main release และ deployed revision ให้ต่อกันได้

## Rubric และหลักฐาน

| Part | คะแนน | หลักฐานหลัก |
|---|---:|---|
| A. Change impact and updated contract | 25 | Issue ที่ระบุ change ซึ่งทั้งสองคนตกลงแล้ว, baseline/pre-change version, impact trace, contract/STS revision และ peer review ก่อนโค้ด |
| B. Implementation and regression-safe delivery | 50 | Test RED บนโค้ดเดิม → implementation → test เดิม GREEN, regression, review, CI/staging, main release, deploy และ post-deploy checks |
| C. Objective engineering metrics | 15 | ตัววัด 5 รายการที่ระบุ definition, scope, เวลา/ช่วงสังเกต, ค่าและแหล่งตรวจสอบ พร้อม action interpretation ไม่เกิน 100 คำ |
| D. Release readiness and retrospective | 10 | readiness สำหรับ maintained Sprint 1 scope, defect/test/debt/config/docs/deploy และ retrospective 3 คำถาม |

### Metrics ที่ต้องเตรียม

ใบงานแนะนำตัววัดต่อไปนี้ เลือก snapshot/window ที่ข้อมูลจริงรองรับ และใช้ขอบเขตสอดคล้องกัน:

| ตัววัด | แหล่งหลักฐานที่ต้องเก็บ |
|---|---|
| Completed Issues | Issue IDs, สถานะ/วันที่ปิด และการแยก duplicate/cancelled |
| Merged PRs | PR IDs, วันที่ merge และ target branch |
| Automated test results | command, suite, tested commit/run และ passed/failed/skipped |
| UAT defect status | Issue IDs, opened/resolved window และนิยาม resolved/retest |
| CI run outcomes | workflow, branch/window, run IDs และ success/failure/cancelled |

ฝังรายการย่อยหรือ summary ที่อ่านตรวจได้อย่างน้อยสอง metric ใน PDF ให้ตรวจย้อนกับยอดได้ เปอร์เซ็นต์ต้องบอกตัวตั้งและตัวหาร ห้ามรวม repo อื่นหรือผลทดสอบเก่ามาปะปน จำนวนมากไม่ใช่หลักฐานคุณภาพโดยตัวมันเอง

### Readiness และ retrospective

ประกาศ **READY หรือ NOT READY** เฉพาะ maintained Sprint 1 scope รวม change ที่ทั้งสองคนตกลงและ behavior เดิมที่ต้องคงอยู่ ไม่ใช่ประกาศว่าผลิตภัณฑ์ครบทั้งสาม Sprint แล้ว รายงาน deployed version, defect แยก severity/status, automated และ selected user-test outcomes รวม failed/skipped, technical debt, configuration/secrets, run docs และ deploy/smoke status พร้อม owner/action ของสิ่งค้าง

แยก **technical debt** (การประนีประนอมที่เพิ่มต้นทุน/ความเสี่ยงในอนาคต) ออกจาก defect และ required feature ที่ยังไม่เสร็จ ตอบ retrospective สั้น ๆ 1–2 ประโยคต่อข้อ โดยอ้างเหตุการณ์จริงและ action ถัดไป:

1. What helped?
2. What hurt?
3. What will change for the final release?

## โครงรายงานและเกณฑ์พร้อมส่ง

- ส่ง **PDF self-contained หนึ่งไฟล์ต่อทีม** ผ่าน LEB2; ไม่ต้องมีวิดีโอสำหรับ Lab 7 และใบงานไม่กำหนดจำนวนหน้าตายตัว
- ระบุทั้งชื่อ/รหัสนักศึกษา, theme, accepted Sprint 1 baseline tag/commit, pre-change commit, submitted main release tag/commit, repository URL และ deployed URL/version
- มีสารบัญ Parts A–D พร้อม page ranges และ evidence IDs; ฝัง change request/team decision, contract excerpts/review, test setup/assertions/output, code diff, regression, review/CI/release/deploy checks และ metric sources ที่ใช้ให้คะแนนไว้ใน PDF
- ใส่ version table เชื่อม baseline → pre-change implementation → test change → main release → deployed revision และอธิบาย merge commits/งาน Sprint 2–3 ที่ไม่เกี่ยวข้อง
- ใส่ contributions, AI-use declaration และ known limitations อย่างตรงไปตรงมา ใช้รูปแบบรายงานเดียวกับ Lab ก่อนหน้า; ลิงก์ช่วยให้ตรวจต่อได้แต่ใช้แทนหลักฐานที่ใบงานกำหนดให้ฝังไม่ได้
- ไม่ต้องแนบ source code ทั้ง repository หรือ SRS ที่ไม่เปลี่ยนทั้งชุด ใช้เฉพาะส่วนที่ถูกประเมินและอ้างหน้าใน PDF

ก่อนส่ง เช็ก checklist ในใบงานและประกาศล่าสุด: ทั้งสองคนตกลง change ที่มีสาระต่อพฤติกรรม Sprint 1 ซึ่ง implement แล้ว, contract/review มาก่อนโค้ด, RED/GREEN เกิดจากเหตุผลที่ถูกต้อง, regression ไม่ถูกลดทอน, release/deploy traceable, metrics ตรวจสอบย้อนกลับได้ และ readiness/retrospective ครบ โดยไม่ต้องแนบหลักฐาน Instructor/TA approval สำหรับ change request

## Test access และการคงระบบไว้ตรวจ

- ใช้ข้อมูลสังเคราะห์และบัญชีทดสอบเท่านั้น ให้ข้อมูลรับรองที่ปลอดภัยของบัญชีทดสอบผ่าน private course handoff ตามที่ใบงานกำหนด
- คง assessed deployment และ public repository ให้เข้าถึงได้ตลอดช่วง grading; อย่าปิดบริการหรือลบ repository ก่อนสิ้นสุดการตรวจ
- ห้ามใส่รหัสผ่านจริง, token, production secret หรือ credential ใด ๆ ใน PDF หรือ Git

## ไฟล์ที่เกี่ยวข้อง

- ใบงานฉบับเต็ม: [`Lab_7_Sprint_1_Maintenance.pdf`](Lab_7_Sprint_1_Maintenance.pdf)
- โครงรายงาน: [`report-outline.md`](report-outline.md)
- แผนรวม Labs 5–7, PD2 และ Final: [`../../project/pocketledger-team-work-plan.md`](../../project/pocketledger-team-work-plan.md)
- Product repository ใช้ path `docs/labs/lab-07/change-and-metrics.md` เป็นบันทึกเตรียมงานเท่านั้น ต้องซิงก์กับ contract ที่ทั้งสองคนตกลงและ main จริงก่อนใช้เป็นหลักฐาน
