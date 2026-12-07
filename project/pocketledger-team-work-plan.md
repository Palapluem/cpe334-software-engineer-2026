# PocketLedger: team work plan for PD1, PD2, Labs 5–7 and Final Delivery

**Team:** Wisit Suwannao (Palapluem) · Natthawat Primsirikunawut (N0TAW00D) · **LEB2 group:** 2-Nor · **Product:** PocketLedger, Theme 7: Personal Money and Expense Logging System

**Status checked:** 7 December 2026

This is the shared work plan for the same product, team and product repository across Project Deliverables 1–2, Labs 5–7 and Final Delivery. Use each assessment's official handout as the authority for its rubric and submission requirements. This file maps the dependencies, current status, team work and source paths.

## Schedule and dependency map

These assessments share one product and repository, but they are not consecutive blocks. Lab 5/6, PD2 and Lab 7 all reached their recorded deadlines by 29 November; only Final Delivery remains ahead, due 13 December. The shared timeline below records the verified results and open Final Delivery work. The spec-sheet announcement removed Instructor/TA approval for the Lab 7 change request; the team still needs agreement on a substantive, non-trivial change and peer review of the revised contract/STS before implementation.

**Schedule update reported by the student on 26 November 2026:** Lab 6 has been moved to 29 November, the same date as Lab 7 and PD2. The PD2 and Lab 7 handouts already state 29 November; the Lab 6 PDF still shows its original date of 22 November. Use the later LEB2/instructor notice to confirm the revised Lab 6 cutoff and retain that notice.

**Current state checked 7 December:** Product `main` is `48ff93b` after PR #73; `sprint-2-staging` is `fc67461` after PR #77. The latest recorded health check (3 December) matches `48ff93b` on Cloud Run revision `pocket-ledger-00008-cvx`. PR #77's Final Delivery UAT pack records no independent case as PASS. Issue #76 remains open; its requested 5 December decisions for F-06 monthly reporting, F-02 remaining scope and D1 are not recorded. D-05 Origin/CSRF is already deferred. Lab 6 partner acceptance for release `37593da` is recorded in PR #51; Lab 7 D-08 was released to `main` as `825e7fe` via PR #55; PD2's integrated candidate is `48ff93b`. Course PDFs are present for PD1, Lab 5, Lab 7 and PD2; the Lab 6 report source is in Google Docs. Repository contents do not verify LEB2 receipts.

| When / checkpoint | Workstream | Dependency and exit condition |
|---|---|---|
| Deadline passed; cutoff in handout 8 Nov | **Project Deliverable 1** | Accepted Sprint 1 release: `265c995`. The 58-page PDF is in the course repo; an LEB2 receipt is not verifiable here. |
| Deadline passed; student-reported revision to 22 Nov | **Lab 5: Docker, PR CI and GCP deployment** | The 24-page report and C-01–C-06 results are in the course repo/guide. The assessed deployment was `37593da` on `pocket-ledger-00004-hxk`; the report documents C-04/C-05 runs. An LEB2 receipt is not verifiable here. |
| Deadline passed; student-reported revision to 29 Nov | **Lab 6 UAT** | PR #51 records the partner's Accepted decision for `37593da`. Use the actual Lab 6 report in Google Docs for both team roles and any documented limitations; no LEB2 receipt is verified in Git. |
| Deadline passed; cutoff 29 Nov, 23:59 | **Project Deliverable 2** | The 81-page report records the integrated candidate `48ff93b`, PR #73 and the 29 November deployment. No LEB2 receipt is verified in Git. |
| Deadline passed; cutoff 29 Nov, 23:59 | **Lab 7 maintenance** | The 13-page report records D-08, released as `825e7fe` through PR #55, plus the later PD2 candidate and version-specific checks. The official handout and report are in `labs/Lab07/`; no LEB2 receipt is verified in Git. |
| Due 13 Dec, 23:59 | **Final Delivery** | Close the documented scope decisions, complete independent UAT and retests, run final regression on one identified release, then align report, deployed revision and video. The current UAT pack is instructions, not acceptance evidence. |

**Historical work sequence (26–29 November; superseded):**

| Window | Do this | Exit check |
|---|---|---|
| **26–29 Nov: PD2** | Prioritize Sprint 2 completion and reviewed integration; in parallel, define all remaining Sprint 3 contracts and implement/test at least one meaningful workflow. Reconcile SRS, feature inventory, System SDS and traceability; assemble a candidate and report from actual runs. | The `main` candidate is deployed and version-identifiable; Sprint 2 completion and required Sprint 3 progress are evidenced; gaps and remaining work through 13 Dec are explicit. |
| **26–29 Nov: Lab 6 UAT** | Continue the partner's independent execution, triage real findings, and complete fixes/retests through the existing reviewed delivery flow where required. | The independent UAT team records the decision for an exact release; unresolved or blocked cases remain disclosed. |
| **26–29 Nov: Lab 7 preparation and gated implementation** | Both students select and agree on a substantive change to existing Sprint 1 behavior; prepare the impact map and revised contract/STS, then obtain teammate review in parallel with PD2. Instructor/TA approval is not required under the later announcement. | If team agreement, the identified baseline or peer review is pending, report it as pending; do not substitute an unfinished feature or claim a release that did not occur. |
| **30 Nov–13 Dec: Final Delivery** | Finish all remaining approved Sprint 3 behavior; resolve critical defects and UAT retests; update whole-product documents/traceability; run final regression, release and deployment checks on the same version; prepare the report and deployed-product video. Ask the instructor which video limit controls because the handout conflicts between 10 and 4 minutes. | Final report, complete scope, final `main` commit, deployed revision and video refer to the same release. |

Lab 7 and PD2 were separate assessments with overlapping work. D-08 was implemented and released before the PD2 candidate; each report identifies its own version and evidence. For Final Delivery, carry forward the approved feature scope and distinguish author-run checks from independent UAT. Keep one product identity and release history; do not create extra PRs just to mirror report sections.

