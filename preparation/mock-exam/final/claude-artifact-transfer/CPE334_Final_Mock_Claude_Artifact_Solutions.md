# เฉลยละเอียด: CPE334 Final Mock (ชุด Claude Artifact)

เอกสารนี้เป็น**เฉลยละเอียดและคำอธิบายเหตุผลทีละข้อ**สำหรับแบบฝึกหัดใน [CPE334_Final_Mock_Claude_Artifact.md](CPE334_Final_Mock_Claude_Artifact.md) (`RegiQ`, `ShelfShare`, `GradeBook`, `ClubHub`, `D1–D16`) โดยตรวจคำตอบเทียบกับเอกสารทางการของรายวิชา ([Lecture 8–14](../../../lectures/) และ [Final_Exam_Prep_Problems_Jogie.pdf](<../../../lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf>)) และจำลองคำสั่ง Git ส่วน `GradeBook` กับการคำนวณตัวเลขด้วย Python จริง

> **หมายเหตุเรื่องขอบเขตและคะแนน:** ข้อสอบจริงมีคะแนนที่ประกาศชัดเฉพาะส่วน อ. Santawat (**40 คะแนน**: `5/10/10/5/5/5`); คะแนนของส่วน Piyanit (`56`), Suthep (`25 + 45`) และผลรวม `166` ในชุด Claude Artifact เป็นสัดส่วนที่ผู้สร้างเว็บจำลองกำหนดขึ้นเองเพื่อฝึกทำ ไม่ใช่เกณฑ์ทางการของรายวิชา

---

## สารบัญชุดฝึกทั้งหมด 3 ชุด (พร้อมเฉลยครบทุกแนว)

| ชุดแบบฝึกหัด | โดเมนในโจทย์ | เฉลยละเอียด |
| --- | --- | --- |
| **ชุด 1 · อาจารย์ (ทางการ)** | ParkPass, ExamScore, CampusEvents | มีเฉลยใน [Final_Exam_Prep_Problems_Jogie.pdf](<../../../lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf>) และ [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) |
| **ชุด 2 · Claude Artifact (เพื่อน)** | RegiQ, ShelfShare, GradeBook, ClubHub, D1–D16 | **ไฟล์นี้** (ประกอบกับ [CPE334_Final_Mock_Claude_Artifact.md](CPE334_Final_Mock_Claude_Artifact.md)) |
| **ชุด 3 · Mock Exam 25 หน้า (ชุดจำลองสอบจริง)** | UniTick, MakerQueue, ShuttleCLI, ClinicSlot | [CPE334_Final_Mock_Solutions.pdf](../output/pdf/CPE334_Final_Mock_Solutions.pdf) |

---

## ส่วนที่ 1 · Santawat: 1 Architectures

### 1.1 Matching systems to architectures

| ข้อ | ระบบ | คำตอบ | ข้อเท็จจริงที่ตัดสินคำตอบ (อ้างอิง Lecture 8) |
| --- | --- | --- | --- |
| 1 | Festival lost-and-found | **E — Peer-to-peer** | มือถือส่งรูปตรงถึงเครื่องใกล้เคียงโดย**ไม่มีอินเทอร์เน็ตและห้ามมี server กลาง**เป็น SPOF |
| 2 | University back-office integration | **C — SOA** | ระบบเดิม 3 ค่าย (มีระบบอายุ 15 ปี) เปิด service ตาม contract ให้หลาย portal เรียกซ้ำผ่าน **shared service bus (ESB)** |
| 3 | Smart greenhouse | **F — Event-driven** | เซ็นเซอร์ 300 จุด publish reading แล้ว irrigation, dashboard และ alert **ตอบสนองแยกกันแบบ asynchronous** |
| 4 | City food-delivery platform | **B — Microservices** | หลายทีมเป็นเจ้าของแต่ละโดเมน ปล่อยงานแยกอิสระ และต้อง **scale tracking 10 เท่า** ช่วงพักเที่ยงแยกจากเมนู |
| 5 | Thesis-format checker | **D — Serverless** | ใช้งานเบาทั้งปีแต่พีคปลายเทอม งานจบสั้น ~3 วินาที **จ่ายตามการเรียกใช้จริง** และยอมผูก cloud เดียวได้ |

> **ข้อควรจำ:** ตัวอักษร **A (Monolithic)** ไม่ได้ใช้ใน 1.1 ตามกติกาที่ตัวอักษรใช้ซ้ำหรือไม่ใช้เลยได้

### 1.2 Checking proposals

| ข้อ | ระบบ → ข้อเสนอ | ตอบ | ข้อเท็จจริงที่ทำให้ไม่เหมาะ (หรือเหตุผลเมื่อ Yes) |
| --- | --- | --- | --- |
| 1 | Lecture-video transcoder → **Serverless** | **No** | **`Each job runs ~45 minutes of heavy CPU`** — งาน CPU หนักต่อเนื่องราว 45 นาที ชนเพดาน timeout/ต้นทุนของ Serverless (FaaS) |
| 2 | Photography club site → **Monolithic** | **Yes** | **`— (it suits)`** — ผู้พัฒนาคนเดียว ~200 ผู้ใช้ ฟีเจอร์เรียบง่าย รันบน server ของคณะ ไม่จำเป็นต้องแยกบริการ |
| 3 | Exam-seat lookup → **SOA** | **No** | **`Replies must arrive within 50 ms (low latency)`** *(และ `One small, single system: the bus overhead outweighs any reuse`)* — ระบบเดี่ยวขนาดเล็ก 1 ฐานข้อมูล ไม่มีการเชื่อมข้ามระบบ การใส่ ESB/contract เพิ่มความหน่วงเกินจำเป็นจนเสี่ยงหลุด SLA 50 ms |
| 4 | Medicine ledger (5 รพ.) → **Peer-to-peer** | **No** | **`Every node must show exactly the same count (strict consistency)`** — ระบบจ่ายยาต้องเห็นยอดคงเหลือตรงกันทันทีทุกจุด (strict consistency) ซึ่ง P2P ทำได้ยากและเสี่ยงจ่ายยาซ้ำ |
| 5 | National tax-filing portal → **Microservices** | **Yes** | **`— (it suits)`** — มี 9 ทีมแยกเจ้าของฟีเจอร์ ปล่อยงานอิสระ และส่วนยื่นภาษีพีค 50 เท่าช่วงสัปดาห์สุดท้ายแยกจากส่วนอื่น |

