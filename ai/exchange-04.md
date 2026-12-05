---
id: 4
date: 2026-12-05
tool: Claude Code — subagent (general-purpose) started from the main Claude Code session
model: Claude Opus 5.5 (model alias "opus")
stage: debugging
---
## Prompt summary

Defect D-01 found during my browser testing: a Kazakh/Cyrillic message within the allowed 2000
characters produced a 9903-character GitHub issue URL, which is above GitHub's ~8 KB limit, so
the contact form would open an error page instead of the prefilled issue. I gave the agent the
exact reproduction data, the files involved, the requirement IDs and asked for root cause, the
smallest fix, proof by arithmetic and a list of changed lines.

## Exact prompt

```
Debugging task for a static personal website (repository root: /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668, website in src/). Read AGENTS.md first and follow its conventions.

DEFECT D-01 (found during browser testing on 2026-12-05):
The contact form (src/index.html #contact-form, logic in src/js/app.js, texts in src/js/i18n.js) validates message length 10–2000 characters and then opens https://github.com/ImangaliB/tsis01-24B031668/issues/new?title=...&body=... built with URLSearchParams. Test input: name "Тест Тестов", subject "<script>alert(1)</script> & тема", message = "Сәлем! " repeated to 1995 characters. Result: the generated URL is 9903 characters long. Cyrillic/Kazakh characters take 6 URL bytes each after percent-encoding, so a message within the allowed 2000 characters produces a URL above GitHub's practical request-line limit (~8 KB), and GitHub answers with an error instead of the prefilled issue page. Escaping is fine (no HTML injection).

Your job:
1. Confirm the root cause by reading the code (do not use a browser; reason and, if useful, compute encoded lengths with a short python3 one-liner).
2. Fix it with the smallest change that keeps the requirements (FR-09, AC-09, AC-10 in docs/requirements.csv): the final URL must never exceed 8000 characters for any valid input in any language. Prefer lowering the message limit to a value that is safe even for an all-Kazakh/Cyrillic message at maximum name and subject length, and keep the limit consistent everywhere: RULES in app.js, the maxlength attribute in index.html, the hint and error texts for en, ru AND kk in i18n.js, and the English fallback text in index.html. Also add a defensive check in app.js: if the built URL is still longer than 8000 characters, do not open it; show the existing error styling with a new translated message key form.err.tooLong (add it to en, ru and kk with correct natural Kazakh and Russian).
3. Do not touch any other behaviour, file or folder. Do not run git.
4. Run `python3 tools/check_site.py src` from the repository root and make sure every check passes.

Reply with: root cause in 2–3 sentences, the exact limit you chose and the arithmetic proving the worst-case URL length, a list of every changed line (file:line, before → after), and the checker summary line.
```

## Complete response

