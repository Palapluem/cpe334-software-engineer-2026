# CPE334 Final Mock

Static transcript of the user-created Claude artifact, prepared for sharing with another study assistant.

- **Original artifact:** <https://claude.ai/artifact/CXXxNQWjAgvjkVtgn83n4W>
- **Captured:** 6 December 2026
- **Original page notice:** “เนื้อหาสร้างขึ้นโดยผู้ใช้และยังไม่ได้รับการยืนยัน” (content created by a user and not verified)
- **Purpose:** transfer the visible practice questions and their section structure. This is not an official examination or an official final-exam blueprint.

## Reading this transcript

The page is an interactive quiz. This static transcript preserves the visible tab order, question numbers, question wording, scenarios, choices, answer labels, Git prompts and the visible Results summary. It does not reproduce the page’s scoring engine, answer validation, hidden model answers or interactive Git sandbox. Git command fields and the G4 conflict editor are represented as text. The score weights shown for Piyanit and Suthep are the artifact author’s own weights; they were not announced as official exam weights.

The source page says the three Santawat tabs follow the Lecture 14 sample’s 40-point structure: 1.1 (5), 1.2 (10), 2.1 (10), 3.1 (5), 3.2 (5), and 3.3 (5). Treat that as a statement made by the artifact, not independent confirmation. The artifact’s displayed scored sections add to 166 points; the Theory drill has 16 additional unscored questions.

## Original tab order

1. Santawat · 1 Architectures
2. Santawat · 2 Scaling
3. Santawat · 3 Workflow & DevOps
4. Piyanit · Quality
5. Suthep · Git
6. Suthep · Deploy, UAT, metrics, review
7. Theory drill
8. Results

---

## Santawat · 1 Architectures

**Displayed section score:** 15 points.

> Same shape as the L14 sample: 1.1 one letter per system, 1.2 Yes/No plus the fact that makes the proposal unsuitable. Letters may repeat or go unused.

### Architecture letters

A — Monolithic · B — Microservices · C — Service-oriented architecture (SOA) · D — Serverless · E — Peer-to-peer · F — Event-driven

### 1.1 Matching systems to architectures

**Displayed score:** 5 points. For each system, choose the letter of the architecture that best suits it. A letter may be used more than once, or not at all.

| System and facts | Letter |
| --- | --- |
| 1 · Festival lost-and-found. During a three-day music festival on a field with no internet connection, visitors’ phones share photos of found items directly with nearby phones. The organisers insist there be no central server whose failure would stop the sharing. | Choose A–F |
| 2 · University back-office integration. Registration, finance and the library already run separate systems from three vendors, one of them 15 years old. The university wants each system’s functions exposed as reusable services that several new portals call through a shared service bus. | Choose A–F |
| 3 · Smart greenhouse. 300 soil sensors publish a reading every minute. When moisture drops below a threshold, the irrigation controller, a live dashboard and a farmer-alert service must each react independently and asynchronously. | Choose A–F |
| 4 · City food-delivery platform. Separate teams own ordering, payments, rider tracking and restaurant menus and release on their own schedules. Rider tracking must scale ten-fold at lunch while menus barely change. | Choose A–F |
| 5 · Thesis-format checker. A PDF is uploaded a few times a week, except in the last week of term when several thousand arrive. Each check finishes in about 3 seconds. The department wants to pay only per check and is happy to use one cloud provider. | Choose A–F |

### 1.2 Checking proposals

**Displayed score:** 10 points. For each proposal, choose Yes if it suits the system and No if it does not. If No, choose the fact about the system that makes it unsuitable; if Yes, choose “— (it suits)”.

| System and facts → proposed architecture | Suits? | If No: the deciding fact |
| --- | --- | --- |
| 1 · Lecture-video transcoder: every night about 30 two-hour recordings are converted; each conversion keeps a CPU busy for about 45 minutes. → Serverless | Yes / No | — (it suits) / About 30 jobs run every night / Each job runs ~45 minutes of heavy CPU / The files are lecture recordings |
| 2 · Photography club site: one student builds and maintains it for ~200 members; simple pages and a member list; runs on the faculty’s server. → Monolithic | Yes / No | — (it suits) / Only one student maintains it / It has ~200 members / It runs on the faculty’s server |
| 3 · Exam-seat lookup: one small team, one database, a single faculty’s ~500 students; every lookup must reply within 50 ms. → SOA | Yes / No | — (it suits) / Replies must arrive within 50 ms (low latency) / It serves ~500 students / One small, single system: the bus overhead outweighs any reuse |
| 4 · Medicine ledger shared by five hospitals: before every dispense, all nodes must show exactly the same stock count. → Peer-to-peer | Yes / No | — (it suits) / Five hospitals take part / Every node must show exactly the same count (strict consistency) / It records medicines |
| 5 · National tax-filing portal: nine teams own filing, refunds, payments and identity and release independently; filing traffic peaks 50× in the final week while the other parts stay flat. → Microservices | Yes / No | — (it suits) / Nine teams own separate features / Filing peaks 50× in the final week / It is a national service |

---

## Santawat · 2 Scaling

**Displayed section score:** 10 points.