---

## ส่วนที่ 2 · Santawat: 2 Scaling (`RegiQ`)

ตัวเลือก: `More web servers`, `Shared session store`, `Read replicas`, `Cache`, `CDN`, `Message queue`

| ข้อ | อาการในโจทย์ RegiQ | ช่องที่ต้องติ๊ก | วิธีคิดทีละชั้น |
| --- | --- | --- | --- |
| 1 | Web servers 100% CPU จน timeout แต่ DB อยู่ที่ 20% CPU | **More web servers** | คอขวดอยู่ที่การ render หน้าเว็บในชั้น web tier ไม่ใช่ฐานข้อมูล จึงขยายเฉพาะจำนวน web server หลัง Load Balancer |
| 2 | ตะกร้าวิชาหายเมื่อ LB สลับ request ไป web server อีกเครื่อง | **Shared session store** | เดิม session อยู่ในหน่วยความจำของเครื่องเดียว เมื่อแยก state ไป Shared store (เช่น Redis) ทุก web server จะ stateless และแทนกันได้ |
| 3 | PostgreSQL primary 95% CPU โดย 90% อ่าน course catalogue เดิมซ้ำ | **Read replicas** และ **Cache** *(ติ๊ก 2 ช่อง)* | **Cache** เก็บ catalogue ใน memory ลด query ซ้ำเข้า DB; ส่วน **Read replicas** ช่วยกระจายโหลดอ่านที่เหลือออกจาก primary (ข้อควรระวัง: ถ้าโจทย์เปลี่ยนเป็น *เขียนหนัก* ทั้งคู่จะไม่ช่วยแก้ตรงจุด) |
| 4 | ผู้ใช้ต่างประเทศโหลดรูป/ฟอนต์/JS 8 วินาที แต่ API 150 ms | **CDN** | ปัญหาอยู่ที่ระยะทางของไฟล์ static จึงกระจายผ่าน edge server ใกล้ผู้ใช้ ส่วน API ยังคงยิงเข้า origin |
| 5 | กด Confirm ช้า 25 วินาทีเพราะสร้าง PDF/ส่งอีเมล sync และหายเมื่อ SMTP ล่ม | **Message queue** | ย้ายงานช้าไปทำแบบ async ผ่าน worker + queue ทำให้ HTTP ตอบกลับผู้ใช้ทันที และ retry ได้เมื่อ SMTP กลับมาทำงาน |

---

## ส่วนที่ 3 · Santawat: 3 Workflow & DevOps

### 3.1 Matching teams to workflows

| ข้อ | ทีมและบริบท | Workflow | ข้อเท็จจริงที่ตัดสินคำตอบ |
| --- | --- | --- | --- |
| 1 | Firmware v2.x & v3.x ยังอัปเดตทั้งคู่ + QA sign-off ทุกรุ่น | **GitFlow** | **`Two versions are maintained and each release needs sign-off`** — มีหลายรุ่นที่ดูแลคู่ขนานและมีรอบอนุมัติก่อนปล่อย |
| 2 | วิศวกรอาวุโส 8 คน ดูแล SaaS 1 รุ่น + merge วันละหลายครั้ง + feature flags + test 4 นาทีแน่น | **Trunk-Based Development** | **`Many small merges a day with feature flags hiding unfinished work`** — รวมโค้ดถี่เข้า trunk พร้อม tests แน่นและ flag ซ่อนงานค้าง |
| 3 | นักศึกษา 4 คน ทำเว็บชมรม 1 รุ่น + branch สั้น 1 วัน + PR review + CI + deploy ทันที ไม่ใช้ flag | **GitHub Flow** | **`Short-lived branches, reviewed PRs, deploy after each merge`** — มีรุ่น production เดียวและไม่ใช้ feature flags |
| 4 | โปรแกรมบัญชี 2025 & 2026 ดูแลทั้ง 2 รุ่น + ปล่อยรุ่นผ่าน release branch นาน 1 เดือน | **GitFlow** | **`Two editions are supported, with scheduled release stabilisation`** — แยก branch ปรับเสถียรก่อนออกรุ่นและดูแลหลาย edition |
| 5 | Start-up เว็บเดียว deploy ~20 ครั้ง/วัน commit ตรงเข้า trunk + toggles ซ่อนหน้าไม่เสร็จ | **Trunk-Based Development** | **`Commits go straight to trunk with toggles hiding unfinished screens`** — การพัฒนาตรงบน trunk อาศัย toggles คุมการเปิดใช้ |

### 3.2 Identifying the concept

