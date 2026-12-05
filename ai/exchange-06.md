---
id: 6
date: 2026-12-05
tool: Claude Code — subagent (general-purpose) started from the main Claude Code session
model: Claude Opus 5.5 (model alias "opus")
stage: review
---
## Prompt summary

Read-only agentic code review of the whole website against requirements, security,
accessibility and maintainability, with the repository instructions, requirements, design and
privacy documents as context, and a fixed output format (max 12 verified findings with file:line,
fix and severity). Decisions on every finding are in `docs/05_ai_review.md` (R-01..R-12).

## Exact prompt

```
Code review task (read-only). Repository root: /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668. Do not edit any file and do not run git commands that change anything (git log / git show are fine).

Context you must read first: AGENTS.md (scope, conventions, acceptance criteria), docs/requirements.csv (FR-01..FR-12, NFR-01..NFR-08, AC-01..AC-13), docs/03_design.md (architecture and decisions DD-01..DD-04), docs/02_content_privacy.md (what may be public). Then review every file in src/ (index.html, 404.html, .htaccess, css/style.css, js/i18n.js, js/app.js, img/*.svg) and tools/check_site.py.

Review the code against four areas and be concrete:
1. Requirements: does the code satisfy each FR/NFR/AC? Name any gap with its ID.
2. Security: HTTPS redirect, Content-Security-Policy and other headers in .htaccess (would they break anything on the page, e.g. inline styles or scripts?), handling of user input in the form and of the ?lang= parameter, external links, secrets, anything sent to third parties.
3. Accessibility: landmarks, heading order, labels and error association (aria-describedby / aria-invalid / live regions), focus management, colour contrast of the CSS custom properties (compute ratios for text/background pairs you find), reduced motion, language attributes on mixed-language content.
4. Maintainability: duplication, naming, dead code or unused CSS/keys, comments, the checker script's blind spots.

Also check the privacy rule: no phone, address, grades, e-mail, documents or invented claims in the content.

Output format: a numbered list of findings, at most 12, most important first. For each: ID (F-01…), area, file:line, the problem, a concrete suggested fix (code snippet if short), and severity (high/medium/low). Then one line "Things that are fine" with what you checked and found no problem. Only report findings you verified by reading the code; mark anything uncertain as "uncertain".
```

## Complete response

## Code review: tsis01-24B031668 (read-only)

I made no edits. I ran `python3 tools/check_site.py src` and it passed 51/51, which is part of why the checker's blind spots matter (F-03). I worked out every contrast ratio with the WCAG relative-luminance formula.

