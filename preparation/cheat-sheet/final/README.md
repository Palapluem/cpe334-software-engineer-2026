# CPE334 Final Cheat Sheet

[เปิดโพยปลายภาค PDF สองหน้า](output/pdf/CPE334_Final_Cheat_Sheet.pdf) · [ต้นฉบับ LaTeX](cheat-sheet.tex) · [ชุดฝึกปลายภาค (TH/EN)](../../mock-exam/final/output/pdf/CPE334_Final_Mock_TH_EN.pdf) · [เฉลยชุดฝึก (ไทย)](../../mock-exam/final/output/pdf/CPE334_Final_Mock_Solutions.pdf)

ใช้กระดาษ A4 แนวตั้งหนึ่งแผ่น พิมพ์สองหน้าแบบกลับขอบยาว หน้าแรกสรุป Lecture 8–9 และ 11–13 หน้าหลังเป็น Practice Final โดยคงพิมพ์เขียว สี่คอลัมน์ต่อหน้า ฟอนต์ TH Sarabun New ขนาดตัวอักษร แถบสี เส้นแบ่ง และกรอบชื่อมุมล่างแบบเดียวกับ [โพยกลางภาค](../midterm/output/pdf/CPE334_Midterm_Cheat_Sheet.pdf)

## แหล่งเนื้อหาและการตรวจความครอบคลุม

เลขหน้าด้านล่างเป็นลำดับหน้า PDF เริ่มที่ 1 (เลขที่พิมพ์อยู่บนสไลด์อาจต่างกัน) โพยจัดตามสัปดาห์ในวิชา โดยหน้าเปิดของไฟล์ Week 13 พิมพ์ว่า “Lecture 12”

### ตารางเทียบความครอบคลุมก่อนและหลังปรับแก้

| กลุ่ม / แหล่งหลัก (หน้า PDF) | ตำแหน่งในโพยและชุดฝึก | สิ่งที่ตรวจพบและปรับแก้ในรอบนี้ |
| --- | --- | --- |
| **อ. Santawat (40 คะแนน)**<br>[Lecture 8](<../../../lectures/Week 8/CPE334_Lecture08 - Software Architecture-Tech Stacks and Scale.pdf>) pp. 4–133, [Lecture 9](<../../../lectures/Week 9/CPE334_Lecture09 - Git workflows_containers_CI_CD.pdf>) pp. 3–246, [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) pp. 3–9 | โพย หน้า 1 คอลัมน์ 1–2; หน้า 2 คอลัมน์ 1 (1.1–3.3); [Mock Exam](../../mock-exam/final/output/pdf/CPE334_Final_Mock_TH_EN.pdf) ส่วนที่ 1 (หน้า 2–7) | ตรวจครบคะแนนย่อย 5/10/10/5/5/5, ชุดอักษรซ้ำได้ (1.1 A–F, 3.2 A–E, 3.3 K/L/M/N/O/R + ตัวลวง S/T) และตารางติ๊กหลายช่องใน 2.1; เพิ่มเงื่อนไข “ไม่เหมาะเมื่อ” ของทุก architecture (รวม vendor lock-in, write bottleneck ≠ read replica/cache) และแก้บั๊กบรรทัดแรกเว้นว่างในตารางคำสั่ง Docker กับตารางทวนจุดตัดสิน |
| **อ. Piyanit (7 หัวข้อ Software Quality)**<br>[Lecture 12](<../../../lectures/Week 12/CPE334_Lecture12 - Software Quality.pdf>) pp. 7–64, [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) p. 10 | โพย หน้า 1 คอลัมน์ 3–4; หน้า 2 คอลัมน์ 4 (ShelfShare P1–P12); Mock Exam ส่วนที่ 2 ข้อ 4–6 (หน้า 8–12) | ขยายความต่าง EP (ตัวแทนต่อกลุ่ม) vs BVA (ก่อน/ที่/หลังขอบ), White-box Statement/Branch/MC/DC, Severity vs Priority 4 ช่อง, Defect vs Technical Debt vs Unfinished Requirement, Maintenance 4 แบบ (เพิ่มตัวอย่าง PHP2Shell), และ Rollback 3 แบบ (Full/Partial/Config); จัดระยะป้าย `cancel`/`return` ในผัง State |
| **อ. Suthep (Git, GCP, UAT, TDD, Metrics, Review)**<br>[Lecture 11](<../../../lectures/Week 11/CPE334_Lecture11 - Cloud Deployment and Delivery to Users.pdf>) pp. 6–46, [Lecture 13](<../../../lectures/Week 13/CPE334_Lecture13 - Metrics and Maintenance.pdf>) pp. 4–71, [Lecture 14](<../../../lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf>) p. 11, [Aj. Suthep Prep PDF](<../../../lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf>) pp. 1–23 | โพย หน้า 1 คอลัมน์ 3–4; หน้า 2 คอลัมน์ 2–4 (ExamScore, GradeBook, CampusEvents, ClubHub); Mock Exam ส่วนที่ 3 ข้อ 7–10 (หน้า 13–23) | แยกกราฟ Ex. 1, Ex. 2 และ GradeBook ชัดเจนไม่ยืมชื่อ commit ข้ามข้อ; เพิ่มลูกศรชี้ `G` ในกราฟ Ex. 2 และจัดผัง Runtime CampusEvents ไม่ให้ลูกศรชิดมุมกล่อง; แยกเกณฑ์ UAT $\ge 5$ เคส (เงื่อนไขโจทย์ Ex. 3.2.1) ออกจากขั้นต่ำ 4 หมวดของ Lab 6; เน้นความต่าง CFR ลดลงเป็น **จุดร้อยละ (pp)** เทียบกับ **เปอร์เซ็นต์จากค่าเดิม** (`25% → 10% = −15 pp` หรือลด `60%`) |