| ข้อ | สถานการณ์ | คำตอบ | เหตุผล |
| --- | --- | --- | --- |
| 1 | Container ตายตอนตี 2 มีตัวใหม่ขึ้นแทนและส่ง traffic เฉพาะตัวที่ผ่าน health check | **A — Container orchestration** | การ self-heal, schedule และ routing ตาม health probe ขณะรัน |
| 2 | ทุก PR ติดตั้ง deps, build, รัน 400 tests และกันปุ่ม merge ถ้าพัง | **C — Continuous Integration** | ตรวจสอบการรวมโค้ดอัตโนมัติในระดับ PR/CI |
| 3 | Merge เข้า main แล้วปล่อยไป staging อัตโนมัติ แต่ Release manager กด Promote ขึ้น prod | **D — Continuous Delivery** | โค้ดพร้อมปล่อยตลอดเวลา แต่ยังมี human approval ก่อนขึ้น production |
| 4 | ไฟล์ Terraform ประกาศ network, VMs, Cloud SQL เพื่อสร้าง env ใหม่ซ้ำได้ใน region อื่น | **B — Infrastructure as Code** | จัดเตรียมโครงสร้างพื้นฐานจากไฟล์ที่เก็บเวอร์ชันใน Git |
| 5 | ทุก commit ที่ผ่านทุกด่านออกถึงลูกค้าใน 15 นาทีโดยไม่ต้องรออนุมัติ | **E — Continuous Deployment** | ปล่อยสู่ production อัตโนมัติทันทีที่ผ่าน quality gates ครบ |

### 3.3 Pipeline checks

| ข้อ | ปัญหาใน PR | คำตอบ | เหตุผล |
| --- | --- | --- | --- |
| 1 | อัปเกรด XML parser ที่มี CVE RCE สาธารณะ | **O — Dependency security scanner** | ตรวจช่องโหว่ของ library/dependency ภายนอกใน lockfile |
| 2 | commit `.env` ที่มี `STRIPE_SECRET_KEY=...` | **R — Secret scanning** | ดักจับคีย์ลับ/รหัสผ่านที่หลุดเข้า commit (และต้อง revoke/rotate คีย์ทิ้งด้วย) |
| 3 | เพิ่มสูตรส่วนลด 40 บรรทัด ไม่มีเทสต์รันผ่านเลย | **M — Code coverage report** | รายงานส่วนของโค้ด/branch ที่ยังไม่มีเทสต์รันครอบคลุม |
| 4 | ก๊อปปี้ validation 25 บรรทัดซ้ำ 4 controllers | **N — Code quality metrics** | ตรวจความซ้ำซ้อน (duplication), ความยาว และ complexity |
| 5 | Unused imports, ย่อหน้ามั่ว, ปน `snake_case`/`camelCase` | **K — Linter** | ตรวจ syntax style และ formatting conventions |

> **ตัวลวง:** **S (Feature flag)** และ **T (Load balancer health check)** เป็นกลไกตอนระบบทำงานจริง (runtime/deployment) ไม่ใช่ PR pipeline check

---

## ส่วนที่ 4 · Piyanit: Software Quality (`ShelfShare`)

### P1 · Equivalence partitions and boundaries (ยืม `1–14` วัน, จำนวนเต็ม)
- **จำนวน Equivalence Partitions สำหรับจำนวนวันเต็ม:** **`3` กลุ่ม** คือ `(1) น้อยกว่า 1 วัน (Invalid)`, `(2) 1–14 วัน (Valid)` และ `(3) มากกว่า 14 วัน (Invalid)` *(ข้อชี้แจง: หากโจทย์ถามกรณีรับ input ผิดชนิด/ไม่เป็นจำนวนเต็มด้วย ค่อยแยกพาร์ติชัน invalid type เพิ่มต่างหาก)*

| วันยืม | Expected | เหตุผลที่อยู่ในชุดทดสอบ (Why this value) |
| --- | --- | --- |
| **0 days** | **Reject** | **Below the minimum** (ขอบนอกด้านซ้าย = `min - 1`) |
| **1 day** | **Accept** | **Minimum boundary** (ค่าต่ำสุดที่ยอมรับ = `min`) |
| **7 days** | **Accept** | **Valid-partition representative** (ตัวแทนกลางช่วง valid) |
| **14 days** | **Accept** | **Maximum boundary** (ค่าสูงสุดที่ยอมรับ = `max`) |
| **15 days** | **Reject** | **Above the maximum** (ขอบนอกด้านขวา = `max + 1`) |

### P2 · Decision table for a borrow request
ลำดับตรวจ: `Signed in?` → `Member role?` → `Book available?`

| Signed in · Member · Available | Expected HTTP Status | เหตุผล |
| --- | --- | --- |
| `No · — · —` | **401 Unauthorized** | ยังไม่ยืนยันตัวตน จึงไม่ต้องตรวจ role/ความพร้อมของหนังสือ |
| `Yes · No (librarian) · —` | **403 Forbidden** | ยืนยันตัวตนแล้วแต่บทบาทไม่มีสิทธิ์ขอยืม |
| `Yes · Yes · No` | **409 Conflict** | มีสิทธิ์ครบ แต่ขัดแย้งกับสถานะ/ความพร้อมของทรัพยากร (หนังสือถูกยืมอยู่) |
| `Yes · Yes · Yes` | **201 Created** | ผ่านทุกเงื่อนไข สร้างคำขอยืมสำเร็จ |

### P3 · State transitions
วงจร: `Requested → Approved → Borrowed → Returned`; ยกเลิกได้เฉพาะ `Requested` หรือ `Approved` → `Cancelled` (`Cancelled` และ `Returned` เป็น terminal state)

