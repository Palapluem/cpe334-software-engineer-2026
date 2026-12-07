# Lab 7 Report Outline: Software Maintenance, Metrics and Release Readiness

Prepared against the detailed Lab 7 handout. Use this outline to collect evidence; do not fill a result until it has actually occurred.

## Cover and contents

| Field | Actual value |
|---|---|
| Course / assessment | CPE334 · Lab 7 · Semester 1/2026 |
| Section / team / product / theme | Section 1 (regular program) · 2-Nor (TH-013_P7) · PocketLedger · Personal Money and Expense Logging System |
| Student 1 | Wisit Suwannao · 67070501042 · Palapluem |
| Student 2 | Natthawat Primsirikunawut · 67070501027 · N0TAW00D |
| Repository | https://github.com/Palapluem/pocket-ledger |
| Accepted Sprint 1 baseline | Tag/commit and source evidence |
| Actual pre-change implementation | Commit and deployed version, if different from baseline |
| Submitted main release | Tag/commit |
| Deployed release | URL, Cloud Run revision and image digest |

Add a contents table with Parts A–D, page ranges and evidence IDs after pagination.

## Part A — Change impact and updated contract (25 points)

### A1. Team-agreed change request

The spec-sheet announcement says Instructor/TA approval is not required for this change request. Both students should agree on a substantive, non-trivial change to behavior already implemented in Sprint 1. This announcement supersedes the handout's approval wording only; retain the baseline, impact-analysis, contract-review, test-first, regression and release requirements.

| Item | Evidence-backed statement |
|---|---|
| Original Sprint 1 requirement and implemented rule | |
| Proposed new rule and reason | |
| Scope and explicit exclusions | |
| Acceptance criteria and exact boundary values | |
| Invalid-input, role and ownership expectations | |
| Both students' change decision, rationale and date | |
| Accepted Sprint 1 baseline where the old rule existed | |
| Actual pre-change code/deployed version | |

Explain why the selected behavior was already implemented in Sprint 1. A new or unfinished Sprint 2/3 feature is not a qualifying maintenance change.

### A2. Impact analysis

| Requirement | Feature | SRS / Feature SDS / System SDS | UI/API/data/callers/roles | AC | STS/test and code | Migration/history/compatibility | Unchanged behavior and regression protection |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Give a reason for each not-applicable area. Include both the affected path and important unaffected paths, such as user isolation, balance consistency and Administrator denial of financial data.

### A3. Revised contract and pre-code peer review

Embed the relevant old/new specification excerpts, revised acceptance criteria and STS cases. Record revision, author/date, reviewer/date, substantive comments and disposition. Show commit or timestamps proving the contract and test changes preceded the implementation.

## Part B — Implementation and regression-safe delivery (50 points)

### B1. Version and evidence chain

| Stage | Commit / tag / deployed version | Date | Evidence ID and meaning |
|---|---|---|---|
| Accepted Sprint 1 baseline | | | |
| Actual pre-change implementation | | | |
| Contract and changed-test revision | | | |
| RED run on old implementation | | | |
| Implementation and GREEN run | | | |
| Regression-tested candidate | | | |
| Reviewed staging integration | | | |
| Accepted main release | | | |
| GCP deployed revision / image digest | | | |

Explain any merge-commit difference and identify unrelated later-sprint work in the deployed repository.

### B2. Test-first RED and implementation GREEN

| Phase | Command / suite / test ID | Tested commit | Expected and actual result | Pass / fail / skip | Evidence ID |
|---|---|---|---|---|---|
| New behavior fails on actual old code | | | | | |
| Same changed-behavior test passes after implementation | | | | | |

Include readable setup, assertion, actual failure/pass output and the relevant code diff. Explain why RED is caused by the missing requested behavior rather than a broken fixture, compile error or unavailable dependency.

### B3. Regression and preserved behavior

| Regression area | Selected tests / reason | Command and tested version | Actual pass / fail / skip | Evidence ID |
|---|---|---|---|---|
| Changed-rule boundary and invalid cases | | | | |
| Dependent finance calculation/persistence | | | | |
| Ownership and role restriction | | | | |
| Other impacted callers/workflows | | | | |