### บันทึกแหล่งเสริม (Claude Artifact) และหลักการให้น้ำหนักแหล่งข้อมูล

- **สถานะการตรวจลิงก์เสริม [CPE334 Final Mock บน Claude](https://claude.ai/artifact/CXXxNQWjAgvjkVtgn83n4W):** ทดลองเปิดผ่านเบราว์เซอร์ในเครื่องแล้วหน้าเว็บไม่เรนเดอร์เนื้อหา (`title` ว่าง / `ISOLATED_WORLD_UNAVAILABLE` คาดว่าติดชั้นป้องกันของ `claude.ai`) จึง**ไม่สามารถตรวจทั้ง 7 แท็บสดจากลิงก์ได้** ได้แก่ `Architecture`, `Scaling`, `Workflow & DevOps`, `Quality`, `Git`, `Deploy/UAT/Metrics/Review` และ `Theory Drill`
- **การให้น้ำหนักข้อมูล:** ขอบเขต รูปแบบคำตอบ ชุดตัวอักษร คะแนนส่วน อ. Santawat (40 คะแนน) และเงื่อนไขคำตอบทั้งหมดยึดจากไฟล์ Week 14 และสไลด์ Lecture 8–9, 11–13 ของอาจารย์เป็นหลัก ส่วนตัวอย่างโดเมนเสริมที่อยู่ในโพยเดิม (`GradeBook`, `ShelfShare`, `ClubHub`) ได้ทวนตรวจความถูกต้องของหลักการ ตัวเลข และเงื่อนไขเทียบกับเอกสารอาจารย์แล้ว

### บันทึกการปรับปรุงเลย์เอาต์และภาษาในรอบนี้

- แก้บั๊ก `\code`, `\b`, `\r`, `\g` ที่ไม่มี `\leavevmode` ซึ่งทำให้เซลล์ตารางที่ขึ้นต้นด้วยโค้ดสีน้ำเงินหล่นลงบรรทัดที่ 2 แล้วบรรทัดแรกเว้นว่าง (ตารางคำสั่ง Docker หน้า 1 คอลัมน์ 2 และตารางทวนจุดตัดสิน หน้า 2 คอลัมน์ 1)
- ปรับย่อหน้าและภาษาไทยให้เป็นธรรมชาติ อ่านสแกนได้เร็วใกล้เคียงโพยกลางภาค แทนการต่อย่อหน้าติดกันเป็นก้อนยาว และแก้ `~` หน้าตัวเลขที่ถูกแปลงเป็นช่องว่างใน LaTeX ให้เป็นคำว่า “ราว”
- แก้ TikZ diagrams (Scaling, Git Ex. 1/2, CampusEvents Deploy/Runtime, ShelfShare State) ให้จุดเข้าออกลูกศรและป้าย ref ชัดเจนไม่ซ้อนกัน โดยยังคงขนาดฟอนต์หลักและกรอบชื่อมุมล่างเดิม
- ปรับหัวข้อหน้าหลัง (`practice-1.tex`) ให้แสดงเฉพาะหัวข้อและรูปแบบโจทย์โดยไม่พิมพ์ตัวเลขคะแนนกำกับ เติมรายละเอียดสรุปจาก Lecture 8–13 (`Sequence arrows`, `Combining styles`, `Serverless → Container`, `Git parent 1/non-FF`, `etcd/WIF/Probes`, `EP 3 กลุ่ม`, `BVA`, `Checklist`, `HTTP status`, `LOC ≠ DORA`, `AI blindspot`) จนเต็มคอลัมน์สมดุลทั้ง 4 ช่องของหน้า 1

หมายเหตุ: มีเฉลยละเอียดของทั้ง 3 ชุดแยกไว้ครบแล้ว — ชุดอาจารย์ ([Jogie Prep](<../../../lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf>)), ชุด Claude Artifact ([เฉลย](../../mock-exam/final/claude-artifact-transfer/CPE334_Final_Mock_Claude_Artifact_Solutions.md)) และชุดจำลองสอบจริง ([เฉลย 9 หน้า](../../mock-exam/final/output/pdf/CPE334_Final_Mock_Solutions.pdf))

## สร้าง PDF ใหม่

เรียกจากโฟลเดอร์นี้ด้วย XeLaTeX ตัวฟอนต์ TH Sarabun New ใช้ชุดเดียวกับต้นฉบับ Mock Exam กลางภาค

```sh
final_sheet_build=$(mktemp -d)
xelatex -halt-on-error -interaction=nonstopmode -output-directory="$final_sheet_build" -jobname=CPE334_Final_Cheat_Sheet cheat-sheet.tex
xelatex -halt-on-error -interaction=nonstopmode -output-directory="$final_sheet_build" -jobname=CPE334_Final_Cheat_Sheet cheat-sheet.tex
```

ตรวจว่าไฟล์ในโฟลเดอร์ build เป็น A4 สองหน้า ไม่มี warning คอลัมน์เกินงบหรือ overfull box และกรอบชื่อไม่ชนเนื้อหา แล้วคัดลอก PDF ไปยัง `output/pdf/`