1. **F-01, Security (NFR-05), `src/.htaccess`:22-28.** No `Strict-Transport-Security` header. The 301 redirect only helps after a first plain-HTTP request has gone out, so that request can still be downgraded. The header set has no HSTS, and the checker would not notice. Fix: add `Header always set Strict-Transport-Security "max-age=31536000"` (browsers ignore it over HTTP, so it is safe behind InfinityFree's proxy). Do not add `preload` unless you own the domain. Severity: **medium**.

2. **F-02, Privacy / docs consistency, `src/index.html`:187, :243 and `src/js/app.js`:11.** The site links to `github.com/ImangaliB/tsis01-24B031668`, which puts the student ID in hrefs on the site, in the browser status bar and on the GitHub issue page the form opens. `docs/02_content_privacy.md` says the student ID "Appears only in the repository name and submission form… not shown on the website". Separately, the site says "KBTU · Almaty" (`i18n.js`:20, :23, :29). The privacy doc lists "city of residence" as omitted. That line is about the university's city, so it is uncertain whether it breaks the rule, but a reader will take it as where you live. Fix: either update the privacy table to say the ID appears in the repository URL linked from the site and that Almaty is the university's location, or point the form at a repository without the ID. Severity: **medium**.

3. **F-03, Maintainability (checker blind spots), `tools/check_site.py`.**
   - **:181-182** The ".htaccess forces HTTPS" check only looks for the substring `https`. The comment `# --- Force HTTPS ---` satisfies it, so deleting the RewriteRule would still pass. No security header is checked.
   - **:139** It checks for `noopener` only, but AC-11 requires `noopener noreferrer`.
   - **:175** The `\.(innerHTML|outerHTML)\s*=` regex misses `innerHTML +=`. It also misses `new Function(`, string `setTimeout(`, and `javascript:` URLs.
   - **No privacy scan** for NFR-04 (e-mail or phone regex), and none for the student ID.
   - **No structural checks** for AC-07 (10 subjects), a single `<h1>`, heading order, or that every input has a `<label for>`.
   - **No unused-key check.** I scanned by hand and there are no unused keys today.

   Fix, for example:
   ```python
   ht = read(os.path.join(SRC, ".htaccess"))
   check(".htaccess redirects to https", re.search(r"^\s*RewriteRule .*https://", ht, re.M))
   for h in ("Content-Security-Policy", "X-Content-Type-Options", "Strict-Transport-Security"):
       check(f".htaccess sets {h}", h in ht)
   if a.get("target") == "_blank" and not {"noopener", "noreferrer"} <= set(a.get("rel", "").split()): ...
   r"\.(inner|outer)HTML\s*\+?=|insertAdjacentHTML|document\.write|eval\(|new Function"
   check("no e-mail/phone", not re.search(r"[\w.+-]+@[\w-]+\.[a-z]{2,}|\+?7[\s(-]*7\d{2}", all_text))
   ```
   Severity: **medium**.

4. **F-04, Maintainability (AGENTS.md "colours only through custom properties"), `src/css/style.css`.** Colours are hard-coded at :81, :86, :140, :280, :281 (`#fff`), :424 (`#8a8f98`) and :430 (`#6b7079`). Two contrast comments are also wrong: :14 says error is "6.3:1 on white" when it is 7.32:1, and :9 says muted is "7:1 on --bg" when it is 6.93:1. Fix: add `--on-accent: #fff; --field-border: #8a8f98; --placeholder: #6b7079;` to `:root`, use them, and correct the comments. Severity: **low-medium**.

5. **F-05, Accessibility (NFR-03 / WCAG 3.1.2), `src/js/i18n.js` (ru/kk values).** Russian and Kazakh strings contain English phrases, for example:
   - `edu.school.title` "Школа Iqanat High School of Burabay"
   - `proj.market.title` "Student Marketplace"
   - `form.ok` / `contact.notice` «Submit new issue» / «New issue»

   Because `applyTexts` writes plain `textContent`, these can't carry `lang="en"`, so screen readers say them with a Russian or Kazakh voice. Fix: for whole-value proper names, add `lang="en"` to the element in the HTML (for example `<h3 ... data-i18n="proj.market.title" lang="en">`). For mixed strings, split the English part into its own `<span lang="en" data-i18n="...">`. Severity: **low**.

6. **F-06, Accessibility, `src/js/app.js`:290-292 and `src/index.html`:218, 227, 236.** An error that appears on `blur` is not announced. The `.field-error` elements are not live regions, so a screen-reader user who has already tabbed to the next field hears nothing. On submit it works, because focus moves to the first invalid field and `aria-describedby` is read, and the summary is in `role="status"`. Fix: add `aria-live="polite"` to each `<p class="field-error">`. Severity: **low**.

7. **F-07, Requirements (NFR-08 / FR-11) and CSP interaction, `src/js/app.js`:17, `src/css/style.css`:161 and `src/index.html`:12.**
   - The `.js` class is added by a deferred script. On a phone the full nav renders expanded first, then collapses: a visible flash and layout shift.
   - Without JavaScript the menu button is still shown but does nothing.
   - An inline `<script>` in `<head>` would fix the flash, but `script-src 'self'` blocks it.

   Fix: load a tiny non-deferred external file `js/early.js` containing `document.documentElement.classList.add('js');` before the stylesheet. Add `html:not(.js) .menu-btn { display: none; }`. Severity: **low**.

8. **F-08, Maintainability, `src/index.html`:15-60 vs `src/404.html`:16-61; `app.js`:11 vs `index.html`:243; `app.js`:119, :200 vs `style.css`:500.**
   - The header and nav, about 45 lines, are copied between the two pages.
   - The issue URL is defined twice, and the GitHub profile URL appears three times.
   - The 900 px breakpoint is hard-coded in JS twice as well as in CSS.
   - `captureAnchor` queries `.site-header` three times.

   Fix: in `app.js`, read the issue URL once with `var ISSUE_URL = statusLink.getAttribute('href');`. Cache `var header = document.querySelector('.site-header')`. Define `var DESKTOP_MQ = '(min-width: 900px)'` once and use `matchMedia(DESKTOP_MQ).matches` instead of `innerWidth < 900`. Note the header duplication as accepted in the design doc. Severity: **low**.

9. **F-09, Maintainability / docs drift, `docs/03_design.md`:48 vs `src/.htaccess`.** The design doc says `.htaccess` handles "caching", but it has no `Expires` or `Cache-Control` rules. Separately, `body class="page-404"` (`404.html`:15) is never used in CSS. Fix: add `mod_expires` rules (for example `ExpiresByType text/css "access plus 7 days"`) or remove "caching" from the doc. Remove the unused class or style it. Severity: **low**.

10. **F-10, Robustness, `src/js/app.js`:85.** `document.title = t(...)` has no `typeof` guard, unlike lines 73 and 81. A missing title key would set the tab title to "undefined". Fix: `var v = t(key); if (typeof v === 'string') { document.title = v; }`. Severity: **low**.

11. **F-11, Requirements (FR-03), `src/js/app.js`:151-155.** When the language comes from `?lang=` on first load (`initial: true`), it is neither stored nor normalised in the URL. Opening `/?lang=kk` and then visiting `/` falls back to the browser language instead of remembering kk. AC-05 still holds. FR-03 ("remembered between visits") only holds after a button click. Fix: `if (fromUrl()) { store(current); }` in the initial path. Severity: **low**.

12. **F-12, Privacy (form), `src/index.html`:214.** `autocomplete="name"` invites the browser to fill in the visitor's full legal name, which then becomes public in a GitHub issue. The notice does warn that messages are public. Fix: `autocomplete="nickname"` and the label "Name or nickname" in all three languages. Severity: **low**.

**Things that are fine:**
- **Requirements:** FR-01, FR-02, FR-04 to FR-10 and FR-12 are present. AC-01 to AC-07, AC-09, AC-10 and AC-12 are met in code. All 10 subjects are listed. kk/ru/en key parity holds and no keys are unused. Language buttons have `lang`, `aria-pressed` and `data-testid` on both pages.
- **`?lang=` handling:** values are lower-cased, checked against a whitelist, and fall back to English. Only whitelisted codes go into `encodeURIComponent`.
- **Safe DOM writes:** text is written with `textContent` and `setAttribute` only. The issue URL is built with `URLSearchParams`, with a length cap.
- **CSP:** it won't break the page. There are no inline `<script>`, `style=` attributes or JS-set styles. SVGs are same-origin. The form never submits, so `form-action 'self'` is fine.
- **HTTPS redirect:** the logic is correct (two ANDed conditions, which handles the proxy), and the headers use `always`, so they also apply to the 404 page.
- **Links, secrets, third parties:** all external links are `https`, `_blank` and `noopener noreferrer`. There are no secrets, no third-party requests and no e-mail, phone, grades or documents. Content is truthful ("no competition awards yet", team project labelled as such).
- **Accessibility structure:** landmarks, the skip link as the first focusable element, one `<h1>`, heading order h1 > h2 > h3, labels tied to inputs with `for`, `aria-invalid` and `aria-describedby` on fields, a `role="status"` summary, focus moved to the first invalid field, visible `:focus-visible`, menu `aria-expanded`/`aria-controls`, and Escape closing the menu and returning focus.
- **Reduced motion:** respected in both CSS and JS.
- **Contrast:** every text pair passes AA.
  - text on bg 15.25:1
  - muted on bg 6.93, on white 7.5, on header bg 6.4
  - accent on bg 5.92, on white 6.41, on header bg 5.47, on accent-soft 5.41
  - white on accent 6.41, on accent-strong 9.48
  - accent-strong on accent-soft 8.01
  - error on white 7.32
  - placeholder 4.98
  - input border 3.25 (non-text)
  - Uncertain: the unpressed language and menu button borders (`--line` on white) are only 1.45:1. Their text labels identify them, so this likely isn't a 1.4.11 failure.
- **Size:** 82.4 KB, under the 150 KB limit.

## Output used

Findings F-01, F-03 … F-11 were accepted, F-02 corrected and F-12 rejected — see the table in
`docs/05_ai_review.md` (R-01..R-12 map 1:1 to F-01..F-12) with commits `f399f41`, `a983479`,
`659dbef`, `55e0f4b`, `866a455`, `efc12d7`, `fce5291`.

## Problems found

- F-02 offered "point the form at a repository without the ID" — this would conflict with the
  required repository name; I used the documentation fix instead.
- F-05's suggestion to split mixed strings into separate spans would break sentence structure in
  three languages; applied only to the whole-value English title.
- The agent's line numbers were from before my fixes; I re-located each line myself.

## Changes made

Listed per finding in `docs/05_ai_review.md`; the checker grew from 51 to 60 checks.

## Verification sources

- Re-read of every cited line; mutation test of the checker (4 expected FAILs).
- Browser re-test after fixes (T-01..T-16 in `docs/tests.csv`), no console errors.
- WCAG 2.1 contrast formula for the colour values.
