---
id: 2
date: 2026-12-05
tool: Claude Code — subagent (general-purpose) started from the main Claude Code session
model: Claude Opus 5.5 (model alias "opus")
stage: implementation
---
## Prompt summary

Context-engineered generation prompt for the first version of the website: it points the agent
to the approved requirements (`docs/01_requirements.md`), privacy classification
(`docs/02_content_privacy.md`), design (`docs/03_design.md`) and wireframes, gives the list of
true personal facts, the hard requirements of the grading script (data-testid / data-section
markers, html lang, UTF-8, alt text, HTTPS-only), the file list to create and forbids invented
content, frameworks and external requests. The output was written to
`docs/evidence/first-output/` and kept unchanged as evidence.

## Exact prompt

```
You are generating the FIRST VERSION of a static personal website for a university course (Software Engineering, TSIS #01). Work only inside this folder:
/Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/docs/evidence/first-output/
Create exactly these files there and nothing else: index.html, 404.html, css/style.css, js/i18n.js, js/app.js, img/monogram.svg, img/favicon.svg, .htaccess. Do not run git, do not touch any other folder, do not download anything.

CONTEXT (read these files first, they are the approved requirements and design):
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/docs/01_requirements.md (FR-01..FR-12, NFR-01..NFR-08, US/AC)
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/docs/02_content_privacy.md (what may be public)
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/docs/03_design.md (architecture, language switching, decisions DD-01..DD-04)
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/docs/diagrams/wireframe-desktop.svg and wireframe-mobile.svg

TRUE FACTS (use only these, invent nothing — no awards, no skills percentages, no fake testimonials, no lorem ipsum):
- Name: Imangali Bazarbay. Student of Kazakh-British Technical University (KBTU), Almaty. Major: Information Systems. 3rd year, studying since 2024.
- Previous school: Iqanat High School of Burabay, graduated 2024.
- Completed KBTU subjects (10): Calculus, Linear Algebra, Discrete Mathematics, History of Kazakhstan, Principles of Programming 1, Principles of Programming 2, Databases, Basics of Information Systems, Object-Oriented Programming, Algorithms and Data Structures.
- Hobbies: gym (strength training), graphic design.
- Achievements: no competition awards yet — say honestly that current achievements are entering KBTU and completing the courses above.
- Extracurricular: none besides the hobbies above — do not invent clubs.
- Project: "Student Marketplace" — a TEAM project: campus marketplace where students buy and sell textbooks, electronics and dorm items; Spring Boot (Java 21, PostgreSQL) backend and React + Vite + TypeScript + Tailwind frontend; seller reviews and time-based discounts. Repo: https://github.com/orazbaevdnr/student-marketplace , demo: https://orazbaevdnr.github.io/student-marketplace/
- Second project: this website itself (repo https://github.com/ImangaliB/tsis01-24B031668).
- Plan: master's degree in Europe.
- Contact: GitHub https://github.com/ImangaliB only. No e-mail, no phone, no address, no photo.

HARD REQUIREMENTS (an automated grading script checks them):
1. Languages kk, ru, en. All visible text, nav labels, buttons, form labels, validation messages, <title> and meta description must exist in all three. Put ALL strings in js/i18n.js as `window.I18N = { "en": {...}, "ru": {...}, "kk": {...} };` (valid JSON after the `=`), keys like "edu.kbtu.title". HTML elements use data-i18n="key"; attributes use data-i18n-attr="placeholder:key;aria-label:key2". index.html must also contain the English text as fallback.
2. Language buttons on every page: <button data-testid="lang-kk">ҚАЗ</button>, data-testid="lang-ru" (РУС), data-testid="lang-en" (ENG), always visible (also on mobile, NOT inside the collapsible menu), aria-pressed on the active one. Switching sets document.documentElement.lang to kk/ru/en, updates title and meta description, saves to localStorage, updates ?lang= with history.replaceState, and keeps scroll position. Initial language: ?lang= → localStorage → navigator.language → en.
3. Mobile menu button has data-testid="menu", aria-expanded, aria-controls; closes on link click and Escape.
4. Sections with data-section: intro, education, subjects, activities, projects, plans, contact, privacy (ids the same).
5. <meta charset="utf-8">, viewport meta, meaningful <title>. Every <img> has alt. No horizontal scrolling at 375 px width. Only relative asset paths; no http:// anywhere; no CDNs, no web fonts, no frameworks, no external requests on load (system font stack).
6. Accessibility: skip link first, landmarks (header/nav/main/footer), visible :focus-visible, WCAG AA contrast, prefers-reduced-motion respected, subtle reveal-on-scroll animation (IntersectionObserver).
7. Contact form (name, subject, message) with client-side validation messages in the current language (name 2–60 chars, subject 3–100, message 10–2000). On valid submit open https://github.com/ImangaliB/tsis01-24B031668/issues/new?title=...&body=... in a new tab built with URLSearchParams; tell the user the message will be public on GitHub. Never use innerHTML with user input.
8. Privacy section: site stores only the language choice in localStorage, no analytics/cookies from the site, hosting provider may set a technical cookie, form does not send or store data.
9. 404.html: same header with language buttons, message and link back home, in all three languages.
10. .htaccess: force HTTPS redirect, ErrorDocument 404 /404.html, basic security headers (X-Content-Type-Options, Referrer-Policy, X-Frame-Options, a Content-Security-Policy that allows only 'self'), UTF-8 charset.
11. Original visual design (not a copy of any template): restrained, readable, desktop = sticky left sidebar + content column with an education timeline and subject cards; mobile = sticky top bar. Accent colour of your choice with AA contrast.

Write natural, correct Kazakh (Cyrillic, with ә ғ қ ң ө ұ ү һ і) and Russian, consistent terminology across languages. When finished, reply with: the list of files created, a short description of how the language switch works, and any requirement you could not meet.
```

