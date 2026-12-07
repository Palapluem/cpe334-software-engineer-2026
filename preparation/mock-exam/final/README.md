# CPE334 Final Practice Exam & Thai Solutions

[เปิดชุดฝึกปลายภาค (TH/EN · 25 หน้า)](output/pdf/CPE334_Final_Mock_TH_EN.pdf) · [เปิดเฉลยภาษาไทย (9 หน้า)](output/pdf/CPE334_Final_Mock_Solutions.pdf) · [โพยปลายภาค 2 หน้า](../../cheat-sheet/final/output/pdf/CPE334_Final_Cheat_Sheet.pdf)

สำเนาแนวของเพื่อน (Claude Artifact): [transcript ภาษา Markdown](claude-artifact-transfer/CPE334_Final_Mock_Claude_Artifact.md) · [เฉลยละเอียดภาษาไทย](claude-artifact-transfer/CPE334_Final_Mock_Claude_Artifact_Solutions.md) · [ฉบับ HTML เปิดได้ในเบราว์เซอร์](claude-artifact-transfer/CPE334_Final_Mock_Claude_Artifact.html)

เอกสารชุดนี้สร้างขึ้นเพื่อการฝึกทำข้อสอบปลายภาคแบบจับเวลา 3 ชั่วโมง ไม่ใช่ข้อสอบจริงหรือเอกสารที่ได้รับอนุมัติอย่างเป็นทางการ โดยออกแบบให้ใช้**บริบทและสถานการณ์แยกต่างหาก**จากทั้งตัวอย่างในเอกสารอาจารย์ (Lecture 14 / ชุดเตรียมสอบของ อ. Suthep) และชุด Mock ของเพื่อน (Claude Artifact) เพื่อให้มีโจทย์ฝึกทำ 3 ชุดที่ไม่ซ้ำกัน

## โครงสร้างคะแนนและแผนหน้า (`CPE334_Final_Mock_TH_EN.pdf`)

- **ส่วนที่ 1 (40 คะแนน — ยืนยันตาม [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) หน้า 3 ของ อ. Santawat):** ข้อย่อย 1.1 (5), 1.2 (10), 2.1 (10), 3.1 (5), 3.2 (5), 3.3 (5)
- **ส่วนที่ 2 และส่วนที่ 3 (60 คะแนน — จัดสัดส่วน 40 / 25 / 35 ให้สมดุลกับการสอนและปริมาณคำตอบ):** เอกสาร [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) หน้า 10–11 และเอกสาร [Final Exam Prep Problems](<../../../lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf>) ระบุหัวข้อของ อ. Piyanit และ อ. Suthep โดยไม่ได้พิมพ์สัดส่วนคะแนนกำกับไว้ จึงจัดคะแนนชุดฝึกตามโครงสร้าง **40 / 25 / 35** (ส่วนที่ 1 = 40, ส่วนที่ 2 = 25 [ข้อ 4 = 9, ข้อ 5 = 8, ข้อ 6 = 8], ส่วนที่ 3 = 35 [ข้อ 7 = 8, ข้อ 8 = 13, ข้อ 9 = 6, ข้อ 10 = 8] รวม 100 คะแนน) เพื่อให้สอดคล้องกับน้ำหนักเนื้อหา พื้นที่คำตอบ และเวลาสอบ 3 ชั่วโมง (**8 ธันวาคม 2569 · 09.00 - 12.00**)

