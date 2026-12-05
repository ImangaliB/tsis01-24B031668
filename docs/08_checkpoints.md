# Supervision checkpoints

**Honest statement:** no separate teacher supervision meeting took place for any of the five
checkpoints. I did not receive teacher feedback on intermediate versions. To keep the process
traceable anyway, I treated each checkpoint as a self-review gate: before moving on I checked the
items the checkpoint lists and recorded what changed. The dates and commits below are real; the
"reviewer" for every gate was me (with AI review where stated).

## 01 Requirements

- Teacher meeting: **not held**.
- Self-review on 5 Dec 2026 before any code: scope, exclusions, public/private/omitted content,
  9 user stories with 13 Given/When/Then criteria, prioritised backlog with 2 iterations.
- Evidence: commits "T1: requirements baseline…" and "T2: content inventory…"
  (`docs/01_requirements.md`, `docs/requirements.csv`, `docs/02_content_privacy.md`).
- What changed after the gate: requirements were frozen as the input for the generation prompt;
  later only the privacy classification was corrected (R-02 after the AI review).

## 02 Design

- Teacher meeting: **not held**.
- Self-review on 5 Dec 2026: sitemap, desktop and mobile wireframes, use-case, sequence and
  component diagrams, architecture, language-switching plan, design decisions DD-01..DD-04.
- Evidence: commit "T3: sitemap, wireframes, UML…" (`docs/03_design.md`, `docs/diagrams/`).
- What changed after the gate: decision DD-04 (language buttons never inside the mobile menu) was
  added so the grading script and phone users can always reach them.

## 03 Prototype

- Teacher meeting: **not held**.
- Self-review on 5 Dec 2026 of the first AI-generated version: automated checker 49/51, browser
  test at 375 px and desktop; identified risks (URL length, 404 paths, trademark icon, untranslated
  school name).
- Evidence: `docs/evidence/first-output/`, `docs/evidence/initial-prompt.txt`, `ai/exchange-02.md`.
- What changed after the gate: school name localized, D-01 fixed (`ai/exchange-04.md`), refactoring
  of the 404 page and icon (`ai/exchange-05.md`).

## 04 Quality

- Teacher meeting: **not held**.
- Self-review on 5 Dec 2026: traceability AC → test, executed tests, defects D-01..D-05, agentic
  review (10 accepted, 1 corrected, 1 rejected), checker extended to 60 checks.
- Evidence: `docs/04_testing.md`, `docs/tests.csv`, `docs/05_ai_review.md`, `ai/exchange-06.md`.
- What changed after the gate: HSTS and caching, colour tokens, aria-live errors, early.js,
  remembered `?lang=` links, D-02 heading wrap at 320 px.

## 05 Launch

- Teacher meeting: **not held**; a short demonstration can be given at the defence.
- Self-review on 5 Dec 2026: public URL https://tsis01-24b03166.free.je/ tested over HTTPS in kk,
  ru and en on desktop and mobile; manual test with another person (T-26); release tag `v1.0`.
- Evidence: `docs/06_deployment.md`, hosted screenshots, `docs/07_reflection.md`,
  `submission/`.
- What changed after the gate: first upload returned 403 (files not in the root of `htdocs/`) and
  was fixed; my role in the team project (frontend and design) was added to the projects section.