## Complete response


I created the first version of the site in `/Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/docs/evidence/first-output/`. It works in a browser in all three languages, at 375 px and on desktop. Two small conflicts with the brief need a decision (listed at the end).

**Files created** (8, about 100 KB, nothing else touched, no git):
- `index.html`
- `404.html`
- `css/style.css`
- `js/i18n.js`
- `js/app.js`
- `img/monogram.svg`
- `img/favicon.svg`
- `.htaccess`

**Content and design**
- Only the true facts from the brief are used. Achievements say there are no competition awards yet, and the extracurricular section says there are no clubs.
- Student Marketplace is marked as a team project. Contact is GitHub only.
- Desktop (900 px and wider): a sticky left sidebar with the monogram, name, role, language buttons, navigation and GitHub link. The content column has numbered sections, an education timeline and numbered subject cards (1, 2 or 3 columns depending on width).
- Mobile: a sticky top bar with the monogram, ҚАЗ/РУС/ЕNG and the menu button. The menu opens a drop-down panel; the language buttons are never inside it.
- Accent colour is teal #0f6b5c on an off-white background (about 5.9:1, white text on teal about 6.4:1). System fonts only, no external requests on load.

**How the language switch works**
- All strings are in `js/i18n.js` as `window.I18N = {"en":{…},"ru":{…},"kk":{…}};` — 116 keys per language. A script check confirmed it is valid JSON, the keys match across all three languages, none are empty, and every key used in the HTML or JS exists.
- `index.html` holds the English text as the no-JavaScript fallback. Elements use `data-i18n` and attributes use `data-i18n-attr`.
- On load, `app.js` picks the language in this order: `?lang=` → `localStorage["lang"]` → `navigator.languages` (kk/ru) → en.
- Pressing a language button:
  - sets `<html lang>`, every `data-i18n` text (via `textContent`) and every translated attribute, including the `<title>` and meta description;
  - sets `aria-pressed` on the active button;
  - saves the choice to `localStorage`;
  - updates `?lang=` with `history.replaceState`;
  - keeps the scroll position by tracking the first text block in view and correcting for text-length changes.
- Validation and status messages carry their key in `data-i18n`, so visible errors re-translate immediately.
- On `404.html`, the home and navigation links get `?lang=xx` added so the language carries over.