| สถานะปัจจุบัน · Action | Expected | เหตุผล |
| --- | --- | --- |
| `Requested · librarian approves` | **→ Approved** | เปลี่ยนสถานะตาม flow ปกติ |
| `Approved · member cancels` | **→ Cancelled** | สมาชิกยังยกเลิกได้ก่อนรับหนังสือ (`Approved`) |
| `Borrowed · member cancels` | **Reject, state unchanged** | ยืมหนังสือไปแล้ว ยกเลิกไม่ได้ สถานะยังเป็น `Borrowed` |
| `Borrowed · librarian records return` | **→ Returned** | บันทึกการคืนสู่ terminal state |
| `Cancelled · librarian approves` | **Reject, state unchanged** | `Cancelled` เป็น terminal state ห้ามอนุมัติซ้ำ |

### P4 · Statement vs Branch coverage (`if (days > 14 || !isMember) fee = 20;`)
1. **Single test for 100% statement coverage:** **`lateFee(20, true)`** — ทำให้เงื่อนไข `if` เป็นจริง (`20 > 14`) จึงเข้าทำงานครบทุกบรรทัดรวม `fee = 20;`
2. **Smallest number of tests for 100% branch coverage of `if`:** **`2` เคส** — เช่น `lateFee(20, true)` (branch **True**) และ `lateFee(3, true)` (`3 > 14` เท็จ และ `!true` เท็จ → branch **False**) *(เสริม: ถ้าวัดระดับ MC/DC นอกสไลด์ L12 หน้า 27 จะเพิ่ม `lateFee(3, false)` เป็น 3 เคส)*
3. **100% statement coverage โดยไม่มี `assert` สรุปอะไรได้:** **`Every line ran, but nothing shows the result is correct`** — coverage บอกแค่ว่าบรรทัดถูกรัน ไม่ได้ยืนยันความถูกต้องตาม AC

### P5 · Level, type or technique?
- **Test Levels:**
  1. เรียก `isOverdue(dueDate, today)` แบบ fixed dates ไม่มี DB/นาฬิกา → **Unit**
  2. ยิง `POST` เข้า API และตรวจแถวใน test PostgreSQL ผ่าน Prisma → **Integration**
  3. บรรณารักษ์ลองงานจริงเทียบกับนโยบายห้องสมุด → **Acceptance**
- **Test Types:**
  1. หลัง deploy เปิดหน้าแรก/login/ดูหนังสือ 1 หน้าเพื่อเช็กก่อนเทสต์ใหญ่ → **Smoke**
  2. รันชุดเทสต์จองเดิมทั้งหมดซ้ำหลังเปลี่ยนชื่อ date helper → **Regression**
  3. ส่ง `title=' OR 1=1 --` เข้าช่องค้นหา → **Security**

### P6 · Severity vs Priority

| ข้อบกพร่อง | Severity | Priority | เหตุผล |
| --- | --- | --- | --- |
| สมาชิก 2 คนยืมหนังสือเล่มกายภาพเดียวกันพร้อมกันได้ | **High** | **High** | ข้อมูลและกฎธุรกิจพังหนักและเกิดได้ทันทีในการใช้งานจริง |
| รายงานสรุปประจำปีล่ม (ใช้งานเฉพาะเดือน พ.ค., ตอนนี้ พ.ย.) | **High** | **Low** | ฟีเจอร์พังทั้งส่วน (severity สูง) แต่ยังไม่ถึงกำหนดใช้และไม่กระทบ Sprint ปัจจุบัน |
| ป้ายหน้าแรกแจ้งวันงานสัปดาห์หนังสือพรุ่งนี้ผิด | **Low** | **High** | ระบบหลักทำงานได้ (severity ต่ำ) แต่เวลาเปิดงานคือพรุ่งนี้จึงต้องแก้ด่วน |
| ปุ่ม “Return” เอียงจากศูนย์กลาง 2 px ในหน้าประวัติ | **Low** | **Low** | กระทบความสวยงามเล็กน้อย ไม่ขวางการทำงาน |

### P7 · Is this bug report usable?
- **ต้องเพิ่ม (5 ข้อ):** `Environment / build`, `Preconditions`, `Exact reproduction steps`, `Expected vs actual result`, `Evidence (screenshot, request ID, sanitised logs)`
- **ห้ามเลือก/ไม่เกี่ยว:** `The developer who probably caused it` (ไม่เป็นประโยชน์ต่อการทำซ้ำ/blameless), `The reporter's password` (**ละเมิด security ห้ามขอรหัสผ่านผู้ใช้จริง**)

### P8 · UX, consistency and accessibility
1. **การปรับปรุงฟอร์มยืม (เลือก 3 ข้อ):** บอกเป็นข้อความว่าผิดอะไรและแก้อย่างไร, คงค่าที่ผู้ใช้กรอกไว้แล้วไม่ล้างทิ้ง, ใส่ `<label>` ให้เห็นชัดแทน placeholder ล้วน *(ไม่เลือก error แค่กรอบแดงอย่างเดียว และไม่เลือกปิด keyboard navigation)*
2. **Consistency Types:**
   - สีปุ่ม Save ต่างหน้ากัน (profile น้ำเงิน / request เขียว) → **Visual**
   - กด Enter ใน search แล้ว submit แต่ใน request แล้วล้างฟอร์ม → **Behavioural**
   - ลิงก์ Logout ไปซ่อนใต้ “Book categories” → **Logical**
   - ใช้ไอคอนรถเข็นแทน “หนังสือที่บันทึกไว้” สวนความหมายสากล → **External**
3. **Jakob's Law:** **`Users spend most time on other sites, so they expect yours to work the same way`**