```
D-01 is fixed. The checker ends at 49/51 rather than all passing, because of 2 failures that were already there before my edit and are unrelated to D-01. I left them alone because fixing them means changing content outside the defect.

**Root cause:** `RULES` in src/js/app.js and `maxlength` count characters (up to 2000), but the issue URL grows with the percent-encoded UTF-8 bytes. Each Cyrillic or Kazakh letter is 2 bytes, so it becomes 6 URL characters (e.g. `%D3%99`). A message that passes validation can therefore produce a URL of up to about 13,000 characters. GitHub rejects anything over about 8 KB, and nothing checked the URL length before opening it. Python's `urlencode` (same encoding as `URLSearchParams`) reproduces your test case at exactly 9903 characters.

**Limit chosen: message max = 1000.** Worst case is all-Cyrillic/Kazakh input at maximum name (60) and subject (100):
- Base URL is 56, plus `?title=` 7, plus subject 100×6 = 600, plus `&body=` 6, plus `%0A%0A%E2%80%94+` 16, plus name 60×6 = 360. That fixed part is 1045.
- The message adds 1000×6 = 6000.
- Total: 1045 + 6000 = **7045 ≤ 8000** (python-computed: 7045; the old 2000 limit gave 13045).
- 1000 is a round number under the theoretical maximum of (8000 − 1045) / 6 = 1159.
- Scripts with 3-byte characters (e.g. CJK: 9 URL chars each) can still exceed 8000 (10525 at the limits). The new defensive check catches those: the URL is not opened and the translated error is shown. So no URL over 8000 characters is ever opened.

**Changed lines** (line numbers after the edit):
- src/js/app.js:12 (new) → `var MAX_URL_LENGTH = 8000; /* GitHub rejects longer request lines (D-01) */`
- src/js/app.js:251 `message: { min: 10, max: 2000, ... }` → `message: { min: 10, max: 1000, ... }`
- src/js/app.js:323–329 (new, right after `var url = ...`):
    if (url.length > MAX_URL_LENGTH) {
      statusBox.classList.add('is-error');
      showMessage(statusText, 'form.err.tooLong');
      form.elements.message.focus();
      return;
    }
  This uses the existing error styling, and the language switcher re-renders the message because `showMessage` sets `data-i18n`.
- src/index.html:232 `maxlength="2000"` → `maxlength="1000"`
- src/index.html:235 `10–2000 characters` → `10–1000 characters`
- src/js/i18n.js:96 en hint `10–2000 characters` → `10–1000 characters`
- src/js/i18n.js:100 en `...10 to 2000 characters.` → `...10 to 1000 characters.`
- src/js/i18n.js:101 (new) en `"form.err.tooLong": "The message is too long to open on GitHub. Please shorten the text."`
- src/js/i18n.js:215 ru hint `10–2000 символов` → `10–1000 символов`
- src/js/i18n.js:219 ru `...от 10 до 2000 символов.` → `...от 10 до 1000 символов.`
- src/js/i18n.js:220 (new) ru `"form.err.tooLong": "Сообщение слишком длинное, чтобы открыть его в GitHub. Сократите текст."`
- src/js/i18n.js:334 kk hint `10–2000 таңба` → `10–1000 таңба`
- src/js/i18n.js:338 kk `...10-нан 2000 таңбаға дейін.` → `...10-нан 1000 таңбаға дейін.`
- src/js/i18n.js:339 (new) kk `"form.err.tooLong": "Хабарлама GitHub-та ашу үшін тым ұзын. Мәтінді қысқартыңыз."`

No other files were touched and git was not run. Node is not installed, so I could not run a JS syntax check; the checker does load i18n.js and its JS checks pass.

**Checker** (`python3 tools/check_site.py src`): `49/51 checks passed`. The two failures:
- `[FAIL] i18n[ru] has no untranslated (English) values (['edu.school.title'])`
- `[FAIL] i18n[kk] has no untranslated (English) values (['edu.school.title'])`

Both come from `"edu.school.title": "Iqanat High School of Burabay"`, which is identical in en, ru and kk (src/js/i18n.js lines 33, 151 and 269 after the edit). It is a school's proper name. Making these checks pass needs the official Russian and Kazakh forms of that name; inventing them would break the AGENTS.md rule that content must be truthful. The student should supply the official names. Everything else, including all form, JS-safety and size checks, passes.

Per AGENTS.md, a manual browser check in kk, ru and en (375 px and ≥1280 px) and a `docs/tests.csv` update are still needed. I did neither: no browser was allowed, and I did not touch other files.
```

## Output used

- The complete fix (limit 1000 characters everywhere + `MAX_URL_LENGTH` defensive check +
  `form.err.tooLong` in three languages). Commits `ffe3784` and `a14bc5d` (the i18n part of the fix
  landed in `ffe3784` together with the school-name change because both touched `i18n.js`).
- The arithmetic (worst case 7045 characters) is quoted in `docs/04_testing.md`.

## Problems found

- The agent correctly refused to invent official Russian/Kazakh names of my school. I fixed the
  two remaining checker failures myself by keeping the official Latin name and adding a localized
  word around it ("Школа …", "… мектебі").
- The agent could not run JavaScript (no Node.js, no browser), so the fix was unverified at hand-back.

## Changes made

- None beyond the agent's patch; I only made the school-name change described above.

## Verification sources

- Re-ran the same reproduction in the browser (375 px, Kazakh UI) on 2026-12-05:
  - 60 + 100 + 1000 Kazakh letters → URL length **7045**, issue page opened (status "…ашылды").
  - 1001-letter message → blocked by `maxlength`/validation, Kazakh error shown.
  - 60 + 100 + 1000 CJK characters → URL not opened, `form.err.tooLong` shown in Kazakh.
- `python3 tools/check_site.py src` → 51/51 checks passed.
- Test rows T-10/T-11 in `docs/tests.csv`.
