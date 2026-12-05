# AI workflow and agentic review

## Tools and models used

| Stage | Tool | Model | Record |
| --- | --- | --- | --- |
| Planning | Claude Code (Claude desktop app, Code tab) — main session | Claude Opus 5.5 (`claude-opus-5-5`) | `ai/exchange-01.md` |
| Implementation (first version) | Claude Code subagent (general-purpose) | Claude Opus 5.5 (alias `opus`) | `ai/exchange-02.md`, `docs/evidence/initial-prompt.txt`, `docs/evidence/first-output/` |
| Testing (test plan) | Claude Code subagent | Claude Opus 5.5 | `ai/exchange-03.md` |
| Debugging (D-01) | Claude Code subagent | Claude Opus 5.5 | `ai/exchange-04.md` |
| Refactoring | Claude Code subagent | Claude Opus 5.5 | `ai/exchange-05.md` |
| Review | Claude Code subagent | Claude Opus 5.5 | `ai/exchange-06.md` (this document) |

The vibe-coding platform is **Claude Code**; no paid subscription beyond what I already use was
bought. All prompts are saved verbatim.

## Context given to the agent

Context engineering instead of vague prompts — every agent prompt included:

- **Requirements:** `docs/requirements.csv` and `docs/01_requirements.md` with stable IDs
  (FR-xx, NFR-xx, AC-xx) that the agent had to cite.
- **Repository map and conventions:** `AGENTS.md` (scope, file map, commands, coding conventions,
  definition of done) — every prompt started with "Read AGENTS.md first".
- **Design and constraints:** `docs/03_design.md` (architecture, DD-01..DD-04), the privacy
  classification in `docs/02_content_privacy.md`, hosting limits (static InfinityFree, no build).
- **Relevant files only:** the prompt named the exact files to read/edit and forbade touching
  others or running git, so every change could be reviewed as a diff.
- **Verification hook:** "run `python3 tools/check_site.py src`" as the agent's own acceptance test.

For the review the agent got: AGENTS.md, requirements.csv, 03_design.md, 02_content_privacy.md,
all of `src/` and the checker, plus four review areas (requirements, security, accessibility,
maintainability) and a fixed output format. The exact prompt and full response are in
`ai/exchange-06.md`.

## Review findings

I verified every finding myself before deciding (reading the cited lines, re-computing, or
testing in the browser). Decisions: **10 accepted, 1 corrected, 1 rejected.**

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Add `Strict-Transport-Security` header; the redirect alone leaves the first plain-HTTP request open to downgrade (F-01). | accepted | Verified: no HSTS in `.htaccess`. Cheap, safe behind the proxy, supports NFR-05. No `preload` because I do not own the domain. | `f399f41`, `src/.htaccess`; checker check ".htaccess sets Strict-Transport-Security"; T-19 |
| R-02 | Student ID is visible in the repository/issue URLs although the privacy doc says it is not shown; "Almaty" may be read as home city (F-02). Suggested either changing the docs or pointing the form to another repository. | corrected | The finding is right, but I did not move the form to another repository: the repository name `tsis01-<StudentID>` is required by the course and a student ID is not a credential. I corrected the privacy classification instead and stated that Almaty is the university's city. | `fce5291`, `docs/02_content_privacy.md` |
| R-03 | Checker blind spots: `.htaccess` check matched the word "https" in a comment, `noreferrer` not checked, `innerHTML +=` missed, no privacy / h1 / label / 10-subjects / unused-key checks (F-03). | accepted | Verified by a mutation test: after deleting the RewriteRule, removing `noreferrer` and adding `innerHTML +=` and an e-mail, the old checker still passed; the new one reports 4 FAILs. | `efc12d7`, `tools/check_site.py`; 60/60 checks on `src/`, mutation log in `docs/04_testing.md` |
| R-04 | Hard-coded colours (`#fff`, `#8a8f98`, `#6b7079`) break the "colours only through custom properties" convention; two contrast comments were wrong (F-04). | accepted | Verified with grep and by recomputing ratios (muted 6.93:1, error 7.32:1). | `a983479`, `src/css/style.css` (`--on-accent`, `--field-border`, `--placeholder`) |
| R-05 | English proper names inside ru/kk text should carry `lang="en"` for screen readers (F-05). | accepted | Applied to the whole-value English title "Student Marketplace". For mixed strings (school name, «New issue») I kept one dictionary value per text to avoid splitting sentences; noted as a limitation. | `55e0f4b`, `src/index.html` (project title `lang="en"`) |
| R-06 | Field errors shown on blur are not announced; add `aria-live="polite"` (F-06). | accepted | Verified: `.field-error` had no live region. | `55e0f4b`, `src/index.html`; T-14 |
| R-07 | Mobile nav flashes open before the deferred script adds `.js`; without JS the menu button does nothing (F-07). | accepted | Reproduced the flash risk by reading the load order. Added non-deferred external `js/early.js` (inline script is blocked by our own CSP) and `html:not(.js) .menu-btn { display: none; }`. | `659dbef`, `a983479`, `src/js/early.js`, `src/css/style.css`; T-27 (JS disabled) |
| R-08 | Duplication: issue URL defined in JS and HTML, `.site-header` queried 3×, 900 px breakpoint hard-coded in JS (F-08). | accepted | Issue URL now only in `index.html` (`data-issue-url`), header cached, breakpoint in one `DESKTOP_MQ` constant. Header markup duplication between the two pages is accepted (no build step, DD-02). | `866a455`, `src/js/app.js`; T-10 re-run (same URL generated twice) |
| R-09 | Design doc mentions caching but `.htaccess` had none; unused `page-404` class (F-09). | accepted | Added `mod_expires` rules; removed unused class. Side effect found later on the live site: cached old `i18n.js` after an update (D-06), fixed with `?v=` versioned URLs. | `f399f41`, `659dbef` |
| R-10 | `document.title` set without a `typeof` guard (F-10). | accepted | One-line robustness fix. | `866a455`, `src/js/app.js` |
| R-11 | A language opened from a `?lang=` link is not remembered for the next visit (F-11), weakening FR-03. | accepted | Verified: initial path did not call `store()`. Now a valid `?lang=` on first load is saved. | `866a455`; T-05 |
| R-12 | Change `autocomplete="name"` to `nickname` and relabel "Name or nickname" so browsers do not auto-fill a legal name that becomes public on GitHub (F-12). | rejected | The visitor sees the complete issue text on GitHub and submits it themselves; the form already warns in all three languages that the message will be public; autofill only suggests and does not submit. Changing the label in three languages adds translation work with little privacy gain. | `src/index.html` unchanged; `contact.notice` in `src/js/i18n.js`; T-10 |

## What I learned from the review

- The agent's checker critique (R-03) was the most valuable: my own automated test was weaker than
  it looked, and a mutation test proved it.
- I did not accept findings blindly: R-02 offered two fixes and I chose the one that respects the
  course rules; R-12 was rejected with a reason.