### P9 · Security at the trust boundary
1. **แก้ปัญหาซ่อนปุ่ม Approve ใน UI แต่ยิง API ตรงได้:** **`Check the librarian role on the server for that endpoint and add a 403 API test`**
2. **Security Checklist (เลือก 3 ข้อ):** `Passwords stored with a slow salted hash`, `Parameterised queries / ORM instead of string-built SQL`, `Members can only view their own requests (ownership check)` *(ห้ามโชว์ full stack trace ให้ผู้ใช้ และห้ามเก็บ DB password ใน Git)*

### P10 · Maintenance type, debt or defect?
- **Maintenance Types:**
  1. แก้บั๊กหนังสือคืนแล้วยังค้างสถานะ `Borrowed` → **Corrective**
  2. อัปเกรดระบบ login ตามผู้ให้บริการ SSO ใหม่ → **Adaptive**
  3. เพิ่มฟีเจอร์ “reserve next copy” ตามคำขอบรรณารักษ์ → **Perfective**
  4. รวม validation ที่ซ้ำใน 3 routes เป็นฟังก์ชันเดียว + เพิ่มเทสต์ → **Preventive**
- **Finding Labels Before Release:**
  1. สมาชิก B เปิดประวัติการยืมของ A ได้ (ผิด AC) → **Defect**
  2. ก๊อปปี้สูตรคำนวณค่าปรับไว้ใน 2 services (ทำงานถูกวันนี้ แต่แก้ยาก) → **Technical debt**
  3. ขั้นตอนอนุมัติของบรรณารักษ์ตามสเปกยังไม่เคยถูกสร้าง → **Unfinished feature**
  4. คำนวณค่าปรับด้วย hard-coded `5` แทน `DAILY_FINE` (วันนี้ถูก แต่เพิ่มภาระแก้) → **Technical debt**

### P11 · Release readiness
1. **หลักฐาน Release Gate เพิ่มเติม (เลือก 4 ข้อ):** `Acceptance criteria met and UAT feedback reviewed`, `Release notes, deployment and rollback instructions`, `Role enforcement and safe error messages verified`, `Regression and critical-flow test evidence on the release candidate` *(ไม่เลือกจำนวน LOC ใน sprint)*
2. **เมื่อ Critical security test ล้มใน Production หลัง deploy 1 ชั่วโมง ลำดับแรกคือ:** **`Assess impact, notify stakeholders, roll back (or disable the feature) and validate recovery`**

### P12 · Quality grab-bag
- **Verification vs Validation:**
  - API ปฏิเสธวันคืนที่มาก่อนวันยืมตาม SRS → **Verification**
  - สมาชิกค้นหาและยืมหนังสือจนจบเองได้โดยไม่ต้องถามบรรณารักษ์ → **Validation**
- **Multiple Choice:**
  1. เทสต์ผ่าน/พังสลับวันโดยโค้ดไม่เปลี่ยน → **`Shared test data or timing makes it flaky`**
  2. เปลี่ยน nested `if/else` เป็น guard clauses โดยพฤติกรรมคงเดิม → **`Refactoring`**
  3. “สมาชิก 2 คนกดยืมเล่มสุดท้ายพร้อมกัน” มาจากเทคนิค → **`Error guessing`**

---

## ส่วนที่ 5 · Suthep: Git (`GradeBook` — ตรวจจำลองใน Git จริงแล้ว)

> สัญลักษณ์ย่อ: `s2 = sprint_2_staging`, `o/s2 = origin/sprint_2_staging`

### G1 · Before and after fetch
หลัง Ploy รัน `git fetch origin`:
- **`main`:** **`C`** (ยังไม่ได้ switch/merge)
- **`feature/export`:** **`D`**
- **`origin/main`:** **`E`** (fetch ดึง `E` และเลื่อน remote-tracking ref `origin/main` บนเครื่อง Ploy จาก `C` → `E`)
- **`HEAD`:** **`D`** (ผ่าน `feature/export` ที่ checkout อยู่)
- **`Is E now in Ploy's local graph?`:** **`Yes`** (`E` อยู่บน `origin/main` แยกสายจาก `C`)

เมื่อ Ploy รัน `git switch main` แล้ว `git merge origin/main`:
- คำตอบ: **`Fast-forward: main moves from C to E, no new commit`** (เพราะ `C` เป็นบรรพบุรุษตรงของ `E` บน `main`)

### G2 · Merge a divergent sprint branch and publish
ปัจจุบันอยู่ที่ `E` (`HEAD → sprint_2_staging`), `origin/sprint_2_staging` ในเครื่องยังค้างที่ `C`, บน GitHub มี `D` (`D` และ `E` แก้คนละไฟล์):
1. `git fetch origin` *(ดึง D และเลื่อน `origin/sprint_2_staging` → D; local E และ working tree ไม่เปลี่ยน)*
2. `git merge origin/sprint_2_staging` *(สร้าง merge commit `F` ที่ `first parent = E`, `second parent = D`)*
3. `git push origin sprint_2_staging` *(ส่ง F ขึ้น GitHub และเลื่อน `origin/sprint_2_staging` → F)*

*(หมายเหตุ: ถ้าเขียน `git pull origin sprint_2_staging` ก็ได้ merge commit `F` เหมือนกันก่อน `push` แต่การแยก `fetch` แล้ว `merge` ทำให้ตรวจสอบกราฟหลัง fetch ก่อนรวมงานได้ชัดกว่า)*

### G3 · Reading the divergent history (หลัง `fetch` และก่อนมี `F`)