**Scope and PR guardrail for Final Delivery:** do not reopen settled choices or create status-only/cosmetic PRs. Product PRs #29 and #43 and the Lab 5 failing-check demonstration are historical completed work; do not reopen or repeat them. For the remaining release, open a product PR only for an approved Final Delivery requirement, a verified defect, or a team-agreed scope decision that requires code. Batch report edits after evidence is collected and keep the final report tied to the assessed release.

## Apply Lectures 1–13 to PocketLedger

Use the lectures as one connected engineering method, not as a reason to add tools or architecture beyond the handouts. Lectures 11–13 now guide Final Delivery's exact-version deployment, independent acceptance, regression, metrics and release-readiness decisions.

| Lecture | Course concept | Apply it here |
|---|---|---|
| [1 — Introduction](../lectures/Week%201/CPE334_Lecture01%20Introduction.pdf) | SDLC, vertical slices, definition of done, operations/maintenance | Keep each work item traceable from need → design → implementation → verification → release. Close a feature only when its tested behavior and evidence exist. |
| [2 — Requirement Engineering](../lectures/Week%202/CPE334_Lecture02%20Requirement%20Engineering.pdf) | Stakeholders, scope, functional/business/non-functional requirements, change control | Keep stable requirement IDs and explicit boundaries. For Lab 7, explain why the requirement changed and capture the authorized old/new rule. |
| [3 — Specifications, SDD, Testing, TDD](../lectures/Week%203/CPE334_Lecture03%20Specifications,%20SDD,%20Testing,%20TDD.pdf) | Testable contracts, AC/STS, red-green | Revise the relevant contract and tests before implementation; prove the new behavior fails on actual old code and the same test passes afterward. |
| [4 — UML, SDS Features, STS Features](../lectures/Week%204/CPE334_Lecture04%20UML,%20SDS%20Features,%20STS%20Features.pdf) | Responsibilities, interfaces, data and test design | Trace the change across the affected feature, System SDS, UI/API/data, roles, AC and STS; justify unaffected areas. |
| [5 — Security in SE](../lectures/Week%205/CPE334_Lecture05%20-%20Security%20in%20SE.pdf) | Threat boundaries, authorization and privacy | Recheck backend ownership and role enforcement for affected paths. The UI is not the security boundary; preserve user isolation and Administrator denial of finance data. |
| [6 — Project Management](../lectures/Week%206/CPE334_Lecture06%20-%20Project%20Management.pdf) | Scope, dependencies, risk, estimates and ownership | Use the deadline map above, assign a bounded owner and independent reviewer, expose blockers early, and avoid reopening settled choices under deadline pressure. |
| [7 — Project Execution](../lectures/Week%207/CPE334_Lecture07%20-%20Project%20Execution.pdf) | Issue/branch/PR execution and team coordination | Keep the issue → contract/test → implementation → review → integration sequence visible. Both students must understand and review the release, not only their assigned section. |
| [8 — Architecture, Tech Stacks and Scale](../lectures/Week%208/CPE334_Lecture08%20-%20Software%20Architecture-Tech%20Stacks%20and%20Scale.pdf) | Fit-for-purpose architecture and trade-offs | Make the smallest coherent change in the existing PocketLedger architecture. Do not add a new service, stack or scaling mechanism for this lab unless a requirement demands it. |
| [9 — Git Workflows, Containers, CI/CD](../lectures/Week%209/CPE334_Lecture09%20-%20Git%20workflows_containers_CI_CD.pdf) | Clean history, branches, container build, automated checks and release | Preserve ordered contract/test/implementation commits, use existing staging/release workflow, tie CI to the tested SHA, and trace commit → image digest → Cloud Run revision. |
| [10 — Midterm / Group Work Project](../lectures/Week%2010/CPE334_Lecture10%20-%20Midterm%20Exam%20Prep_Group%20Work%20Project.pdf) | Team deliverables and integrated project checkpoints | Keep Labs 5–7, PD2 and Final on the same team/product/repository while making each report self-contained and aligned to its own rubric. |
| [11 — Cloud Deployment and Delivery to Users](../lectures/Week%2011/CPE334_Lecture11%20-%20Cloud%20Deployment%20and%20Delivery%20to%20Users.pdf) | Cloud Run/Cloud SQL, IAM, CI vs CD, artifact provenance, smoke checks and rollback | Keep the app stateless and data persistent in Cloud SQL; separate GitHub deployment identity from runtime identity; record the actual artifact/revision. A workflow smoke check proves service health, not full UAT. Plan schema compatibility before deployment because app rollback does not automatically reverse database migrations. |
| [12 — Software Quality](../lectures/Week%2012/CPE334_Lecture12%20-%20Software%20Quality.pdf) | Verification/validation, risk-based tests, boundaries, defect triage, security, usability and maintenance | Select regression tests from impact and risk; include boundaries, invalid cases, role/ownership and persistence. Distinguish Lab 6 corrective maintenance from Lab 7 requirement-driven change; record failed/skipped tests and retest actual defects. |
| [13 — Metrics and Maintenance](../lectures/Week%2013/CPE334_Lecture13%20-%20Metrics%20and%20Maintenance.pdf) | Five objective metrics, evidence windows, AI evaluation/responsibility and release readiness | Use one stated snapshot/window and real repo/run data; embed sources for at least two metrics; keep interpretation ≤100 words and action-owned. A human checks AI-assisted work against the approved contract and executable evidence; an agent's confidence or self-evaluation does not establish correctness. State readiness only for maintained Sprint 1 scope, then carry remaining required work to Final. |

Lectures 11–13 are the operating rules for Final Delivery: deploy the exact reviewed version, validate it with risk-based UAT, and use dated evidence to decide what is ready. Metrics and green CI are inputs to a human release decision, not substitutes for it. Lecture 14 is now available in `lectures/Week 14/`; its exam-preparation material is maintained separately under `preparation/` and does not change the product requirements.