| ส่วน / ข้อ | หน้า | โดเมน / เนื้อหาที่ฝึก | คะแนน |
| --- | --- | --- | --- |
| หน้าปก | 1 | หน้าปกภาษาไทยเสมือนจริงตามฟอร์มกลางภาค (8 ธ.ค. 2569 · 09.00 - 12.00) | — |
| ส่วนที่ 1 · 1.1–3.3 | 2–7 | Architectures (A–F), Proposals (Yes/No + เหตุผล), Scaling **UniTick** (ติ๊กหลายช่อง), Workflows, DevOps (A–E), Pipeline checks (K–R + ตัวลวง S, T) | **40** *(ยืนยัน)* |
| ส่วนที่ 2 · ข้อ 4 | 8–9 | **MakerQueue** — Testing Techniques: EP vs 2/3-value BVA (15–500 กรัม), Decision Table, State Transition Diagram, White-box Statement/Branch & Verification vs Validation | 9 *(ชุดฝึก)* |
| ส่วนที่ 2 · ข้อ 5 | 10–11 | **MakerQueue** — UX/Accessibility (2 ข้อ + ทางแก้), UI Consistency (4 แบบ), Security Trust Boundary + Negative Test, Stack Trace Exposure & Safe AI Debugging | 8 *(ชุดฝึก)* |
| ส่วนที่ 2 · ข้อ 6 | 12–13 | **MakerQueue** — Severity vs Priority, Defect/Debt/Unfinished + Refactoring/Tech Docs, Maintenance 4 แบบ, Release Readiness & Incident Response | 8 *(ชุดฝึก)* |
| ส่วนที่ 3 · ข้อ 7 | 14–16 | **ShuttleCLI** — Git: Before/After Fetch (pointers changed), `--ff-only`, 3-Way Merge (parents), Comment Conflict, Independent Cherry-pick & Safe Revert | 8 *(ชุดฝึก)* |
| ส่วนที่ 3 · ข้อ 8 | 17–22 | **ClinicSlot** — GCP Service Mapping (9 ข้อครบ), **Deployment & Production Architecture Diagrams**, CI/CD + Incident A/B (503), Independent UAT (4 เคส × $\ge 3$ ขั้นตอน), Triage + Defect `RED→GREEN`, TDD Rule Change & Regression | 13 *(ชุดฝึก)* |
| ส่วนที่ 3 · ข้อ 9 | 23–24 | **ClinicSlot** — Metrics Detective: CFR (pp vs \% + ขนาดตัวอย่าง), UAT breakdown, MTTR, วิจารณ์ข้อสรุป + สาเหตุและวิธีแก้ 2 หมวด และวัดผล Sprint 3 | 6 *(ชุดฝึก)* |
| ส่วนที่ 3 · ข้อ 10 | 24–25 | **ClinicSlot** — AI-Generated Code Review (`reserve_clinic_slot`) ตาราง FR-01..FR-05 (FR-02 ผ่าน, FR-01/03/04/05 ผิด), แก้โค้ด+ออกแบบเทสต์ 2 ข้อ และ PR + `sprint_3_staging` integration $\rightarrow$ `main` + post-deploy check | 8 *(ชุดฝึก)* |
| **รวม** | **25** | **3 ส่วน (1.1–3.3 และข้อ 4–10) ตรงกับเฉลย 9 หน้า** | **100** |

## แหล่งข้อมูลและการตรวจสอบความถูกต้อง

- **แหล่งหลัก:** [Lecture 8](<../../../lectures/Week 8/CPE334_Lecture08 - Software Architecture-Tech Stacks and Scale.pdf>), [Lecture 9](<../../../lectures/Week 9/CPE334_Lecture09 - Git workflows_containers_CI_CD.pdf>), [Lecture 11](<../../../lectures/Week 11/CPE334_Lecture11 - Cloud Deployment and Delivery to Users.pdf>), [Lecture 12](<../../../lectures/Week 12/CPE334_Lecture12 - Software Quality.pdf>), [Lecture 13](<../../../lectures/Week 13/CPE334_Lecture13 - Metrics and Maintenance.pdf>), [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) และ [Final Exam Prep Problems (Aj. Suthep)](<../../../lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf>)
- **แหล่งเทียบเคียงเพื่อเลี่ยงความซ้ำ:** [CPE334 Final Mock (Claude Artifact)](https://claude.ai/artifact/CXXxNQWjAgvjkVtgn83n4W) ที่ถอดเก็บไว้ใน `claude-artifact-transfer/` (ใช้โดเมน RegiQ, ShelfShare, GradeBook, ClubHub) ทำให้ผู้เรียนมีชุดฝึกแยกอิสระครบ 3 ชุด (ชุดทางการของอาจารย์, ชุด Claude Artifact ของเพื่อน และชุด **UniTick / MakerQueue / ShuttleCLI / ClinicSlot** ในโฟลเดอร์นี้)
- **การตรวจคำตอบก่อนเผยแพร่:** จำลองคำสั่ง Git **ShuttleCLI** ข้อ 7.1–7.5 ใน temporary Git repository จริงเพื่อตรวจ refs, `--ff-only` rejection, ลำดับ parent ของ merge commit (`E` เป็น first parent, `D` เป็น second parent), cherry-pick SHA ใหม่ และ revert; คำนวณตัวเลขข้อ 9.1 ซ้ำด้วย Python; ตรวจ zero warnings (`Overfull`, `Missing character`, `undefined references`), embedded fonts และเปิดตรวจภาพเรนเดอร์ของทุกส่วน

## ต้นฉบับและการสร้าง PDF ซ้ำ

- `exam.tex` + `cover.tex` + `part1-santawat.tex` + `part2-piyanit.tex` + `part3-suthep.tex` → `output/pdf/CPE334_Final_Mock_TH_EN.pdf`
- `solutions.tex` + `answers.tex` → `output/pdf/CPE334_Final_Mock_Solutions.pdf`
- `style.tex` ใช้ระยะขอบ/หัว-ท้ายกระดาษ ฟอนต์ `THSarabunNew` และโลโก้ KMUTT ร่วมกับโฟลเดอร์ `../midterm/`

สร้างใหม่จาก root ของ repository:

```sh
python3 preparation/mock-exam/final/build.py
```

ใช้ `--output-dir <temp-dir>` เพื่อสร้างไฟล์ทดสอบก่อนคัดลอกเข้า `output/pdf/`