| ข้อความ | คำตอบ | เหตุผล |
| --- | --- | --- |
| `git fetch origin` รวม `D` เข้า local `sprint_2_staging` แล้ว | **False** | `fetch` ดาวน์โหลด commits และขยับเฉพาะ `origin/*` ไม่แก้ local branch |
| `git merge --ff-only origin/sprint_2_staging` จะสำเร็จ | **False** | `D` และ `E` แยกสายจาก `C` (`E` ไม่ใช่ ancestor ของ `D`) จึง fast-forward ไม่ได้ |
| Normal merge สร้าง merge commit แม้ไม่มี conflict | **True** | ประวัติแตกสายต้องสร้าง merge commit `F` มี 2 parents (`E`, `D`) เพื่อเชื่อมประวัติ |
| หลัง merge แต่**ก่อน push** `origin/sprint_2_staging` ชี้ที่… | **D** | ref ฝั่ง remote-tracking ยังอยู่ `D` จนกว่าจะ `push` สำเร็จ |
| หลัง **push** `origin/sprint_2_staging` ชี้ที่… | **F** | การ `push` สำเร็จจะเลื่อนทั้ง branch บน GitHub และ `origin/sprint_2_staging` ในเครื่องไป `F` |
| ถ้าใช้ `git pull origin sprint_2_staging` แทน `fetch + merge` จะได้… | **the same merge commit F** | `pull` คือ `fetch` + `merge` (ค่าเริ่มต้นแบบ merge) เข้าสาขาที่ checkout (`sprint_2_staging`) |

### G4 · Resolve a conflict and finish the merge
1. **คอมเมนต์ที่มาจาก branch ที่ checkout อยู่ (`HEAD`):**
   **`“Round half up, so 49.5 becomes 50.” (between <<<<<<< HEAD and =======)`**
2. **ขั้นตอนและเนื้อหาไฟล์ที่แก้ถูกต้อง:**
   - รัน `git fetch origin` → `git merge origin/sprint_2_staging` (หยุดที่ conflict)
   - แก้ `grade_calc.py` ให้**คงคอมเมนต์ทั้งสองบรรทัดและลบ marker ทั้งหมด** (`<<<<<<<`, `=======`, `>>>>>>>`):
     ```python
     # Round half up, so 49.5 becomes 50.
     # Scores are rounded before letter grades are assigned.
     def round_score(x):
         return math.floor(x + 0.5)
     ```
   - Stage เฉพาะไฟล์และปิด merge (**ห้าม** `git add .` และ**ไม่ต้อง**สั่ง `git merge` ซ้ำ):
     `git add grade_calc.py` → `git commit -m "Keep both rounding comments"` → `git push origin sprint_2_staging`

### G5 · Ship one fix without the unfinished work
อยู่บน `main` (`C`), `sprint_2_staging` มี `D` (WIP) — `E` (fix อิสระ) — `F` (WIP):
1. **คำสั่งบน `main`:** `git cherry-pick E` แล้ว `git push origin main` *(ได้ commit ใหม่ `G` บน `main`; ห้าม `merge sprint_2_staging` เพราะจะติด `D` มาด้วย)*
2. **commit ใหม่ `G` มี ID (SHA) เดียวกับ `E` ไหม:** **`No: same change, but a different parent, so a different commit`** (`G` มี parent คือ `C` ขณะที่ `E` มี parent คือ `D`)

### G6 · Undo a published commit safely
`G` ถูก push ขึ้น `main` และทีม fetch ไปแล้ว → ห้าม rewrite history (`reset`/`rebase` + `--force`):
- **คำสั่ง:** `git revert G` แล้ว `git push origin main` *(สร้าง commit ใหม่ `H` ย้อนผลของ `G` โดยยังเก็บ `G` ไว้ในประวัติ และ `D–E–F` บน `sprint_2_staging` คงเดิม)*

---

## ส่วนที่ 6 · Suthep: Deploy, UAT, Metrics, Review (`ClubHub`)

### J1 · Place ClubHub on GCP
| องค์ประกอบ / หน้าที่ใน ClubHub | บริการที่เลือก |
| --- | --- |
| Run the React frontend container | **Cloud Run** (FE service) |
| Run the Express backend container | **Cloud Run** (BE service) |
| Membership and application records (PostgreSQL) | **Cloud SQL** |
| Club logos and uploaded application PDFs | **Cloud Storage** |
| The built frontend and backend images | **Artifact Registry** |
| The LINE messaging API key | **Secret Manager** |
| Build, test and deploy on every merge to main | **GitHub Actions** |
| Read the stack trace from a failed startup | **Cloud Logging** |
| Watch the 5xx error rate and latency over the week | **Cloud Monitoring** |

- **ใครควรมีสิทธิ์อ่าน LINE messaging API key:** **`Only the backend service account`** (ห้ามส่งเข้า React frontend เพราะผู้ใช้ทุกคนเปิดดูโค้ด client ได้)

### J2 · Persistence and the 503
1. **PostgreSQL data survives container replacement?**
   - Docker on Compute Engine VM, persistent disk volume → **Yes**
   - Inside a Cloud Run container's local filesystem → **No** *(ephemeral; หายเมื่อ instance ถูกแทน/restart)*
   - Docker on a VM, no volume (container writable layer) → **No** *(ผูกติดอายุ container นั้น)*
   - Cloud SQL, app on Cloud Run → **Yes** *(แนะนำที่สุด)*
2. **CI เขียวทั้งหมด แต่ backend ใหม่ตอบ `HTTP 503` — ถือว่า release สำเร็จไหม:**
   **`No: CI proves the build and tests passed, not that the running service starts and reaches its dependencies`**
