# Testing, security and quality

All executed tests with real results are in `docs/tests.csv`. The test cases were designed with
AI help (`ai/exchange-03.md`) and then **executed by me**; result columns were filled only after
execution.

## Traceability (acceptance criterion → test → result)

| AC | Requirement | Story | Test(s) | Result |
| --- | --- | --- | --- | --- |
| AC-01 | FR-02 | US-01 | T-01, T-20 | PASS |
| AC-02 | FR-02 | US-02 | T-02 | PASS |
| AC-03 | FR-02 | US-02 | T-03 | PASS |
| AC-04 | FR-03 | US-03 | T-04 | PASS |
| AC-05 | FR-03 | US-03 | T-05 | PASS |
| AC-06 | FR-04 | US-04 | T-06 | PASS |
| AC-07 | FR-05 | US-04 | T-07 | PASS |
| AC-08 | FR-11, NFR-01 | US-05 | T-08, T-24, T-25 | PASS |
| AC-09 | FR-09 | US-06 | T-09 | PASS |
| AC-10 | FR-09, FR-10 | US-06 | T-10, T-11 | PASS |
| AC-11 | FR-07 | US-07 | T-12 | PASS |
| AC-12 | FR-12 | US-08 | T-13 | PASS |
| AC-13 | NFR-03 | US-09 | T-14 | PASS |
| – | NFR-03 | – | T-15 | PASS |
| – | NFR-05, NFR-08 | – | T-16, T-18, T-19, T-21 | PASS |
| – | NFR-08 (other browsers) | – | T-17 Safari/Firefox | NOT RUN: only Chromium-based browsers (Chrome, Claude in-app browser) were tested by me; the manual tester’s browser was not recorded |
| – | Usability | – | T-26 manual test | PASS |
| – | NFR-08 (no JavaScript) | – | T-27 | PASS |
| – | Deployment integrity | – | T-28 | PASS |
| – | NFR-06 | – | T-22, T-23 | PASS |

Test categories covered: navigation (T-06, T-07), three-language switching (T-01..T-05, T-20),
responsive layouts (T-08, T-24), links (T-12), forms (T-09..T-11), accessibility (T-14, T-15),
browser compatibility (Chromium only; T-17 Safari/Firefox not run), error handling (T-13, T-16), deployed-site checks (T-13, T-18..T-20,
T-22), security (T-11, T-19, T-21), performance (T-22, T-23).

## Automated checks

1. **`tools/check_site.py`** (Python, standard library) — 60 checks: dictionary JSON validity, key
   parity and no empty/untranslated values for kk/ru/en, Kazakh letters present, metadata
   (`charset`, viewport, title, `html lang`), the grading markers (`data-testid`, `data-section`,
   menu button), alt text, local links and assets exist, no `http://`, `rel="noopener noreferrer"`,
   no `innerHTML`/`eval`/`javascript:`, no secrets, no e-mail or phone number, one `<h1>`, labels for
   every field, 10 subjects, no unused keys, HTTPS redirect rule and security headers, size < 150 KB.
   Output of the release run: `docs/evidence/automated-check.txt` (60/60 PASS).
2. **Mutation test of the checker** (after review finding R-03): in a copy of `src/` I deleted the
   RewriteRule, removed `noreferrer`, added `innerHTML +=` and an e-mail address. The improved
   checker reported exactly these 4 FAILs (the old version reported none of the first three).
3. **Scripted browser tests** (JavaScript run in the Claude in-app Chromium browser): language
   switching compared every `[data-i18n]` element with the dictionary (T-01..T-03), storage and
   `?lang=` (T-04, T-05), `scrollWidth` at 375 and 320 px (T-08), form validation and injection
   attempts (T-09..T-11), link attributes (T-12), real Tab/Enter/Escape key presses (T-14).
4. **Headless Chrome screenshots** of all three languages at 1280 and 375 px:
   `docs/evidence/screenshots/local-*.png` and, after deployment, `hosted-*.png`.
5. **Secret scan** of the full git history (T-21): `docs/evidence/t21-secret-scan.txt`.

## Manual user testing