**Tested in the browser (local server, now stopped)**
- Switching updates lang, title, description, `aria-pressed`, `localStorage` and the URL.
- No horizontal scroll at 375 px on either page.
- The menu opens, closes on Escape and closes on a link click.
- Empty submit shows errors in Kazakh, and they switch to English when the language changes. The first invalid field gets focus.
- A valid submit builds `https://github.com/ImangaliB/tsis01-24B031668/issues/new?title=…&body=…` with `URLSearchParams`; HTML characters in the input are encoded correctly. The new tab opens through a hidden link with `target="_blank" rel="noopener noreferrer"`, which is also shown as a fallback link.
- The active section is highlighted in the navigation, and the reveal animation runs and is turned off under reduced motion.
- `404.html` shows correctly in Russian.

**Requirements not fully met or worth checking**
1. **"No http:// anywhere":** both SVG files contain `xmlns="http://www.w3.org/2000/svg"`. Standalone SVGs loaded through `<img>` or as a favicon need this namespace to render. It is an identifier, not a request. The HTML, CSS, JS and `.htaccess` contain no `http://`. If the grading script scans every file, it may need to allow this.
2. **Relative paths on the 404 page:** `ErrorDocument 404 /404.html` serves the page at whatever URL was missing. For nested paths like `/a/b/missing`, its relative CSS, JS and image links will not resolve. It works fully for top-level missing URLs. Fixing this would need root paths (`/css/style.css`) or `<base href="/">`, which conflicts with "only relative asset paths".
3. **Kazakh spelling of the name:** I wrote "Иманғали Базарбай" in the Kazakh version and "Имангали Базарбай" in Russian. Please confirm the preferred spelling.
4. **Subject descriptions:** these are general one-line summaries of standard course topics. They should be checked against the actual KBTU syllabi.
5. **HTTPS redirect:** `.htaccess` checks both `%{HTTPS}` and `X-Forwarded-Proto`. It has not been tested on InfinityFree.
6. **Form message length:** very long messages (near 2000 Cyrillic characters) make a long URL, which GitHub may shorten or reject.

## Output used

- All eight files were copied to `src/` as the starting point of iteration 1 (commit
  "T4: save first AI-generated version (unchanged) as evidence" keeps the original).
- Language switcher, mobile menu, contact form logic and the dictionary structure were kept.
- Automated check right after copying: `python3 tools/check_site.py src` → 49/51 checks passed.

## Problems found

1. `edu.school.title` was identical in all three languages ("Iqanat High School of Burabay"),
   flagged by my checker as untranslated in ru and kk.
2. The 404 page uses relative asset paths, so it breaks for nested missing URLs (agent's own note 2).
3. Message limit of 2000 characters produces GitHub URLs of ~9 900 characters for Cyrillic text
   (agent's note 6, confirmed by me in the browser: URL length 9903) → defect D-01, see exchange 04.
4. The GitHub icon in the navigation is GitHub's trademarked logo path, but the agent did not
   list it as a third-party item — this conflicts with my LICENSES.md claim of "own artwork only".
5. Subject descriptions are generic topic summaries; I checked them against what we actually
   studied (agent's note 4).

## Changes made

- Problem 1: school name kept in its official Latin form but wrapped in localized text
  (ru "Школа …", kk "… мектебі").
- Problems 2 and 4: handled in the refactoring exchange (exchange 05).
- Problem 3: debugging exchange (exchange 04).
- Problem 5: descriptions kept; they match the course topics I took.
- Kazakh spelling "Иманғали Базарбай" (note 3) accepted as the correct Kazakh form of my name.

## Verification sources

- `tools/check_site.py` output (49/51 → fixed later to all PASS).
- Manual browser checks at 375 px and desktop width: language switching (html lang, title,
  aria-pressed, localStorage, ?lang=), no horizontal scroll (scrollWidth = 375), mobile menu,
  localized validation errors in Kazakh, `<script>` in the subject was URL-encoded and not executed.
- docs/requirements.csv (AC-01..AC-13).