3. **ต้องตรวจอะไรก่อนสำหรับ 503 (เลือก 4 ข้อ):** `Cloud Logging for startup errors and exceptions`, `Which revision and image digest are serving`, `Cloud SQL connectivity and Secret Manager permissions for the service account`, `Port / listening configuration of the container` *(ไม่เลือกสีปุ่ม login)*

### J3 · Release identifiers and checks
| สิ่งที่ต้องการรู้ / ตรวจ | คำตอบ |
| --- | --- |
| โค้ด source version ไหนที่ถูกนำมา build | **Git commit SHA** |
| เนื้อหา Docker image ตัวไหนที่กำลังรันอยู่ | **Docker image digest** (`sha256:...`) |
| รุ่นที่ deploy + config ใดที่กำลังรับ request จริง | **Cloud Run revision** |
| หลัง deploy ทันที: เว็บโหลดได้ API ตอบ ต่อ DB ได้ | **Smoke test** |
| ผู้ใช้จริงตรวจเส้นทางสมัครและอนุมัติ | **UAT** |
| การ rollback แอปคือการ redeploy อะไรก่อนหน้า | **Cloud Run revision** *(ที่รู้ว่าใช้งานได้ดี/อิง digest เดิม)* |

### J4 · Independent UAT: categories and triage
1. **หมวดหมู่ของ UAT cases:**
   - Member applies → officer approves → sees `Approved` → **Normal domain journey**
   - Member B opens A's application by direct URL → **Forbidden role / ownership**
   - Withdraw → reload next day: still `Withdrawn`, history kept → **State / history / persistence**
   - Apply with `10.1 MB` PDF (limit `10 MB`) → **Business rule / boundary**
2. **Triage Findings:**
   - `F-1` B อ่าน PDF ของ A ผ่าน URL ได้ → **Critical security defect** *(ข้อมูลส่วนตัวรั่ว แก้อันดับ 1)*
   - `F-2` Officer อนุมัติคำขอที่ `Withdrawn` ไปแล้วได้ → **Major functional defect**
   - `F-3` ปุ่มสะกด “Aprove” → **Minor defect**
   - `F-4` ขอ bulk approve 50 รายการ (ไม่อยู่ใน Sprint 1) → **Enhancement** *(บันทึกเป็น change request)*
   - `F-5` ผู้ทดสอบอีกคนรายงาน F-1 ซ้ำ → **Duplicate**
   - `F-6` ผู้ทดสอบคาดให้ Withdrawn กลับมาอนุมัติได้ ทั้งที่ AC กำหนดว่าสิ้นสุดแล้ว → **Not a defect** *(อ้าง AC เดิม)*
3. **Acceptance decision เมื่อ F-1 และ F-2 ยังเปิดอยู่:**
   **`Not Accepted: fix, then the independent team re-tests on the identified release`**

### J5 · Requirement change: RED → GREEN and retests
กฎเดิม: ถอนได้ทุกสถานะยกเว้น `Withdrawn` · กฎใหม่: ถอนได้เฉพาะ `Pending`
1. **โค้ดที่แก้ไขถูกต้อง:** **`return status === "Pending";`**
2. **New test ที่ RED บนโค้ดเดิมและ GREEN หลังแก้:** **`expect(canWithdraw("Approved")).toBe(false)`** *(โค้ดเดิมคืน `true` จึง fail/RED; โค้ดใหม่คืน `false` จึง pass/GREEN)*
3. **การจัดการ Test Suite เดิม (ห้ามลบเทสต์ของกฎที่ยังอยู่!):**
   - `T1 · Approved member can withdraw` → **Revise expected result** *(ปรับ expected เป็นปฏิเสธ/false ตามกฎใหม่)*
   - `T2 · Pending member can withdraw` → **Keep, rerun**
   - `T3 · Officer approval Pending → Approved` → **Keep, rerun**
   - `T4 · Member B cannot view A's application` → **Keep, rerun**

### J6 · Metrics detective (`ClubHub`)
1. **การคำนวณ (ตรวจด้วย Python แล้ว):**
   - **CFR Sprint 1:** `3 / 12 × 100%` = **`25%`** (หรือ `25.0%`)
   - **CFR Sprint 2:** `2 / 16 × 100%` = **`12.5%`** *(ลดลง `12.5 percentage points (pp)` หรือคิดเทียบค่าเดิมคือลด `50%`)*
   - **Total UAT defects Sprint 2:** `2 + 5 + 6` = **`13`** *(จาก Sprint 1 = `8 + 5 + 3 = 16`)*
   - **Percentage drop in total UAT defects (1 decimal):** `(16 − 13) / 16 × 100% = 3 / 16 × 100% = 18.75%` → ปัด 1 ตำแหน่ง = **`18.8%`**
   - **MTTR improvement (%):** `(60 − 45) / 60 × 100%` = **`25%`** (เร็วขึ้น 15 นาที)
2. **MTTR บอกอะไรที่ CFR ไม่บอก:** **`How fast service is restored once an incident happens`**
3. **ตอบโต้คำกล่าว “Defects fell ~19%, let's cut UAT time”:**
   **`The arithmetic is right but the claim isn't: UI defects doubled, feature count/UAT effort and severity may differ; don't cut UAT`**