> Tick every change that removes the problem. A row may need more than one tick. Each row scores only if the whole row is right, the way a marker would read it.

### RegiQ

RegiQ is the university’s course-registration web application: a load balancer in front of the web servers, one PostgreSQL primary, and an SMTP server for emails.

### 2.1 Fixing RegiQ’s problems

For each problem, tick every applicable change from: **More web servers · Shared session store · Read replicas · Cache · CDN · Message queue**.

| Problem | Changes to select |
| --- | --- |
| 1 · At 08:00 on registration day both web servers sit at 100% CPU rendering pages and requests time out. The database runs at 20% CPU. | Select every applicable change |
| 2 · Students’ selected-course carts empty whenever the load balancer sends their next request to a different web server. | Select every applicable change |
| 3 · The PostgreSQL primary is at 95% CPU. 90% of its queries read the same course catalogue, which changes once a term. Web servers are at 30%. | Select every applicable change |
| 4 · Students abroad wait 8 seconds for the timetable page’s images, fonts and JavaScript; API calls answer in 150 ms. | Select every applicable change |
| 5 · Pressing “Confirm” takes 25 seconds because the server builds a PDF timetable and emails it before replying; when the SMTP server is down the confirmation is lost. | Select every applicable change |

---

## Santawat · 3 Workflow & DevOps

**Displayed section score:** 15 points.

> 3.1 workflow + deciding fact · 3.2 concept letter · 3.3 check letter. S and T are in the 3.3 box on purpose.

### Letters

**3.2 concepts:** A — Container orchestration (e.g. Kubernetes) · B — Infrastructure as Code · C — Continuous Integration · D — Continuous Delivery · E — Continuous Deployment

**3.3 checks:** K — Linter · L — Unit tests · M — Code coverage report · N — Code quality metrics · O — Dependency security scanner · R — Secret scanning · S — Feature flag · T — Load balancer health check

### 3.1 Matching teams to workflows

For each team, choose **GitFlow**, **GitHub Flow** or **TBD**, then choose the fact that decides it.

| Team and facts | Workflow | Reason: the fact that decides it |
| --- | --- | --- |
| 1 · Firmware for lab oscilloscopes. Versions 2.x and 3.x are both in the field and both still receive patches; every release must pass a QA sign-off before it ships. | GitFlow / GitHub Flow / TBD | Firmware runs on oscilloscopes / Two versions are maintained and each release needs sign-off / The team writes C code / Patches are small |
| 2 · Eight experienced engineers run one SaaS dashboard (one version). Everyone merges into main several times a day; half-built features ship hidden behind feature flags; a 4-minute test suite has high coverage. | GitFlow / GitHub Flow / TBD | Many small merges a day with feature flags hiding unfinished work / They have eight engineers / It is a dashboard / The test suite takes 4 minutes |
| 3 · Four students run the club website (one version). Each change gets a branch for about a day, a reviewed pull request and CI, and is deployed right after the merge. They do not use feature flags. | GitFlow / GitHub Flow / TBD | Four students / Short-lived branches, reviewed PRs, deploy after each merge / It is a club website / They use CI |
| 4 · A desktop accounting product is sold as yearly editions; the 2025 and 2026 editions are both supported; each edition is stabilised on a release branch for a month before launch. | GitFlow / GitHub Flow / TBD | It is accounting software / Two editions are supported, with scheduled release stabilisation / It runs on desktops / A release takes a month |
| 5 · A food-ordering start-up (one web version) deploys about 20 times a day; developers commit straight to trunk, using toggles to hide screens that are not finished. | GitFlow / GitHub Flow / TBD | It is a start-up / Commits go straight to trunk with toggles hiding unfinished screens / It sells food / 20 deployments a day |

### 3.2 Identifying the concept

Choose one concept letter (A–E) for each situation.

| Situation | Concept |
| --- | --- |
| 1 · At 02:00 one container of the payment API crashes. A replacement starts automatically and traffic goes only to the containers that pass their health checks. | A–E |
| 2 · Every pull request triggers a workflow that installs dependencies, builds and runs 400 tests; the merge button stays blocked until the run passes. | A–E |
| 3 · After each merge to main the pipeline deploys the build to staging automatically. A release manager presses “Promote” to send that same build to production. | A–E |
| 4 · A Terraform file in the repository describes a network, two virtual machines and a Cloud SQL instance; running it creates an identical environment in a new region. | A–E |
| 5 · Every commit that passes all pipeline stages reaches customers within 15 minutes. Nobody approves the release. | A–E |

### 3.3 Pipeline checks

Choose one check letter (K, L, M, N, O, R, S or T) for each pull-request problem.

| Problem in the pull request | Check |
| --- | --- |
| 1 · The PR upgrades to a version of an XML-parsing library that a public CVE lists as allowing remote code execution. | K / L / M / N / O / R / S / T |
| 2 · A committed .env file contains STRIPE_SECRET_KEY=sk_live_… | K / L / M / N / O / R / S / T |
| 3 · The developer added a 40-line discount calculation, and none of the existing tests execute it. | K / L / M / N / O / R / S / T |
| 4 · The same 25-line validation block has been copy-pasted into four controllers. | K / L / M / N / O / R / S / T |
| 5 · The PR contains unused imports, inconsistent indentation and snake_case variable names in a camelCase codebase. | K / L / M / N / O / R / S / T |

