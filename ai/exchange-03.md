---
id: 3
date: 2026-12-05
tool: Claude Code — subagent (general-purpose) started from the main Claude Code session
model: Claude Opus 5.5 (model alias "opus")
stage: testing
---
## Prompt summary

Asked an agent to design a test plan (read-only) that maps every acceptance criterion
AC-01..AC-13 to at least one concrete, executable test in the exact `docs/tests.csv` format,
covering all categories the assignment demands (navigation, languages, responsive, links, forms,
accessibility, compatibility, error handling, deployed site, security), with result columns left
empty so that only real execution fills them, and to point out ambiguous criteria.

## Exact prompt

```
Testing task for a static three-language personal website (repository root: /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668). Read only these files: docs/requirements.csv (AC-01..AC-13), docs/01_requirements.md (NFRs), AGENTS.md, src/index.html, src/js/app.js, docs/03_design.md. Do not edit or create any file and do not run git — answer in text only.

The course requires: a requirements traceability table mapping EVERY acceptance criterion to at least one test, and at least 12 executed tests covering navigation, three-language switching, responsive layouts, links, forms, accessibility, browser compatibility, error handling and deployed-site checks, plus security checks (HTTPS, input validation, secrets).

Produce a test plan as CSV rows with exactly this header (it is a fixed grading format):
test_id,ac_id,category,steps,expected,actual,result,date,evidence,fix
Rules: test_id T-01, T-02 … in order; ac_id is one AC id or empty for extra checks; category is one word from: navigation, language, responsive, links, form, accessibility, compatibility, error, deployment, security, performance; steps and expected must be concrete and executable by a person or by JavaScript in a browser (mention exact data-testid selectors, viewport widths and URLs such as ?lang=kk); leave actual, result, date, evidence and fix EMPTY (they will be filled only after real execution); quote any field that contains a comma. Aim for 18–22 tests. Every AC-01..AC-13 must appear at least once. Include: no horizontal scroll at 375 px; keyboard-only path; HTML-special characters in the form are not executed; 404 page; deployed site over HTTPS with no mixed content; http:// redirects to https://; Kazakh letters render on the hosted site; Safari or Firefox check; no secrets in the git history; page weight.

After the CSV, list in one short paragraph any acceptance criterion you think is ambiguous or untestable as written.
```

## Complete response

The complete response (22-row CSV plus the paragraph on ambiguous criteria) is stored verbatim in
`docs/evidence/test-plan-ai-response.md`.

## Output used

- All 22 test cases became the basis of `docs/tests.csv` (same IDs T-01..T-22). I executed them
  myself and filled `actual`, `result`, `date`, `evidence` and `fix` only after execution.
- The JavaScript one-liners (e.g. comparing every `[data-i18n]` element with `I18N.kk`) were used
  as the automated part of the language tests.

## Problems found

- Steps assume `python3 -m http.server 8000`; I ran the local tests on port 8765. Changed in the
  executed version.
- T-15 expects a Lighthouse score; Lighthouse was not available in the in-app browser, so I
  replaced it with scripted checks (landmarks, one h1, alt text, contrast values from the CSS
  tokens) and a manual keyboard pass, and wrote down that Lighthouse was not run.
- The deployed-site tests T-13, T-18..T-20, T-22 could only run after upload; they were executed
  on the live site. T-17 (Safari/Firefox) was **not executed**: I tested only in Chromium-based
  browsers, and this is recorded as a limitation.
- Ambiguity notes were valid: AC-04 "reload" passes trivially because `?lang=` stays in the URL,
  so the test opens the bare URL instead (accepted). AC-06 wording "3rd year (since 2024)" does
  not match the page exactly; the test checks the facts, not the exact string.

## Changes made

- Adjusted ports, replaced Lighthouse with scripted checks, executed and recorded results.
- AC-04 test changed to open the bare URL without `?lang=` (as the agent suggested).

## Verification sources

- Real execution in the Claude in-app browser (Chromium) at 320–1920 px, headless Chrome with
  device emulation, the live site, the manual tester's feedback (T-26) and a git history scan
  (see `docs/04_testing.md`).
