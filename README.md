# CPE334 — Software Engineering (Semester 1/2026)

Course materials, lab work, and exam preparation for CPE334 Software Engineering. This repository keeps course-facing materials together, while the individual TokTickIT application and team PocketLedger product each have a separate repository.

## Course materials

- [Lecture materials](lectures/): slides, examples, and study notes for the course.
- [Week 10 midterm and project guide](lectures/Week%2010/README.md): exam-topic map, project-launch material, and source-document notes.
- [Week 11 cloud deployment lecture](lectures/Week%2011/CPE334_Lecture11%20-%20Cloud%20Deployment%20and%20Delivery%20to%20Users.pdf): SDD, reviewed releases, Docker/GCP delivery, and smoke/persistence checks.
- [Week 12 — Software Quality](lectures/Week%2012/CPE334_Lecture12%20-%20Software%20Quality.pdf), [Week 13 — Metrics and Maintenance](lectures/Week%2013/CPE334_Lecture13%20-%20Metrics%20and%20Maintenance.pdf), and [Week 14 — Final Exam and Project Submission](lectures/Week%2014/CPE334_Lecture14%20-%20Final%20Exam%20and%20Project%20Submission.pdf).
- [Week 14 Final Exam Prep Problems](lectures/Week%2014/Final_Exam_Prep_Problems_Jogie.pdf) and [35-page final study notes](lectures/CPE334_SE_Final_StudyNotes.pdf).
- [Lab materials and reports](labs/): lab sheets, evidence, and submitted reports for Labs 1–4, followed by group labs.
- [Group Project preparation](project/README.md): team/theme, assessment handouts, Deliverables 1–2 and Final Delivery planning.
- [Lab 5 preparation and extracted starter kit](labs/Lab05/README.md): required checks, evidence plan, deployment/report templates and the original reference files.
- [Lab 6 cross-team UAT guide](labs/Lab06/README.md) and [Lab 7 maintenance guide](labs/Lab07/README.md): preparation and report guidance based on the detailed handouts.
- [PocketLedger team product](https://github.com/Palapluem/pocket-ledger): independent source/specifications/tests/delivery repository for Deliverables 1–2, Labs 5–7 and Final.
- [TokTickIT product repository](https://github.com/Palapluem/toktickit_cpe334): the application repository used for individual Labs 1–4. It is separate from this course-material repository and the team product.

## Midterm preparation

- [Two-page cheat sheet](preparation/cheat-sheet/README.md) — a compact Thai review of Lectures 1–7 and Practice Midterm. The PDF is prepared as a clean handout; source mapping, glossary, and review questions with answers are kept in the companion README.
- [Practice exam papers and sources](preparation/mock-exam/README.md) — midterm and final mock exams, solutions, scope notes and build instructions.
- [Bilingual midterm mock exam (25 pages; Thai instructions and bilingual scenarios)](preparation/mock-exam/midterm/output/pdf/CPE334_Midterm_Mock_TH_EN.pdf)
- [Thai solutions and marking guide: core edition (16 pages)](preparation/mock-exam/midterm/output/pdf/CPE334_Midterm_Mock_Solutions.pdf)
- [Thai solutions and marking guide: with supplementary answers (19 pages)](preparation/mock-exam/midterm/output/pdf/CPE334_Midterm_Mock_Solutions_With_Supplements.pdf)
- [Cheat sheet (PDF)](preparation/cheat-sheet/midterm/output/pdf/CPE334_Midterm_Cheat_Sheet.pdf)

The practice papers are student-created study materials, not actual or officially approved examinations, and do not predict the questions on the real exam. The cover reproduces institutional exam-form elements for practice; its publication checkbox and committee/signature fields are examples, not records of actual permission or approval. See the preparation READMEs for scope, sources, and build instructions.

## Final exam preparation

- [Two-page final cheat sheet (PDF)](preparation/cheat-sheet/final/output/pdf/CPE334_Final_Cheat_Sheet.pdf) — lecture review for Weeks 8–9 and 11–13 on the front, with worked practice from Week 14 on the back.
- [Final cheat sheet sources and topic map](preparation/cheat-sheet/final/README.md)
- [Bilingual final mock exam (25 A4 pages)](preparation/mock-exam/final/output/pdf/CPE334_Final_Mock_TH_EN.pdf)
- [Thai final mock-exam solutions (9 pages)](preparation/mock-exam/final/output/pdf/CPE334_Final_Mock_Solutions.pdf)
- [Claude-artifact transcript and detailed Thai solutions](preparation/mock-exam/final/claude-artifact-transfer/README.md)
- [Final exam practice sources and build notes](preparation/mock-exam/final/README.md)

## Repository layout

```text
lectures/                  Course slides, examples, and study notes
labs/                      Lab sheets, reports, evidence, and project workflow
project/                   Group-project handouts, preparation and reusable document templates
  pocket-ledger/           Local independent product checkout; ignored by the course Git repo
preparation/
  cheat-sheet/             Midterm and final cheat sheets, LaTeX sources and PDFs
  mock-exam/               Bilingual exam source, printable paper and Thai solutions
```

LaTeX source files and their printable PDFs are kept together in `preparation/`. Build intermediates and operating-system metadata are excluded. When revising course content, keep the source and its generated deliverable in sync, and verify the rendered PDF before replacing the published copy.

The group project and Labs 5–7 continue one team application. Their product repository is separate from this course-material repository and from the individual TokTickIT work. The Lab 5 starter kit is retained here as reference material; its nested workflows are templates, not this repository's active CI/deployment configuration.

PocketLedger lives locally at `project/pocket-ledger/` with its own Git root and remote. The course repository ignores the whole checkout; it is not a submodule. Read [AGENTS.md](AGENTS.md) and [the project index](project/README.md) before updating either repository.