---

## Piyanit · Quality

**Displayed section score:** 56 points. The artifact describes these as all seven L12 topics: testing techniques, UX and accessibility, security, defects and risk, code quality and debt, release readiness, and maintenance.

### Scenario: ShelfShare

ShelfShare is the faculty’s book-lending web app (React UI → Express API → Prisma → PostgreSQL). Members borrow books; librarians approve requests and record returns.

- A member may borrow for 1 to 14 days.
- A request goes Requested → Approved → Borrowed → Returned; a member may cancel while Requested or Approved; Returned and Cancelled are terminal.
- Only signed-in members may request; the book must be available.

### P1 · Equivalence partitions and boundaries

**Displayed score:** 5 points. Rule: a member may borrow a book for 1 to 14 days (whole days). For each test value, choose the expected result and the reason it is in the test set.

| Loan length | Expected | Why this value |
| --- | --- | --- |
| 0 days | Accept / Reject | Below the minimum / Minimum boundary / Just above the minimum / Just below the maximum / Maximum boundary / Above the maximum / Valid-partition representative |
| 1 day | Accept / Reject | Below the minimum / Minimum boundary / Just above the minimum / Just below the maximum / Maximum boundary / Above the maximum / Valid-partition representative |
| 7 days | Accept / Reject | Below the minimum / Minimum boundary / Just above the minimum / Just below the maximum / Maximum boundary / Above the maximum / Valid-partition representative |
| 14 days | Accept / Reject | Below the minimum / Minimum boundary / Just above the minimum / Just below the maximum / Maximum boundary / Above the maximum / Valid-partition representative |
| 15 days | Accept / Reject | Below the minimum / Minimum boundary / Just above the minimum / Just below the maximum / Maximum boundary / Above the maximum / Valid-partition representative |

How many equivalence partitions does this rule define for whole-day input? **1 / 2 / 3 / 6**

### P2 · Decision table for a borrow request

**Displayed score:** 4 points. The API checks in this order: signed in? → member role? → book available? Fill in the expected response. “—” means the value does not matter for that rule.

| Signed in · member · available | Expected |
| --- | --- |
| No · — · — | 201 Created / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 409 Conflict |
| Yes · No (librarian account) · — | 201 Created / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 409 Conflict |
| Yes · Yes · No | 201 Created / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 409 Conflict |
| Yes · Yes · Yes | 201 Created / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 409 Conflict |

### P3 · State transitions

**Displayed score:** 5 points.

| Current state · action | Expected |
| --- | --- |
| Requested · librarian approves | → Approved / → Borrowed / → Returned / → Cancelled / Reject, state unchanged |
| Approved · member cancels | → Approved / → Borrowed / → Returned / → Cancelled / Reject, state unchanged |
| Borrowed · member cancels | → Approved / → Borrowed / → Returned / → Cancelled / Reject, state unchanged |
| Borrowed · librarian records return | → Approved / → Borrowed / → Returned / → Cancelled / Reject, state unchanged |
| Cancelled · librarian approves | → Approved / → Borrowed / → Returned / → Cancelled / Reject, state unchanged |

### P4 · Statement vs branch coverage

**Displayed score:** 4 points.

    function lateFee(days, isMember) {
      let fee = 0;
      if (days > 14 || !isMember) fee = 20;
      return fee;
    }

1. Which single test gives 100% statement coverage?
   - lateFee(3, true)
   - lateFee(20, true)
   - lateFee(14, true)
   - No single test can
2. What is the smallest number of tests for 100% branch coverage of the if?
   - 1 / 2 / 3 / 4
3. A teammate’s test calls lateFee(20, true) and asserts nothing. Coverage shows 100% of statements. What can you conclude?
   - The fee calculation is verified
   - Every line ran, but nothing shows the result is correct
   - Branch coverage is also 100%
   - The test is flaky

### P5 · Level, type or technique?

**Displayed score:** 6 points.

Choose a **test level** for the first three rows:

| What the team does | Test level |
| --- | --- |
| Calls isOverdue(dueDate, today) with fixed dates; no database or clock. | Unit / Integration / System (E2E) / Acceptance |
| POSTs a borrow request to the API and checks the row is saved through Prisma in a test PostgreSQL. | Unit / Integration / System (E2E) / Acceptance |
| Librarians try realistic lending tasks and confirm it follows the library’s policy. | Unit / Integration / System (E2E) / Acceptance |

Choose a **test type** for the next three rows:

| Check | Test type |
| --- | --- |
| After a deploy, open the home page, log in and load one book page: just enough to continue testing. | Functional / Usability / Security / Performance / Smoke / Regression |
| Re-run the whole booking suite after renaming a shared date helper. | Functional / Usability / Security / Performance / Smoke / Regression |
| Send title=' OR 1=1 -- to the search endpoint. | Functional / Usability / Security / Performance / Smoke / Regression |

### P6 · Severity vs priority

**Displayed score:** 4 points. Choose High or Low for severity and priority.