### J7 · Review the AI-generated PR (`apply(request, auth_student_id, club_id)`)
1. **ตรวจเทียบ FR-1 .. FR-5:**
   - **FR-1 (identity จาก session):** **Satisfied** (`student_id = auth_student_id`)
   - **FR-2 (เฉพาะ `Recruiting`):** **Violated** (เช็กแค่ว่า `club` มีอยู่ ไม่ได้เช็ก `club.status == "Recruiting"`)
   - **FR-3 (ไม่เกิน `max_members`):** **Violated** (ใช้ `>` แทน `>=` → เมื่อมี `30/30` คนที่ 31 ยังผ่านเข้าได้)
   - **FR-4 (ห้ามสมัคร active ซ้ำในชมรมเดิม):** **Violated** (ไม่มีการตรวจ active application เดิมของ `student_id` เลย)
   - **FR-5 (บันทึกเป็น `Pending`):** **Violated** (โค้ดบันทึก `status = "Approved"` แทน `"Pending"` ข้ามขั้นตอน officer)
2. **ชมรมรับได้ 30 และมี 30 คนแล้ว โค้ดทำงานอย่างไร:**
   **`Accepts: 30 > 30 is false, so one extra member gets in; use >=`**
3. **การตัดสินใจต่อ PR ทั้งที่ 31 existing tests ผ่านหมด:**
   **`Request changes: fix FR-2–FR-5, add positive and negative tests, rerun regression, re-review, merge when review and CI pass`**

---

## ส่วนที่ 7 · Theory Drill (`D1–D16`)

| ข้อ | คำถามสำคัญ | คำตอบที่ถูกต้อง | เหตุผล / จุดเชื่อมโยงกับสไลด์ |
| --- | --- | --- | --- |
| **D1** | ภาพผังที่นั่งโหลดช้าจากญี่ปุ่น แต่หน้าสั่งซื้อปกติ | **CDN** | เสิร์ฟ static assets (รูป/JS/CSS) จาก edge ใกล้ผู้ใช้ (L8) |
| **D2** | สถาปัตยกรรมค่าเริ่มต้นเมื่อไม่มีส่วนที่ต้อง scale แยก | **Layered / 3-tier deployed as one unit** | ลด overhead ของระบบกระจายจนกว่าจะมีเหตุผล NFR/scale บังคับ (L8) |
| **D3** | เหตุผลที่มี Strangler pattern | **To replace a monolith one domain at a time while both run side by side** | ย้ายทีละส่วนอย่างปลอดภัย (Transform → Coexist → Eliminate) (L8) |
| **D4** | ใน GitFlow `hotfix` แตกจากไหนและรวมเข้าไหน | **main, merged into main and develop** | แก้ปัญหา production บน `main` แล้ว sync กลับ `develop` (L9) |
| **D5** | `calculateFee(3)` คืนค่า 250 แทนที่คาด จับด้วย check 3.3 ข้อใด | **L Unit tests** | ตรวจ logic/สูตรคำนวณผ่าน assertion (L9 / L14) |
| **D6** | `etcd` ใน Kubernetes คืออะไร | **The key-value store holding cluster state** | เก็บสถานะและ config ทั้งหมดของ cluster ใน control plane (L9) |
| **D7** | Declarative IaC หมายถึงอะไร | **the desired end state; the tool works out the steps** | ระบุผลลัพธ์ปลายทาง (เช่น Terraform) แทนการสั่งทีละขั้นแบบ Imperative (L9) |
| **D8** | GitHub Actions จะสั่งให้ 2 jobs รันต่อกันเป็นลำดับเมื่อใด | **the second declares `needs: <first>`** | ปกติ jobs ใน workflow รันขนานกันเป็นค่าเริ่มต้น (L9) |
| **D9** | Cloud Run จัดอยู่ในโมเดลใดมากที่สุด | **PaaS** | ส่ง container/image ให้แพลตฟอร์มรันโดยไม่ต้องบริหาร OS/VM (L11) |
| **D10** | ข้อใด **ไม่ใช่** 1 ใน 5 DORA metrics | **Lines of code per developer** | LOC เป็นแค่ activity metric ไม่ใช่ DORA throughput/instability (L13) |
| **D11** | AI เขียนทั้ง code และ tests ตามกฎผิดจน CI เขียว อะไรช่วยกันได้ | **Independent AC review, negative tests, backend access checks** | คนต้องทวนสัญญา AC อิสระ ไม่ใช้เทสต์ที่ AI แต่งเองตามกฎผิดมาตัดสิน (L13) |
| **D12** | First parent ของ merge commit คือสาขาใด | **the branch that was checked out when you ran git merge** | `parent 1 = HEAD` (สาขาที่ยืนอยู่), `parent 2 = สาขาที่นำเข้า` (L9) |
| **D13** | `git push` ถูกปฏิเสธด้วย `non-fast-forward` ควรทำอย่างไร | **fetch, merge (or pull), then push** | ดึงงานล่าสุดมารวมให้เรียบร้อยในเครื่องก่อน แล้วจึง push ใหม่ (L9) |
| **D14** | ระหว่าง defect fix กับ change request อันใดต้องแก้ AC/contract ก่อน | **The change request** | Change เปลี่ยนกฎ จึงต้องปรับ AC/contract ก่อนแล้วค่อยแก้โค้ด; Defect fix ยึดกฎเดิม (L13) |
| **D15** | เคส UAT: สมาชิก B พยายามยกเลิกของ A แล้วถูกปฏิเสธ Tester บันทึกผลเป็น | **PASS: correct rejection is the expected result** | การปฏิเสธสิทธิ์ตามกฎที่คาดไว้ถือว่าผ่าน (L13) |
| **D16** | ข้อใดถูกต้องเกี่ยวกับ Technical debt | **It can be accepted deliberately if its future cost is tracked and repaid** | ยอมรับทางลัดชั่วคราวได้เมื่อยังทำงานตรง AC และมีเจ้าของ/แผนคืนหนี้ (L12–L13) |