## Historical status snapshot: 17 November 2026

### Product repository

Repository: [Palapluem/pocket-ledger](https://github.com/Palapluem/pocket-ledger)

| Item | Verified status on 17 November 2026 |
|---|---|
| `main` | `bbf7c4a` — accepted reviewed Sprint 1 release; tree matches tested staging head `922adfc`. |
| `sprint-1-staging` | `922adfc` — current integrated candidate; PR #27 is the latest merge. |
| PR #18 | Merged into staging at `8cefcaf`; identity/administration UI and browser identity journey. |
| PR #19 | Merged into staging at `a77d324`; Lab 5 container/deployment pipeline. The later deployment was verified by run `43911059895` on accepted `main` `bbf7c4a`. |
| PRs #22 and #23 | Merged into staging at `7d8be8e` and `6048593`; F-05/F-06 and shared financial schema. |
| PR #25 | Merged into staging at `53c20ff` after N0TAW00D approved head `420c6bd`; F-03/F-04. CI #59 passed on the PR head (125 server tests / 518 assertions, 11 browser E2E, type checks, Biome, web build and Docker image build). Issue #20 is closed; Issue and PR cards are Done. |
| PR #27 | Docs-only reconciliation merged into staging at `922adfc`; N0TAW00D approved head `13b90a2`, and CI #62 passed. Issue #26 is closed and its Project card is Done. |
| PR #28 | Single release PR from `sprint-1-staging` to `main`; merged by N0TAW00D at `bbf7c4a`. CI #64 passed on tested head `922adfc`; main CI run `43911059795` passed on the merge commit. The release tree matches the tested head. |
| PR #24 | Open docs-only D-05 Origin/CSRF proposal. The policy remains deferred; it is separate from PR #25 and is not a PD1 feature blocker. |
| Open Issues / PRs | Issues #2 (team metadata/runtime/authentication) and #17 (Lab 5) remain open. PR #24 is the separate D-05 Origin/CSRF docs proposal; PR #29 is separate Lab 5 documentation against staging and is not a PD1 blocker. Issues #20, #21 and #26 are closed; completed Project cards #26 and #28 are Done. |
| Application source and tests | F-01/F-02, F-03/F-04 and F-05/F-06 are in accepted `main` at `bbf7c4a`. Main CI run `43911059795` passed on that commit. TEST-27's recorded manual result is from `53c20ff`; keep its original tested SHA in the report. |
| Decisions | D-01–D-07 were accepted by both students through PR #15 at `98afb3b`. PR #27 reconciled the staging evidence; Issue #26 is complete. |

PD1's accepted product release is `main` at `bbf7c4a`; its tree matches the PR #28 head tested by CI #64, and main CI run `43911059795` passed. The self-contained report PDF is prepared at `project/Project Deliverable 1/report_project_deliverable_1_pocket-ledger.pdf` (58 A4 pages; SHA-256 `fb117088cb5db5660f35610e299e3754845158f958f4bd969a2d3b75bf144467`). It was printed from the Project Deliverable 1 tab on 17 November 2026 at 02:01 (+07); its A–F page map and Part F evidence are filled in. The PDF's LMS upload receipt and any deadline extension are not verified; the handout deadline was 8 November 2026, 23:59. Separately, Lab 5 deploy run `43911059895` has now deployed `main` `bbf7c4a`; this deployment is not needed to establish PD1 completion. PR #29 is separate Lab 5 documentation and does not block PD1.

### Google Docs tabs

The four report links are tabs in one Google Doc:

| Assessment | Tab |
|---|---|
| PD1 | [Project Deliverable 1](https://docs.google.com/document/d/1LvDrVanne23Pgj6LH7AoiacwpgOu-sGl7Hyr6pycZCo/edit?tab=t.241qhfcdhce3) |
| Lab 5 | [Lab 5](https://docs.google.com/document/d/1LvDrVanne23Pgj6LH7AoiacwpgOu-sGl7Hyr6pycZCo/edit?tab=t.s9umabyrevqi) |
| Lab 6 | [Lab 6](https://docs.google.com/document/d/14TrMKq9JJyxGIvxZAyTehJEF9BwBkF4oGrN9Y05kXA0/edit?tab=t.uhs47dish96h) |
| Lab 7 | [Lab 7](https://docs.google.com/document/d/1uCim_YKnvSYcuHqFucfsFPI5ZRQQ-nURf_jKsS9OpEk/edit?tab=t.bkrijj5hg344) |
| PD2 | [Project Deliverable 2](https://docs.google.com/document/d/1uCim_YKnvSYcuHqFucfsFPI5ZRQQ-nURf_jKsS9OpEk/edit?tab=t.amnwb9uwd0u0) |

The links above point to the report sources the student provided for these assessments. The 10 November comparison that found placeholder tabs is historical and no longer describes the current Lab 6/7/PD2 working documents. Use each assessment's actual report and versioned evidence; verify any LEB2 receipt separately.

## Deadlines and deadline confirmation

| Assessment | Date in the available handout/schedule | Status checked 7 December 2026 |
|---|---|---|
| PD1 | Handout: 8 November 2026, 23:59; later student-reported cutoff: 15 November, 23:30 | Deadline passed; 58-page PDF is in repo; LEB2 receipt not verified here. |
| Lab 5 | Handout: 15 November 2026, 23:59; later student-reported cutoff: 22 November | Deadline passed; report and C-01–C-06 results recorded; LEB2 receipt not verified here. |
| Lab 6 | Handout: 22 November 2026; later student-reported cutoff: 29 November | Deadline passed; partner acceptance is in PR #51; report/receipt must be checked in the current Google Doc/LEB2. |
| Lab 7 | Detailed handout: 29 November 2026, 23:59 Thailand time | Deadline passed; D-08 release and 13-page report are in the course repo; receipt not verified here. |
| PD2 | Handout: 29 November 2026, 23:59 | Deadline passed; report records candidate `48ff93b`; receipt not verified here. |
| Final Delivery | 13 December 2026, 23:59 in the handout | Current assessment; final release, independent UAT result, report and demonstration remain to be completed/verified. |

These are historical deadlines; no LEB2 receipt is encoded in the course repository. The PD1 and Lab 5 release/CI evidence below is preserved for the assessed versions; current Final Delivery work must use `48ff93b` or a later reviewed release and must not reuse old status as proof of final readiness.

## Team ownership and product workflow

Both students must participate in requirements, design, testing, implementation, AI-agent supervision, review and release. Assign bounded work and rotate implementer/reviewer responsibilities. Equal commit counts are not required. A member must be able to explain the feature and its tests, not just the report section they prepared.

### Accepted Sprint 1 baseline and change control

The team accepted decisions D-01–D-07 through PR #15. The immutable Sprint 1 baseline remains `265c995`; subsequent Lab 5/Lab 7 and Sprint 2 work advanced product `main` to `48ff93b` (checked 7 December). The reports identify the release relevant to each assessment. Use the current decision register and contracts for Final Delivery; do not treat the old Sprint 1 baseline as the current candidate.

For future work, use the current decision register and contracts as the baseline. Do not reopen Issues #1–#3 or silently adopt an old proposal merely to restate an accepted decision. Record a new proposal and obtain team/instructor agreement when a later change would affect scope, balances, privacy, dates or verification.

### Bounded Issues, branches and review

After agreeing the scope, create or take one bounded feature Issue per implementation slice. A possible split to discuss is identity/access and financial transaction/persistence; it is only a proposal until both students approve the boundaries.

For each Issue, record feature/requirement/AC IDs, owner, expected behavior, tests and completion evidence. Branch from the current sprint's staging base (currently `sprint-2-staging`), implement against the versioned contract and open one PR back to staging. The other student checks the contract, behavior, assertions, diff and actual test results, gives a substantive review and merges after approval. Swap roles on the next Issue.

Board flow: `Backlog → Specified → Started → PR Review → Fixing → Done`. A card reaches Done only when its AC are met. Staging integration is followed by one reviewed release PR to `main`; a Done card is not a release or deployment record. Do not create a PR just to record that another PR merged.

## Project Deliverable 1 — establish and release Sprint 1

**Deadline:** the handout says 8 November 2026, 23:59; a later cutoff of 15 November 2026, 23:30 was reported by the student and has passed. No extension or LMS receipt is verified · **Score:** 80 points (8%).

**Official source:** [PD1 handout](Project%20Deliverable%201/project_deliverable_1_v1.pdf), [final report status](Project%20Deliverable%201/README.md), [report map](Project%20Deliverable%201/report-outline.md), and [feature-contract template](Project%20Deliverable%201/feature-contract-template.md).

PD1 covers whole-product planning in Parts A–D and Sprint 1 specification/implementation in Parts E–F. By the checkpoint, release a useful working Sprint 1 increment on `main`. Docker, completed CI/CD and GCP deployment are Lab 5 work, not PD1 requirements.

| Part | Points | Complete this | Canonical product paths |
|---|---:|---|---|
| A. SRS and product scope | 10 | Stakeholder problem, actors, scope/exclusions, stable FR/BR/NFR IDs, measurable NFR targets/checks, assumptions and decisions. | `docs/srs.md`, `docs/decisions.md` |
| B. Feature inventory and traceability | 10 | Map baseline requirements to features/responsibilities, sprint allocation and verification; disclose uncovered requirements and approved changes. | `docs/features.md`, `docs/traceability.md`, `docs/sprints/plan.md` |
| C. System-Level SDS | 15 | Architecture and component roles; data/entities/constraints/ownership; main UI/API conventions; permission matrix; authentication/session/logout; configuration and deployment design. | `docs/system-sds.md` |
| D. Three-sprint plan | 5 | Each sprint's goal, feature IDs, dependencies and completion outcome; all baseline scope allocated. | `docs/sprints/plan.md` |
| E. Sprint 1 contracts | 20 | Every Sprint 1 feature has design, applicable UI/API/data details, validations/permissions, stable AC, STS and DoD before implementation; preserve justified revisions and test-design history. | `docs/sprints/sprint-1/contract.md`, `docs/sprints/sprint-1/tests.md`, feature contract files |
| F. Working increment and verification | 20 | Complete UI→API→database journey and retrieval; real login/logout/current identity; at least two roles; meaningful rule rejection; persistence/access tests; reviewed integration/release and contribution evidence. | Application source/tests/migrations, README, Issues/PRs and release record |

### PD1 build order

1. Resolve the decisions that affect Sprint 1 and update the decision register only after both students agree.
2. Select bounded features from the baseline and finish their contract, AC and STS before writing implementation.
3. Implement one vertical slice at a time. Include domain rules in the backend; do not rely on a hidden UI button for access control.
4. Test normal, invalid/boundary and forbidden-access cases, including persistence through the database. Run build/tests on the candidate release and record actual counts, failures/skips and commit.
5. Merge feature PRs into staging after peer review. Run integration/acceptance checks and merge a peer-reviewed release PR to `main`.
6. Assemble the PD1 PDF from actual evidence. It is self-contained: Parts A–F, page navigation, selected demos, actual build/test output and commit, AC-to-test results, two short test excerpts, meaningful red/green history, two completed Issue/PR samples, both contributions, truthful AI-use and limitations. A link to the repo does not replace the required PDF content.

**PD1 release gate:** the submitted commit on `main` must run the whole documented domain journey and retrieve persisted data. It must include authentication, backend permissions, meaningful business validation and relevant automated tests. Seeded accounts are sufficient; self-registration, password recovery and advanced administration are not required at this checkpoint.

## Lab 5 — make the accepted Sprint 1 release reproducible and deploy it

**Due:** original handout date 15 November 2026, 23:59; revised date reported by the student 22 November 2026. Confirm the exact revised cutoff in LEB2 · **Score:** 100 lab points (5%).

**Official sources:** [Lab 5 handout](../labs/Lab05/01_SE_Lab_5_updated.pdf), [Student Guide V1.1](../labs/Lab05/03_Student-Guide-GCP-Deployment-and%20CI%20CD-V1_1.pdf), [deployment template](../labs/Lab05/deployment-template.md), and `../labs/Lab05/toktickit-lab5-starter/` as a reference only.

Start the assessed deployment from the accepted PD1 Sprint 1 release. Keep the same product, repository, GCP project and pipeline for later labs. Do not copy TokTickIT application source into PocketLedger.

### Where the work runs — keep these stages distinct

“CI/CD on GCP” does **not** mean that development, every test, the CI runner and the application must all run on a GCP virtual machine. The handouts separate local development, pull-request checks and deployment:

| Stage | Where it runs | What the requirement means |
|---|---|---|
| PD1 development and verification | On the team's computers | Build and test the Sprint 1 candidate locally; record the results against its release commit. PD1 explicitly says completed Docker, CI/CD and GCP deployment are Lab 5 work. |
| Docker readiness | Docker on a developer machine or another suitable build environment | Keep the Docker files in the product repo and prove a clean-clone build. The Student Guide recommends running the container locally before cloud deployment; it does not require a development VM. |
| CI for pull requests | A GitHub Actions runner, or an equivalent CI service | Run the required build and automated tests for relevant PRs. The required check must block a failing merge. GitHub Actions is the guide's reference; the runner does not have to be a VM in GCP. |
| CD and live application | The deployment workflow sends the accepted release to GCP; the app runs on the selected GCP service | After the reviewed release reaches `main`, deploy it repeatably and identify the running commit. The recommended stack uses Cloud Run for the app, Cloud SQL for PostgreSQL for persistent data, Artifact Registry for images, Secret Manager for runtime secrets and GitHub Actions for CI/CD. |
| Initial cloud setup | GCP Console or the documented setup commands (the guide's first-deploy example uses Cloud Shell) | Create and configure the actual GCP resources safely. Track manual setup changes in Issues and record the real project, region and resource names. |

The handout requires the outcomes above, not Compute Engine or a GCP-hosted runner. Cloud Build, a self-hosted runner and a VM are possible alternatives only if the team chooses and documents them; they are not extra requirements. Follow the Lab 5 handout if a guide or starter-kit detail conflicts with it.

**Historical Lab 5 checkpoint (17 November 2026):** `main` was at `bbf7c4a` and `sprint-1-staging` at `922adfc`; the two commits had identical trees. PR #18 merged at `8cefcaf`, PR #19 at `a77d324`, PR #22 at `7d8be8e`, PR #23 at `6048593`, PR #25 at `53c20ff`, and docs-only PR #27 at `922adfc`. CI #59 passed on #25 head `420c6bd`; CI #62 passed on #27 head `13b90a2`; CI #64 passed on tested release head `922adfc`; main CI run `43911059795` passed on merge commit `bbf7c4a`. PR #24's D-05 proposal was later closed unmerged; Origin/CSRF remains deferred. PR #29 and PR #43 have since been completed. Deployment run `43911059895` succeeded and served image digest `sha256:83a5c319aa4259b8a75521fce5af17a07c2dba195ee0d54f1aae41ca355851a6` as revision `pocket-ledger-00001-dnf`. The Lab 5 report now records C-01–C-06 against their respective versions; this initial release is historical and does not establish Final Delivery readiness.

| Requirements | Work and evidence |
|---|---|
| R-01–R-02 | Docker clean-clone build/run; all settings from environment; `.env.example` documents placeholders; no secret in Git, image, logs, screenshots or PDF. |
| R-03–R-04 | Public GCP URL works through UI/API/database; durable data survives both application restart and redeploy. |
| R-05–R-06 | Relevant PRs run meaningful build/tests; a required check blocks a failing merge; show a temporary failing PR and leave it unmerged. |
| R-07–R-08 | Reviewed change goes through CI and `main`, then deploys repeatably; identify the commit/tag and running revision; document the release procedure. |
| R-09–R-12 | Issues/board, feature/fix branch, reviewed staging PR and reviewed release PR; `lab5` labels; preserved history; both students' contributions; public repository and no committed secrets. |

Record the required checks against their tested versions: **C-01** passing normal PR CI; **C-02** failing temporary PR blocked; **C-03** clean-clone build/run; **C-04** public live workflow; **C-05** data after restart and redeploy; **C-06** reviewed staging-to-main release, deployment and served revision matching its commit.

Product repo paths: `Dockerfile`, `.dockerignore`, `.env.example`, `.github/workflows/`, and `docs/labs/lab-05/deployment.md`. `deployment.md` must describe the real stack, every environment variable and its source, commands, GCP project/region/resources, and repeatable release steps. Submit one concise evidence-index PDF to LEB2, named `lab5_sec<section>_<group name>.pdf`, using Answer Parts 0–4. Link to artifacts/runs and add screenshots only where a link cannot establish a fact. The failing proof PR must not be merged.

Set an alerts-only budget before creating GCP resources. Never commit a password, key or connection string. Do not pay prepayment or click Upgrade in the prescribed Free Trial flow. Review billing, IAM and database changes with the student/TA; an agent must not make those changes on its own.

## Lab 6 — cross-team UAT and defect management

**Handout due date:** 22 November 2026, 23:59 · **Student-reported revised date:** 29 November 2026, 23:59 Asia/Bangkok; confirm in LEB2 · **Score:** 100 lab points (5%).

**Official source:** [Lab 6 UAT handout](../labs/Lab06/Lab_6_Sprint_1_UAT.pdf), [preparation guide](../labs/Lab06/README.md), and [report outline](../labs/Lab06/report-outline.md).

Each two-person team performs both roles. As **Product Team**, it prepares executable Sprint 1 cases, safe test accounts, a deployed release/version and instructions, reviews received findings, fixes release-blocking defects and provides corrected releases. As **UAT Team**, it independently executes another team's cases, records actual outcomes/findings, retests fixes and makes the independent acceptance decision. For this team, PR #51 records Pockit's acceptance of PocketLedger release `37593da` on 27 November. The current Lab 6 report source is the [Google Docs Lab 6 tab](https://docs.google.com/document/d/14TrMKq9JJyxGIvxZAyTehJEF9BwBkF4oGrN9Y05kXA0/edit?tab=t.uhs47dish96h); use its actual execution record for the other team's product and both team roles.

| Lab 6 part | Points | Required work |
|---|---:|---|
| A. UAT preparation and handoff | 20 | Executable Sprint 1 cases tied to requirements/AC; tested scope/version, setup, safe accounts and partner instructions. |
| B. Independent execution | 25 | Execute the other team's cases; record tester, date, release, input, expected and actual result, PASS/FAIL/BLOCKED and selected evidence. |
| C. Defect reporting and triage | 20 | Record every real finding; link reproduction, impact/severity and requirement; classify received findings with rationale and owner/status. |
| D. Resolution and independent retest | 35 | Fix/retest release-blocking defects through regression test, reviewed PR/CI/deploy and independent partner retest; state the final acceptance decision and version. |

Prepare at least four cases: normal finance journey with explicit expected balances; rule/boundary rejection with no partial state change; forbidden ownership/role access including cross-user records and Administrator denial of financial records; and state/history/persistence. Four is a minimum, not a complete coverage target. Add cases for the implemented Sprint 1 AC. Use synthetic data; send credentials privately and never include them in the report.

If no legitimate defect occurs, do not invent one or break the assessed release. The team decided not to run a separate controlled exercise after the partner UAT accepted release `37593da` (PR #51); record only real execution and correction evidence, and do not claim an exercise occurred. This is the team's disposition, not a change to the handout. Only the independent UAT Team can accept the tested Sprint 1 release. The one-team PDF must include the assigned cases, actual execution, all finding dispositions, correction evidence where applicable, review/CI/deployment, independent retest, contributions and limitations.

Product path: `docs/labs/lab-06/uat.md` is a product-side UAT artifact; distinguish its instructions from actual execution results. The course repo contains the handout, guide and outline; the report is maintained in the linked Google Docs tab. Do not infer a LEB2 receipt from the product PR or a local PDF.

## Lab 7 — team-agreed change to implemented Sprint 1 behavior

**Due:** 29 November 2026, 23:59 Thailand time · **100 lab points (5%)**. The detailed official handout is [`labs/Lab07/Lab_7_Sprint_1_Maintenance.pdf`](../labs/Lab07/Lab_7_Sprint_1_Maintenance.pdf). The current preparation guide and report outline are [`labs/Lab07/README.md`](../labs/Lab07/README.md) and [`labs/Lab07/report-outline.md`](../labs/Lab07/report-outline.md).

Lab 7 changes a rule that was already correctly implemented in Sprint 1 because a requirement changed. It is not Lab 6's correction of behavior that violates the existing requirement, and it is not completion of an unimplemented Sprint 2/3 feature. Use the accepted Sprint 1 release from Lab 6 as the reference, but identify the actual pre-change commit/deployed version and any intervening later-sprint changes. The handout allows work in the evolving repository and does not require a separate Sprint-1-only branch.

| Part | Points | Required evidence |
|---|---:|---|
| A. Change impact and updated contract | 25 | Team-agreed substantive change request; baseline and pre-change versions; requirement/feature/SDS/AC/STS/code impact; revised specification and tests reviewed by the teammate before code. |
| B. Implementation and regression-safe delivery | 50 | New behavior fails on actual old implementation; same test passes after change; relevant existing regression; substantive review, CI/staging, reviewed main release, GCP deployment and selected changed/preserved-behavior checks. |
| C. Objective engineering metrics | 15 | Five dated metrics with definition, scope, snapshot/window, value and inspectable source; at least two values reconcilable from compact source evidence; one action-focused interpretation of at most 100 words. |
| D. Release readiness and retrospective | 10 | READY/NOT READY for maintained Sprint 1 scope, defects/tests/debt/config/docs/deployment status, owners/actions, and three short evidence-based retrospective answers. |

**Historical PD2 cutoff (29 November):** the Lab 7 change was agreed, reviewed, implemented and released as D-08 before the PD2 candidate; the spec-sheet announcement removed Instructor/TA approval for the change request. The two reports use their own versioned evidence. For Final Delivery, use the latest approved contract and candidate, and distinguish author-run checks from independent UAT.

| Step | Work | Evidence to retain |
|---|---|---|
| 1. Select a qualifying change | Find one rule already implemented in accepted Sprint 1. State old/new behavior, reason, scope, exclusions, boundaries, invalid cases, role/access expectations and AC. | Linked Issue/change request and proof of the old rule in the accepted baseline. |
| 2. Record the team decision | Both students agree that the change is substantive, non-trivial and applies to behavior already implemented in Sprint 1. No Instructor/TA approval is required under the spec-sheet announcement. | Team decision, rationale, date, scope and the contract revision both students reviewed. |
| 3. Analyze impact and revise contract | Trace requirement → feature → SRS/Feature SDS/System SDS → AC → STS → implementation; assess callers, UI/API, ownership, persistence/history, migrations and unchanged behavior. | Versioned old/new excerpts, impact table, revised STS and teammate review before implementation. |
| 4. Demonstrate RED | Run the new automated test on the actual pre-change version; confirm failure is due to the requested behavior. | Command, setup/assertion, tested SHA and actual failure output. |
| 5. Implement and demonstrate GREEN | Make the bounded change and run the same test. | Relevant code diff, same test passing, version and actual output. |
| 6. Protect existing behavior | Run impact-selected regression for dependent rules, persistence and access; do not weaken/delete existing tests. | Commands, versions, pass/fail/skip counts and reason for selected suites. |
| 7. Review, release and deploy | Follow normal Issue/branch/PR, staging, reviewed `main` release and Lab 5 deployment workflow. Identify unrelated later-sprint changes. | Substantive review, CI, release commit, image/revision and actual post-deployment checks. |
| 8. Measure and assess readiness | Record five metrics, evidence window and sources; select one concrete action; assess only the maintained Sprint 1 scope. | Source lists for at least two metrics, ≤100-word interpretation, defects/debt table and 3-question retrospective. |

The recommended metrics are completed Issues, merged PRs, automated test results, UAT defects opened/resolved, and CI run outcomes. Use actual repository and workflow records, one stated time window/snapshot, and no unrelated repository or stale test run. Include the underlying compact lists/output for at least two values; percentages need numerator and denominator. A zero is acceptable when supported by the source.

Submit one self-contained PDF per team through LEB2. Include team/IDs, theme, repository and deployed URL; a contents table with Parts A–D/page ranges/evidence IDs; the version chain from accepted S1 baseline through pre-change, tests, main release and deployed revision; assessed excerpts/results; both contributions; AI-use declaration and known limitations. No separate video is required, and the handout sets no fixed page limit. Do not attach the entire source tree or unchanged SRS. Use synthetic data, provide safe test-account credentials only through the private course handoff, and keep the assessed deployment and public repository available through grading. Never put real passwords, tokens or production secrets in the PDF or Git.

## Project Deliverable 2 — complete Sprint 2 and show tested Sprint 3 progress

**Due:** 29 November 2026, 23:59 per the handout · **Score:** 70 points (7%).

**Official sources:** [PD2 handout](Project%20Deliverable%202/project_deliverable_2_v1.pdf), [preparation guide](Project%20Deliverable%202/README.md), and [report outline](Project%20Deliverable%202/report-outline.md).

PD2 is a distinct project checkpoint, not a renamed PD1 report. It uses the same PocketLedger repository and approved baseline changes. By the checkpoint:

- all planned Sprint 2 features are complete, reviewed, integrated and verified against contracts;
- every remaining baseline feature has a Sprint 3 contract, and at least one meaningful Sprint 3 workflow/rule is implemented and tested;
- `main` contains a coherent candidate with Sprint 1, Sprint 2 and implemented Sprint 3 work, deployed through the Lab 5 pipeline;
- original authentication, backend authorization and ownership still work; and
- a dated plan lists exact remaining features/AC, defects, owners, dependencies, next actions and targets through 13 December.

| Part | Points | What the PD2 PDF must contain |
|---|---:|---|
| A. Sprint 1 continuity and change status | 5 | Identify the accepted Sprint 1 release; demonstrate its critical journey on the candidate; track approved baseline changes and relevant Lab 5–7 deployment/UAT/maintenance findings, affected IDs, disposition, fix version and retest. |
| B. Sprint 2 contracts and working increment | 25 | Every Sprint 2 feature contract with linked requirements, feature design, UI/API/data, validations/permissions, AC, STS and DoD; complete feature status table; actual workflows/tests; reviewed integration/release. All planned Sprint 2 features must be complete. |
| C. Sprint 3 contracts and working progress | 15 | Contracts/AC/STS for all remaining Sprint 3 features; at least one meaningful implemented and tested workflow/rule; precise remaining-work table with owner/dependency/action/date. |
| D. Updated requirements and test traceability | 10 | Complete current SRS, feature inventory and System-Level SDS; requirement → feature/responsibility → sprint → AC/NFR target → planned test → actual file/test/measurement → result/version; show gaps and approved changes. |
| E. Integrated release candidate | 15 | Candidate on `main` and GCP; Sprint 1 continuity plus selected Sprint 2/Sprint 3 behavior; rule rejection, persisted retrieval and access evidence; actual build/test/CI/deploy output; two test excerpts, red/green evidence, two Issue/PR chains, setup and finish plan. |

Keep the full required engineering documents and selected evidence inside one self-contained PDF; repository links do not replace them. Identify the immutable submitted commit, deployed URL/version and internal page references. Keep test counts and behavior tied to that candidate. Do not move an unfinished planned Sprint 2 feature into Sprint 3 without an approved scope revision.

Product paths: use the current `docs/srs.md`, `docs/features.md`, `docs/traceability.md`, `docs/system-sds.md`, `docs/sprints/plan.md`, and Sprint 2/3 contracts/tests from the reviewed product release. The 81-page PD2 report is archived at [`Project Deliverable 2 PDF`](Project%20Deliverable%202/report_project_deliverable_2_pocket-ledger.pdf); its working source is the [PD2 Google Docs tab](https://docs.google.com/document/d/1uCim_YKnvSYcuHqFucfsFPI5ZRQQ-nURf_jKsS9OpEk/edit?tab=t.amnwb9uwd0u0). The PDF records the 29 November candidate; PR #77 is later Final Delivery preparation and is not part of the PD2 cutoff evidence.

**Dependency and cutoff:** Lab 5/6 results and any Lab 7 work completed by the 29 November PD2 cutoff feed Part A. Work on the three assessments can overlap, but record only actual findings, team decisions, fixes, retests and versions. If the Lab 6 independent decision or Lab 7 team agreement/peer review is still pending, state that accurately; do not claim acceptance or a release before it exists.

## Final Delivery — finish and verify the complete product

**Due:** 13 December 2026, 23:59 · **100 points (10%).**

**Official sources:** [Final Delivery handout](Final%20Delivery/project_final_delivery_v1.pdf), [preparation guide](Final%20Delivery/README.md), and [report outline](Final%20Delivery/report-outline.md).

The final checkpoint requires the complete approved scope across three sprints on a final `main` release, deployed on GCP at the same version. Re-run final regression and relevant independent UAT/retests, verify workflows, calculations, error handling, persistence, authentication and backend access, and account for every requirement/feature with final test/result/version. Submit one self-contained PDF with Parts A–E, plus the actual product demonstration video. The Final handout states 10 minutes in §2 and 4 minutes in §3.5; ask the instructor which limit controls before recording.

## Source folders and files

### Course repository

| Path | Use |
|---|---|
| `project/Project Deliverable 1/` | PD1 handout, final report PDF, report map and feature-contract template. |
| `labs/Lab05/` | Lab 5 handout, Student Guide V1.1, deployment template, report outline and reference Starter Kit. |
| `labs/Lab06/` | Lab 6 UAT handout, preparation guide and report outline. |
| `labs/Lab07/` | Detailed Lab 7 handout, updated preparation guide and report outline. |
| `project/Project Deliverable 2/` | PD2 handout, preparation guide and A–E report outline. |
| `project/Final Delivery/` | Final handout, preparation guide and report outline. |
| `project/group_work_specs_v1.pdf` | Master product/theme requirements; use the assessment handout for that assessment's submission instructions. |
| `project/pocketledger-team-work-plan.md` | This operational sequence, current status snapshot and team workflow for PD1, Labs 5–7, PD2 and Final Delivery. |

### PocketLedger product repository

Application source and canonical engineering documents belong only in [Palapluem/pocket-ledger](https://github.com/Palapluem/pocket-ledger), a separate Git root ignored by the course repository. Read its `AGENTS.md`, `CONTRIBUTING.md` and `COORDINATION.md` before changing product files.

| Product-repository path | Use |
|---|---|
| `docs/decisions.md` | One record of decisions, with proposals kept separate from agreed rules. |
| `docs/srs.md` | Whole-product scope and FR/BR/NFR. |
| `docs/features.md`, `docs/traceability.md` | Feature inventory and requirement verification map. |
| `docs/system-sds.md` | Architecture, data, UI/API, role/access, auth and deployment design. |
| `docs/sprints/plan.md` | Three-sprint allocation and outcomes. |
| `docs/sprints/sprint-1/contract.md`, `docs/sprints/sprint-1/tests.md` | Current Sprint 1 contract, AC, STS and DoD baseline. |
| `docs/labs/lab-05/deployment.md` | Lab 5 configuration/deployment record; use the archived Lab 5 report/guide for the assessed checks and versions. |
| `docs/labs/lab-06/uat.md` | Lab 6 UAT preparation; execution fields are not results until tested. |
| `docs/labs/lab-07/change-and-metrics.md` | Lab 7 change and metrics record; compare with the D-08 evidence in the archived Lab 7 report. |
| `docs/assessment-plan.md`, `docs/releases.md` | Assessment traceability and immutable release history. |

### Repository workflow and safety

Keep course files and product source in their own Git roots. Never force-add or copy PocketLedger source into the CPE334 course repo. Product workflow: Issue → branch from the current sprint staging base (`sprint-2-staging` as checked 7 December) → contract/tests/implementation → substantive peer-reviewed PR to staging → integration checks → one peer-reviewed release PR to `main` → deploy the accepted release when required. The author does not approve their own PR; preserve pushed history; do not create a PR just to record a previous merge.

Both repositories are public coursework. Never publish credentials, tokens, real account data or production secrets. Record actual evidence and version; mark unrun work as NOT RUN/BLOCKED rather than PASS. Keep report prose in the established style and export reports through Print only after the assessed content is ready.

## Historical action list before the 29 November cutoff

1. Upload `project/Project Deliverable 1/report_project_deliverable_1_pocket-ledger.pdf` to the course submission site if it has not already been submitted, and retain the receipt. Ask the instructor/TA about late-submission handling; the handout deadline was 8 November 2026, 23:59, and no extension is verified here.
2. PR #28 and Issue #26 are complete; do not open another PD1 PR. The accepted release is `main` at `bbf7c4a`; its tested tree matches and main CI passed.
3. PD1 report assembly and its release PR were complete at that checkpoint; the PDF and receipt status are tracked above.
4. The production approval gate is resolved for run `43911059895`: Palapluem is now an eligible reviewer alongside N0TAW00D, and self-review remains disabled. N0TAW00D initiated the run; Palapluem approved it; deployment succeeded. For future runs, the teammate may initiate deployment, but another eligible reviewer must approve it.
5. At that checkpoint, PR #29 was the Lab 5 runbook correction; it and PR #43 have since been completed. R-08 and Lab 5 C-01–C-06 are recorded in the final Lab 5 guide/report.
6. Lab 5's initial deployment, URL, revision, full C-04 journey and C-05 persistence checks are preserved as versioned evidence; the initial smoke check was not treated as a substitute.
7. Lab 6 partner testing and the acceptance decision for `37593da` are recorded in PR #51; use the report source to verify both assigned roles and the exact outcomes.
8. The Lab 7 D-08 change and reviewed release were completed before the PD2 cutoff and are recorded in PRs #53–#56 and the course report.

## Next actions as of 7 December

1. Record the team's outcomes for F-06 monthly reporting, remaining F-02 scope, and D1's PAYMENT response for an uninitialized account in product Issue #76 and the canonical docs. D-05 is already deferred.
2. Execute independent Final Delivery UAT using PR #77's instructions and the private credential handoff. Mark PASS only after an independent tester records actual results for the tested version; the PR's author-side checks are not UAT.
3. Confirm LEB2 receipts for past-due reports separately; PDFs in Git are not submission receipts.
4. Complete Final Delivery by 13 December: resolve the 10-minute versus 4-minute video limit, finish agreed scope, rerun final regression and UAT on one identified release, and make the PDF, deployed revision and video refer to that release.