Describe any old expected result that legitimately changed because the requirement changed. Do not delete, disable or weaken unrelated tests.

### B4. Reviewed release and post-deployment checks

| Delivery stage | Issue / PR / run / release ID | Version | Actual outcome |
|---|---|---|---|
| Teammate review | | | |
| CI and staging integration | | | |
| Reviewed main release | | | |
| GCP deployment | | | |
| Changed behavior after deployment | | | |
| Preserved Sprint 1 domain/access path after deployment | | | |

Use the normal product workflow. State the actual result, not only a green status icon. Use synthetic accounts and transactions. Supply safe test-account credentials through the private course handoff only; never include real passwords, tokens or production secrets in the report or Git.

## Part C — Objective engineering metrics (15 points)

Use five dated measures. For every row, state definition, product/repository scope, snapshot or observation window, value, and inspectable evidence source. Keep windows comparable and percentages reproducible.

| Metric | Definition and scope | Window / snapshot time | Value | Source / evidence ID |
|---|---|---|---|---|
| Completed Issues | | | | |
| Merged PRs | | | | |
| Automated test results | | | | |
| UAT defects opened/resolved | | | | |
| CI run outcomes | | | | |

Embed compact source lists or result summaries so at least two values can be reconciled without relying only on an external link. State numerator and denominator for percentages; a supported zero is valid. Exclude unrelated repositories and stale test runs.

**Evidence-based action (maximum 100 words):** identify one concrete risk/problem shown by these measures and the next action, owner or milestone. Do not treat count size as quality.

## Part D — Release readiness and retrospective (10 points)

State **READY** or **NOT READY** for the maintained Sprint 1 scope, including the team-agreed change and previously accepted behavior that must remain. This is not a declaration that all three sprints are complete.

| Readiness area | Current status / version | Evidence | Owner and next action |
|---|---|---|---|
| Changed behavior and preserved Sprint 1 paths | | | |
| Defects by severity/status and independent retests | | | |
| Automated and selected user-test results, including failures/skips | | | |
| Technical debt (separate from defects and unfinished required work) | | | |
| Configuration, secrets and data/migration compatibility | | | |
| Documentation, run instructions and deployed revision/smoke status | | | |
| READY / NOT READY decision and reason | | | |

| Retrospective question | One or two evidence-based sentences |
|---|---|
| What helped? | |
| What hurt? | |
| What will change for the final release? | |

## Contributions, AI use and limitations

Record both students' actual contributions and peer-review participation. Include the required AI-use declaration and known limitations once. Do not claim equal contribution by inference from commit counts.

## Supporting evidence in the same PDF

Appendices, if needed, remain part of this one PDF. Include only readable material used in the rubric: team-agreed request, old/new contract excerpts, teammate review, relevant test setup/assertions/output, code diff, regression summaries, release/deployment checks and compact metric source lists. Use evidence IDs and internal page references. Do not append the whole source repository or unchanged documents.

## Final submission check

- [ ] One self-contained team PDF submitted through LEB2; Parts A–D and page/evidence index are complete.
- [ ] Old behavior existed in the identified Sprint 1 reference; both students agreed on a substantive, non-trivial change. Instructor/TA approval is not required under the spec-sheet announcement.
- [ ] Updated contract/STS and teammate review predate implementation.
- [ ] Changed test fails on the actual pre-change implementation for the intended reason, then passes after the change.
- [ ] Relevant regression, teammate review, CI, staging, main release, deployment and post-deployment checks are tied to identified versions.
- [ ] Five metrics have definitions, time windows and sources; at least two have embedded reconcilable source evidence; interpretation is at most 100 words.
- [ ] Readiness is explicitly for the maintained Sprint 1 scope; defects, debt, unfinished requirements, failures and skips are distinguished honestly.
- [ ] Three brief retrospective answers, both contributions, AI-use declaration and known limitations are included.
- [ ] Safe synthetic test-account credentials were supplied through the private course handoff; the assessed deployment and public repository remain available through grading.
- [ ] No real passwords, tokens, production secrets or real financial data appear in the PDF or Git. No video is required for Lab 7.