| Item | Details |
| --- | --- |
| Tester | A friend of mine (first name withheld for privacy, initial N.), not involved in the project |
| Date | 5 December 2026, after deployment (his feedback message is timestamped 19:24) |
| Environment | The live site https://tsis01-24b03166.free.je/ on his own device; the exact device/browser was not recorded |
| Task given | Open the link, switch ҚАЗ / РУС / ENG, open the menu and go to Projects, find the completed subjects, press the form button with empty fields, look around freely |
| Evidence | His written feedback (screenshot): `docs/evidence/manual-test-feedback.png`; test row T-26 |
| Result | He reported that everything works, every step is thought through, the site looks good and he found no problems. The link he sent back ended at `?lang=ru#privacy`, showing he used the Russian version and reached the last section. |
| Defects found | None reported. |
| Observation | The URL he shared contained `?i=1`, a parameter added by InfinityFree's browser check. The language and section anchor still worked, so no change was needed. |

Honest limitation of this test: one tester, feedback in free text, device not recorded, so it is
weaker evidence than a structured usability test. The structured checks are the automated and
scripted tests above.

## Defects and corrections

| ID | Found by | Description | Fix | Commit | Re-test |
| --- | --- | --- | --- | --- | --- |
| D-01 | Me, browser test T-11 | A 2000-character Kazakh/Russian message produced a 9903-character GitHub URL (limit ≈ 8 KB), so the form would fail. | Message limit 1000 characters everywhere (worst case URL 7045), plus an 8000-character guard with a translated error. Debugged with AI (`ai/exchange-04.md`). | `ffe3784`, `a14bc5d` | T-11 PASS |
| D-02 | Me, test T-08 at 320 px | The Russian heading «Конфиденциальность» was wider than a 320 px screen → 8 px horizontal scroll. | `overflow-wrap: anywhere; hyphens: auto` on headings. | see `git log --grep D-02` | T-08 PASS |
| D-03 | Review R-03 | Checker passed although the HTTPS rule could be missing (matched a comment). | Stronger checks + mutation test. | `efc12d7` | 60/60 |
| D-04 | Review R-11 | A `?lang=` link was not remembered for the next visit. | Store the language from a valid `?lang=` on first load. | `866a455` | T-05 PASS |
| D-05 | My review of the first output | 404 page broke at nested missing URLs (relative paths); GitHub trademark logo used as "own icon". | Root-relative paths, own icon (`ai/exchange-05.md`). | `e2125b1` | T-13 PASS |
| D-06 | Me, hosted re-check after updating `index.html` and `i18n.js` | The browser kept the old `js/i18n.js` from its cache (7-day `mod_expires` rule from R-09) while the new `index.html` was loaded, so the new project-role line stayed in English in kk/ru for returning visitors. | Version query `?v=1.0` on all CSS/JS URLs in both pages; AGENTS.md now requires bumping it on every deploy. | see `git log --grep D-06` | T-28 |
| – | Manual tester (T-26) | No defect reported. | – | – | – |

Test-procedure problems (not product defects), recorded honestly: the first T-02 run measured the
heading during smooth scrolling and the first T-04 run read the page before `app.js` executed;
both were repeated with a corrected procedure and passed without code changes.

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Topic | How it is handled | Evidence |
| --- | --- | --- |
| HTTPS | InfinityFree SSL certificate on the subdomain; `.htaccess` 301-redirects HTTP to HTTPS; `Strict-Transport-Security` header; all links and assets are relative or `https://`. | T-18, T-19, checker |
| Security headers | CSP `default-src 'self'` (no inline scripts/styles needed), `X-Content-Type-Options`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`, HSTS. | `src/.htaccess`, T-19 |
| Input validation | Client-side length rules (name 2–60, subject 3–100, message 10–1000) with localized messages; URL length guard; values only written with `textContent` and encoded with `URLSearchParams`; `?lang=` checked against a whitelist. No server-side input exists. | T-09, T-11, T-16 |
| Secrets | None exist: no API keys, no backend. Hosting and GitHub credentials are never written to files; `.gitignore` for local config; history scan clean. | T-21 |
| Authentication | Not used (`has_auth: false`); therefore no private content is published. | `submission.json` |
| Graceful failure | English fallback text without JavaScript; menu button hidden without JS; unknown language codes ignored; blocked `localStorage` caught with try/catch; custom 404 page; form shows a fallback link if the pop-up is blocked. | T-13, T-16 |
| Backup | Source of truth is the public GitHub repository (every change committed, release tag `v1.0`); a local clone exists on my laptop; the hosted copy can be rebuilt from `src/` at any time. | `git log`, tag |
| Privacy | No trackers, no cookies from the site, no third-party requests. | T-22, privacy section |
