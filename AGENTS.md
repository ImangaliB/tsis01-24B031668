# Agent instructions

Instructions for any AI coding agent (Claude Code, Copilot, Cursor, …) working in this repository.

## Scope

- Personal website of Imangali Bazarbay (KBTU, Information Systems) for Software Engineering TSIS #01.
- Static site only: HTML, CSS, vanilla JavaScript in `src/`. No frameworks, CDNs, web fonts,
  trackers, server code or databases (see design decisions DD-01..DD-04 in `docs/03_design.md`).
- Languages: Kazakh (`kk`), Russian (`ru`), English (`en`). Every user-visible string must exist
  in all three.
- Requirements and acceptance criteria: `docs/01_requirements.md` and `docs/requirements.csv`
  (FR-01..FR-12, NFR-01..NFR-08, US-01..US-09, AC-01..AC-13). Do not add features outside them
  without updating those files.
- Out of scope: login, private content, analytics, e-mail sending, paid services.

## Repository map

```
src/            website exactly as uploaded to InfinityFree htdocs/
  index.html    main page, sections with data-section markers
  404.html      not-found page
  .htaccess     HTTPS redirect, security headers, ErrorDocument
  css/style.css presentation only (design tokens in :root)
  js/i18n.js    window.I18N = { en, ru, kk } — ALL texts live here
  js/app.js     language switcher, mobile menu, contact form, reveal animation
  img/          own SVG artwork (monogram, favicon)
tools/check_site.py   automated checks (run before every commit)
docs/           requirements, design, testing, review, deployment, evidence, diagrams
ai/             AI exchange records (exchange-NN.md)
submission/     final PDFs, PPTX and text files for grading
```

## Commands

```bash
# run the automated checks (Python 3, standard library only)
python3 tools/check_site.py src

# preview locally
python3 -m http.server 8000 --directory src   # then open http://localhost:8000/?lang=kk

# release
git tag v1.0 && git push origin main v1.0
git rev-parse v1.0                            # 40-character SHA for the submission form
```

Deployment: upload the *contents* of `src/` (including the hidden `.htaccess`) into `htdocs/`
with the InfinityFree File Manager, then test `https://<subdomain>/` in kk, ru and en.

## Conventions

- Text: never hard-code visible text in JS; add a key to all three objects in `js/i18n.js` and
  reference it with `data-i18n="section.item"` (text) or `data-i18n-attr="attr:key;attr2:key2"`.
  Keys are lowercase, dot-separated, prefixed by section (`edu.`, `subj.`, `form.` …).
  The English text is also written in the HTML as the no-JavaScript fallback.
- Required markers (grading script): `data-testid="lang-kk|lang-ru|lang-en"` on the language
  buttons of every page, `data-testid="menu"` on the mobile menu button, `data-section` =
  intro, education, subjects, activities, projects, plans, contact, privacy.
- HTML: semantic landmarks, one `<h1>`, headings in order, every `<img>` has `alt`.
- CSS: mobile-first, breakpoint 900 px, colours and spacing only through custom properties.
- JS: no `innerHTML`, `eval` or `document.write`; write text with `textContent`; build URLs with
  `URLSearchParams`. Respect `prefers-reduced-motion`.
- Caching: CSS/JS are cached by browsers for 7 days (`.htaccess`), so every deployment that changes
  CSS or JS must bump the `?v=` version in the `<link>`/`<script>` URLs of `index.html` and `404.html`.
- Security: only relative or `https://` URLs; external links use `target="_blank"` with
  `rel="noopener noreferrer"`.
- Privacy: never add phone number, home address, grades, documents, photos of other people,
  e-mail addresses, passwords, tokens or hosting credentials — not even in commit history.
- Content must be truthful. Do not invent achievements, skills levels or testimonials.
- Commits: small, imperative messages referencing IDs, e.g. `FR-09: localize form validation`.

## Acceptance criteria

A change is done only when:

1. `python3 tools/check_site.py src` reports all checks PASS.
2. The relevant AC in `docs/requirements.csv` still holds (manual check in a browser in kk, ru, en
   at 375 px and ≥ 1280 px width).
3. `docs/tests.csv` is updated if a test was executed, with the real result and date.
4. No secrets or private data were added (`git diff` reviewed by the student).

Key criteria from `docs/requirements.csv`: AC-01..AC-03 (switch language, `<html lang>` updates),
AC-04/AC-05 (remembered language, `?lang=`), AC-06/AC-07 (education, 10 subjects),
AC-08 (mobile menu, no horizontal scroll at 375 px), AC-09/AC-10 (localized validation,
GitHub issue), AC-11 (safe external links), AC-12 (404 page), AC-13 (keyboard access).

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