| Defect | Severity | Priority |
| --- | --- | --- |
| Two members can borrow the same physical copy at once. | High / Low | High / Low |
| The annual stock-take export crashes; it is used only in May (now November). | High / Low | High / Low |
| The homepage banner for tomorrow’s book fair shows the wrong date. | High / Low | High / Low |
| The “Return” button is 2 px off-centre on the history page. | High / Low | High / Low |

### P7 · Is this bug report usable?

**Displayed score:** 3 points.

> Title: Borrowing broken
> Description: It doesn't work when I try it. Please fix ASAP.

Which fields must be added so a developer can reproduce and later verify it? Choose all that apply:

- Environment / build (e.g. staging, 2.3.0-rc1, member account)
- Preconditions (book #42 already Borrowed)
- Exact reproduction steps
- Expected vs actual result
- Evidence: screenshot, request ID, sanitised logs
- The developer who probably caused it
- The reporter’s password so the dev can log in

### P8 · UX, consistency and accessibility

**Displayed score:** 5 points.

The borrow form shows “Error!” in red when the end date is before the start date, then clears every field. Which changes are improvements? Choose all that apply:

- Say in words what is wrong: “Return date must be after the borrow date.”
- Keep the values the user already entered
- Mark the error only with a red border
- Put a visible label on each field instead of a placeholder-only “DD/MM”
- Disable keyboard navigation to stop accidental submits

For each observation, choose a consistency type:

| Observation | Consistency type |
| --- | --- |
| The “Save” button is blue on the profile page but green on the request page. | Visual / Behavioural / Logical / External |
| Pressing Enter submits the search form but clears the request form. | Visual / Behavioural / Logical / External |
| The logout link sits under “Book categories” instead of the account menu. | Visual / Behavioural / Logical / External |
| The shopping-cart icon means “saved books”, unlike every other site. | Visual / Behavioural / Logical / External |

Jakob’s Law says…

- Users spend most time on other sites, so they expect yours to work the same way
- The time to choose grows with the number of choices
- Every interface needs a loading state
- Accessibility must follow WCAG 2.2

### P9 · Security at the trust boundary

The UI hides the “Approve” button from members. A member sends POST /requests/42/approve directly and it succeeds. What is the fix?

- Hide the button with CSS as well
- Check the librarian role on the server for that endpoint and add a 403 API test
- Rename the endpoint so it is hard to guess
- Show a warning dialog in the UI

Which belong on a security checklist for ShelfShare? Choose all that apply:

- Passwords stored with a slow salted hash
- Parameterised queries / ORM instead of string-built SQL
- Error pages show the full stack trace to help users report bugs
- Database password kept in Git so every developer has it
- Members can only view their own requests (ownership check)

### P10 · Maintenance type, debt or defect?

**Displayed score:** 6 points.

Choose a maintenance type:

| Change after release | Maintenance type |
| --- | --- |
| Fix: returned books still show as Borrowed. | Corrective / Adaptive / Perfective / Preventive |
| The university moves to a new single-sign-on provider; update the login integration. | Corrective / Adaptive / Perfective / Preventive |
| Add a “reserve next copy” feature the librarians asked for. | Corrective / Adaptive / Perfective / Preventive |
| Extract the loan-length validation duplicated in three routes into one function and add tests. | Corrective / Adaptive / Perfective / Preventive |

Choose a finding label:

| Finding before release | Label |
| --- | --- |
| Member B can open member A’s borrowing history (violates an accepted requirement). | Defect / Technical debt / Unfinished feature |
| Fine calculation is copied in two services; works today, but changes must be made twice. | Defect / Technical debt / Unfinished feature |
| The required librarian-approval step was never built. | Defect / Technical debt / Unfinished feature |
| Fines are computed with a hard-coded 5 instead of DAILY_FINE; correct today. | Defect / Technical debt / Unfinished feature |

### P11 · Release readiness

**Displayed score:** 5 points.

The team says ShelfShare 2.0 is ready because CI is green. What else should a defensible release gate show? Choose all that apply:

- Acceptance criteria met and UAT feedback reviewed
- Release notes, deployment and rollback instructions
- Role enforcement and safe error messages verified
- The number of lines of code added this sprint
- Regression and critical-flow test evidence on the release candidate

An hour after deploying, a critical security test fails in production. What comes first?

- Write the release notes for 2.1
- Assess impact, notify stakeholders, roll back (or disable the feature) and validate recovery
- Delete the failing test so monitoring is green
- Wait for the next sprint to fix it

### P12 · Quality grab-bag

**Displayed score:** 5 points.

Choose verification or validation:

| Statement | Choice |
| --- | --- |
| The API rejects a return date earlier than the borrow date, as the SRS specifies. | Verification / Validation |
| Members actually find and borrow a book without asking a librarian for help. | Verification / Validation |

1. A test passes on Monday, fails on Tuesday and passes on Wednesday with no code change. Likely cause?
   - It is a regression test
   - Shared test data or timing makes it flaky
   - Its coverage is too high
   - It uses equivalence partitioning
2. Turning nested if/else into guard clauses without changing behaviour is…
   - Refactoring
   - Perfective maintenance adding a feature
   - Technical debt
   - Exploratory testing
3. “Two members click Borrow on the last copy at the same instant” is a test idea from…
   - Error guessing
   - Statement coverage
   - Boundary value analysis
   - Smoke testing

---

## Suthep · Git

**Displayed section score:** 25 points.

> Fetch/pull, merging, conflict resolution, commit graphs, pushing, plus cherry-pick and revert. The sandboxes grade the graph you end up with and the commands you used. Stage files by name.

### GradeBook

GradeBook is a Python command-line app. main is the approved release, sprint_2_staging is the sprint integration branch. Graphs are drawn from one developer’s PC; origin/* is that PC’s last-fetched view of GitHub.

### G1 · Before and after fetch

**Displayed score:** 4 points.

Ploy branched feature/export from C and committed D (not pushed). Meanwhile a teammate pushed E onto GitHub’s main (E’s parent is C). Ploy’s PC before fetching:

    A — B — C — D   HEAD → feature/export
            ↑
      main, origin/main → C

The graph above shows Ploy’s local history. E is on GitHub’s main but has not yet been fetched.

Ploy runs git fetch origin. Where does each reference point now?

| Reference on Ploy’s PC | Commit |
| --- | --- |
| main | A / B / C / D / E |
| feature/export | A / B / C / D / E |
| origin/main | A / B / C / D / E |
| HEAD | A / B / C / D / E |
| Is E now in Ploy’s local graph? | Yes / No |

Ploy then runs git switch main and git merge origin/main. What happens?

- Three-way merge: new commit with parents C and E
- Fast-forward: main moves from C to E, no new commit
- Conflict, because D and E diverge
- Nothing: fetch already merged E into main

### G2 · Merge a divergent sprint branch and publish

**Displayed score:** 4 points.

A teammate pushed D to GitHub’s sprint_2_staging. You committed E locally on the same branch. D and E change different files. You have not fetched. Bring D in, keep E, and publish. Use the next free letter (F) for any new commit.

    A — B — C — E   HEAD → sprint_2_staging
            ↑
      main, origin/main, origin/sprint_2_staging → C

Type a git command and press Enter. Lines starting with # are editor actions. Try: git status. The original interactive page provides an answer-check button and a model-answer button.

The sandbox supports switch, add, commit, merge (--ff-only, --abort), fetch, pull, push, status, log, cherry-pick and revert. Lines starting with # are editor actions.

### G3 · Reading the divergent history

**Displayed score:** 3 points. Same situation as G2, right after git fetch origin and before any merge.

| Statement | Answer |
| --- | --- |
| git fetch origin merged D into local sprint_2_staging. | True / False |
| git merge --ff-only origin/sprint_2_staging will succeed. | True / False |
| A normal merge creates a merge commit even with no file conflict. | True / False |
| After merging but before pushing, origin/sprint_2_staging points to… | C / D / E / F |
| After pushing, origin/sprint_2_staging points to… | C / D / E / F |
| git pull origin sprint_2_staging (instead of fetch + merge) would have produced… | the same merge commit F / a fast-forward to D / nothing, pull only downloads |

### G4 · Resolve a conflict and finish the merge

**Displayed score:** 7 points.

Alternative to G2: this time D and E both inserted a comment above round_score in grade_calc.py. The team wants to keep both comments. Run the merge in the sandbox, fix the file in the editor, then finish and publish.

The initial graph shown is the same as G2: local E is based on C; the local main and origin refs point to C before the sandbox commands are entered.

In the conflict, which comment came from the branch you have checked out?

- “Round half up, so 49.5 becomes 50.” (between <<<<<<< HEAD and =======)
- “Scores are rounded before letter grades are assigned.” (between ======= and >>>>>>>)
- Neither: HEAD means GitHub
- Both came from origin

GRADE_CALC.PY (EDIT IT: KEEP BOTH COMMENTS, REMOVE EVERY MARKER)

    <<<<<<< HEAD
    # Round half up, so 49.5 becomes 50.
    =======
    # Scores are rounded before letter grades are assigned.
    >>>>>>> origin/sprint_2_staging
    def round_score(x):
        return math.floor(x + 0.5)

Order of the two comments doesn’t matter. The original interactive page provides a file editor, a Git command field, and answer/model-answer buttons. The command sandbox supports switch, add, commit, merge (--ff-only, --abort), fetch, pull, push, status, log, cherry-pick and revert.

### G5 · Ship one fix without the unfinished work

**Displayed score:** 4 points.

main (on GitHub too) is the approved release C. On sprint_2_staging: D starts an unfinished CSV export, E fixes negative scores being accepted (touches only score_check.py, independent of D), F continues the export. Production needs E’s fix today and must not get D or F. You are on main.

    A — B — C   main, origin/main, HEAD
             \
              D — E — F   sprint_2_staging, origin/sprint_2_staging

After the cherry-pick, the graph shown for G6 has G as a new child of C on main, while D–E–F remain on sprint_2_staging:

    A — B — C — G   HEAD → main, origin/main
             \
              D — E — F   sprint_2_staging, origin/sprint_2_staging

Type a git command and press Enter. Lines starting with # are editor actions. The sandbox supports switch, add, commit, merge (--ff-only, --abort), fetch, pull, push, status, log, cherry-pick and revert.

(not scored) Does the new commit have the same ID as E?

- Yes, it is the same commit moved to main
- No: same change, but a different parent, so a different commit

### G6 · Undo a published commit safely

**Displayed score:** 3 points.

Continuing: the smoke test shows G (the cherry-picked fix) breaks report generation in production. Teammates have already fetched G. Undo it without rewriting published history, and publish the undo.

The original interactive page shows the commit graph, a Git command field, and Undo last / Reset repo / Check answers / Show model answer controls. Type a git command and press Enter. Lines starting with # are editor actions. The sandbox supports switch, add, commit, merge (--ff-only, --abort), fetch, pull, push, status, log, cherry-pick and revert.

---

## Suthep · Deploy, UAT, metrics, review

**Displayed section score:** 45 points.

> Dr. Suthep · GCP, UAT, TDD, metrics, AI code review
> The prep-set shapes (exercises 3–5) on a new system.

### Scenario: ClubHub

ClubHub lets students join university clubs. A member’s join request is Pending until a club officer marks it Approved; members may Withdraw. Members must not see other students’ applications. Stack: React frontend and Express backend as two Docker images, PostgreSQL, GitHub Actions. It stores club logos and uploaded application PDFs, uses a DB password and a LINE messaging API key, and sends approval notifications.

### J1 · Place ClubHub on GCP

**Displayed score:** 5 points. Match each component or responsibility to one service.

**Service choices:** Cloud Run · Cloud SQL · Cloud Storage · Artifact Registry · Secret Manager · Cloud Logging · Cloud Monitoring · GitHub Actions

| Component / responsibility | Service |
| --- | --- |
| Run the React frontend container | Choose one service |
| Run the Express backend container | Choose one service |
| Membership and application records (PostgreSQL) | Choose one service |
| Club logos and uploaded application PDFs | Choose one service |
| The built frontend and backend images | Choose one service |
| The LINE messaging API key | Choose one service |
| Build, test and deploy on every merge to main | Choose one service |
| Read the stack trace from a failed startup | Choose one service |
| Watch the 5xx error rate and latency over the week | Choose one service |

(not scored) Who should be able to read the LINE key?

- The React frontend, so it can send messages
- Only the backend service account
- Everyone with repo access

### J2 · Persistence and the 503

**Displayed score:** 6 points.

| Where PostgreSQL keeps its data files | Survives a container being replaced? |
| --- | --- |
| Docker on a Compute Engine VM, data in a persistent disk volume | Yes / No |
| Inside a Cloud Run container’s local filesystem | Yes / No |
| Docker on a VM, no volume (container writable layer) | Yes / No |
| Cloud SQL, app on Cloud Run | Yes / No |

All CI checks are green, but the new backend revision answers HTTP 503. Is the release successful?

- Yes: CI passed, so the release is verified
- No: CI proves the build and tests passed, not that the running service starts and reaches its dependencies
- Yes, if the frontend loads
- Only if UAT already passed last week

What do you inspect first for the 503? Choose all that apply:

- Cloud Logging for startup errors and exceptions
- Which revision and image digest are serving
- Cloud SQL connectivity and Secret Manager permissions for the service account
- The colour of the login button
- Port / listening configuration of the container

### J3 · Release identifiers and checks

**Displayed score:** 3 points. Match each need to an identifier or check.

**Choices:** Git commit SHA · Docker image digest · Cloud Run revision · Smoke test · UAT

| What you need to know | Identifier / check |
| --- | --- |
| Exactly which source code was built | Choose one |
| Exactly which image content is running | Choose one |
| Which deployed version + config of the service answers requests | Choose one |
| Right after deploy: site loads, API answers, DB reachable | Choose one |
| Real users verify a member can apply and an officer approves | Choose one |
| Rolling back the app means redeploying a previous… | Choose one |

### J4 · Independent UAT: categories and triage

**Displayed score:** 8 points.

Classify each UAT case:

| UAT case | Category |
| --- | --- |
| Member applies to the Chess Club; officer approves; member sees Approved. | Normal domain journey / Business rule / boundary / Forbidden role / ownership / State / history / persistence |
| Member B opens member A’s application by its direct URL. | Normal domain journey / Business rule / boundary / Forbidden role / ownership / State / history / persistence |
| Withdraw, reload the page next day: still Withdrawn, with history kept. | Normal domain journey / Business rule / boundary / Forbidden role / ownership / State / history / persistence |
| Apply with a 10.1 MB PDF when the limit is 10 MB. | Normal domain journey / Business rule / boundary / Forbidden role / ownership / State / history / persistence |

The approved UI text is “APPROVE”; bulk approval is not in Sprint 1 scope. Classify each finding:

| Finding | Classification |
| --- | --- |
| F-1 · Member B can read member A’s application PDF via its URL. | Critical security defect / Major functional defect / Minor defect / Enhancement / Duplicate / Not a defect |
| F-2 · An officer can approve an application that was already Withdrawn. | Critical security defect / Major functional defect / Minor defect / Enhancement / Duplicate / Not a defect |
| F-3 · The officer button reads “Aprove”. | Critical security defect / Major functional defect / Minor defect / Enhancement / Duplicate / Not a defect |
| F-4 · A tester asks for bulk approval of 50 applications. | Critical security defect / Major functional defect / Minor defect / Enhancement / Duplicate / Not a defect |
| F-5 · Another tester reports F-1 again. | Critical security defect / Major functional defect / Minor defect / Enhancement / Duplicate / Not a defect |
| F-6 · A tester expected a Withdrawn member to be re-approved; the AC says Withdrawn is final. | Critical security defect / Major functional defect / Minor defect / Enhancement / Duplicate / Not a defect |

F-1 and F-2 are still open. Acceptance decision?

- Accepted
- Accepted with documented minor limitations
- Not Accepted: fix, then the independent team re-tests on the identified release
- Accepted, because the developers say the fixes are trivial

### J5 · Requirement change: RED → GREEN and retests

**Displayed score:** 7 points.

Sprint 1 rule: a member may withdraw an application at any status except Withdrawn. Approved change: a member may withdraw only while Pending.

    function canWithdraw(status) {
      return status !== "Withdrawn";
    }

Corrected implementation?

- return status === "Pending";
- return status !== "Approved";
- return status === "Pending" || status === "Approved";
- return true;

Which new test is RED on the old code and GREEN on the corrected code?

- expect(canWithdraw("Pending")).toBe(true)
- expect(canWithdraw("Approved")).toBe(false)
- expect(canWithdraw("Withdrawn")).toBe(false)
- expect(canWithdraw("Pending")).toBe(false)

| Existing test | Action |
| --- | --- |
| T1 · An Approved member can withdraw. | Revise expected result / Keep, rerun / Delete |
| T2 · A Pending member can withdraw. | Revise expected result / Keep, rerun / Delete |
| T3 · Officer approval changes Pending to Approved. | Revise expected result / Keep, rerun / Delete |
| T4 · Member B cannot view member A’s application. | Revise expected result / Keep, rerun / Delete |

### J6 · Metrics detective

**Displayed score:** 8 points.

| Metric | Sprint 1 | Sprint 2 |
| --- | ---: | ---: |
| Production deployments | 12 | 16 |
| Deployments causing a production failure | 3 | 2 |
| MTTR | 60 min | 45 min |
| Authorisation defects in UAT | 8 | 2 |
| Validation defects in UAT | 5 | 5 |
| UI defects in UAT | 3 | 6 |

Fill in:

- Change Failure Rate, Sprint 1 (%): ___ %
- Change Failure Rate, Sprint 2 (%): ___ %
- Total UAT defects, Sprint 2: ___
- Percentage drop in total UAT defects, Sprint 1 → 2 (one decimal): ___ %
- MTTR improvement (%): ___ %

What does MTTR tell you that Change Failure Rate does not?

- How often deployments fail
- How fast service is restored once an incident happens
- How many defects UAT found
- How long a commit takes to reach production

The lead says: “Defects fell ~19%, so quality improved ~19%; let’s cut UAT time in Sprint 3.” Best response?

- Agree: the arithmetic is right
- The arithmetic is right but the claim isn’t: UI defects doubled, feature count/UAT effort and severity may differ; don’t cut UAT
- Disagree: the numbers must be wrong
- Agree, but only cut UI testing

### J7 · Review the AI-generated PR

**Displayed score:** 8 points.

Requirements: FR-1 identity comes from the authenticated session · FR-2 only clubs with status Recruiting accept applications · FR-3 active members must never exceed max_members · FR-4 no second active application to the same club · FR-5 a successful application is saved as Pending.

    FUNCTION apply(request, auth_student_id, club_id):
        student_id = auth_student_id
        club = find_club(club_id)
        IF club does not exist: RETURN "Club not found"
        IF count_active_members(club_id) > club.max_members:
            RETURN "Club is full"
        save_application(club_id, student_id, status = "Approved")
        RETURN "Application submitted"

| Requirement | Verdict |
| --- | --- |
| FR-1 identity | Satisfied / Violated |
| FR-2 Recruiting only | Satisfied / Violated |
| FR-3 capacity | Satisfied / Violated |
| FR-4 no duplicate | Satisfied / Violated |
| FR-5 saved as Pending | Satisfied / Violated |

Club with max 30 and 30 active members. What does the code do?

- Rejects: 30 > 30 is true
- Accepts: 30 > 30 is false, so one extra member gets in; use >=
- Crashes
- Rejects because of FR-4

“The agent wrote it, it compiles, all 31 existing tests pass. Merge?”

- Approve: tests pass
- Approve and fix later in production
- Request changes: fix FR-2–FR-5, add positive and negative tests, rerun regression, re-review, merge when review and CI pass
- Comment only; merging is the author’s call

---

## Theory drill

**Not scored in the parts.** One-mark recall questions across all three lecturers. Not counted in the part totals.

### D1

A ticket-booking site sells concert seats; the order page is fine but the seat-map images load slowly for users in Japan. Which change?

- More web servers
- Read replicas
- CDN
- Message queue

### D2

Which architecture is the usual default when nothing must scale separately?

- Microservices
- Layered / 3-tier deployed as one unit
- Peer-to-peer
- Serverless

### D3

A teammate asks why the Strangler pattern exists. Best answer:

- To give every service its own gateway
- To replace a monolith one domain at a time while both run side by side
- To share data between microservices
- To run functions on events

### D4

In GitFlow, a hotfix branch starts from…

- develop, merged into develop
- main, merged into main and develop
- a feature branch
- release, merged into main only

### D5

A unit test fails because calculateFee(3) returns 250. Which 3.3 check found it?

- K Linter
- L Unit tests
- N Code quality metrics
- T LB health check

### D6

Kubernetes’ etcd is…

- The node agent that runs pods
- The key-value store holding cluster state
- The scheduler
- A CI tool

### D7

Declarative IaC means you write…

- the commands in order
- the desired end state; the tool works out the steps
- a Dockerfile
- a GitHub Actions job

### D8

In GitHub Actions, two jobs run one after the other when…

- they share a runner
- the second declares needs: <first>
- they are in the same file
- always

### D9

Cloud Run is closest to…

- IaaS
- PaaS
- SaaS
- On-premises

### D10

Which is NOT one of the five DORA metrics?

- Change lead time
- Deployment frequency
- Lines of code per developer
- Failed deployment recovery time

### D11

An AI agent writes the code AND the tests for the wrong rule. CI is green. What prevents this?

- More CI runners
- Independent AC review, negative tests, backend access checks
- Higher line coverage
- Squash merging

### D12

A merge commit’s first parent is…

- the branch you merged in
- the branch that was checked out when you ran git merge
- always main
- the common ancestor

### D13

git push is rejected as non-fast-forward. You should…

- push --force
- fetch, merge (or pull), then push
- delete the remote branch
- cherry-pick everything

### D14

A Lab 6 defect fix vs a Lab 7 change request: which one revises the contract (AC) first?

- The defect fix
- The change request
- Both
- Neither

### D15

UAT case: “Member B tries to cancel A’s application and is refused.” The tester marks it…

- FAIL, because it was refused
- PASS: correct rejection is the expected result
- Blocked
- Not applicable

### D16

Which statement about technical debt is correct?

- It is any defect found after release
- It can be accepted deliberately if its future cost is tracked and repaid
- It means a required feature is missing
- It only exists in legacy code

---

## Results tab (static snapshot)

The source page explains: scores count only questions you have checked; rubric points count after revealing a model answer and ticking what your paper drawing got right. At capture time, all scores were zero and no scored question was checked; this is the page’s initial session state, not a student result.

| Part | Score shown | Checked |
| --- | ---: | ---: |
| Santawat · 1 Architectures | 0 / 15 | 0 / 2 |
| Santawat · 2 Scaling | 0 / 10 | 0 / 1 |
| Santawat · 3 Workflow & DevOps | 0 / 15 | 0 / 3 |
| Piyanit · Quality | 0 / 56 | 0 / 12 |
| Suthep · Git | 0 / 25 | 0 / 6 |
| Suthep · Deploy, UAT, metrics, review | 0 / 45 | 0 / 7 |
| All parts | 0 / 166 (0%) | — |
| Theory drill | 0 / 16 | 0 / 16 |

The Results tab states that Dr. Santawat’s three tabs copy the published 40-point format exactly (5 + 10 + 10 + 5 + 5 + 5). It also states that the Piyanit and Suthep point weights are the artifact author’s own because those formats were not announced.

---

## Transfer note for Gemini

Use this file as a faithful transcript of visible content from a user-created, unverified Claude artifact. Preserve the tab and question structure. Do not treat its claims about official format or point weights as verified. The source of truth for a course-alignment review is the actual CPE334 material:

- lectures/Week 8/CPE334_Lecture08 - Software Architecture-Tech Stacks and Scale.pdf
- lectures/Week 9/CPE334_Lecture09 - Git workflows_containers_CI_CD.pdf
- lectures/Week 11/CPE334_Lecture11 - Cloud Deployment and Delivery to Users.pdf
- lectures/Week 12/CPE334_Lecture12 - Software Quality.pdf
- lectures/Week 13/CPE334_Lecture13 - Metrics and Maintenance.pdf
- lectures/Week 14/CPE334_Lecture14 - Final Exam and Project Submission.pdf
- lectures/Week 14/Final_Exam_Prep_Problems_Jogie.pdf

### Suggested Gemini prompt

Review the attached Claude-artifact transcript against the attached CPE334 lecture and official Week 14 preparation PDFs. Treat the PDFs as the authority and the transcript as supplementary user-created practice, not an official exam specification. Return:

1. A coverage map from every tab/question to the lecture topic and exact PDF page or slide that supports it.
2. Any factual error, unsupported statement, ambiguous wording, flawed answer choice, arithmetic issue or mismatch with the official preparation material.
3. Topics in the stated final-exam scope that the transcript does not cover.
4. A clear distinction between official course facts, the artifact author’s choices and your own suggestions.

Do not infer hidden answers, claim an official total or redistribute points unless the course files say so. Do not silently rewrite the transcript; show proposed edits separately and explain the source for each one.
