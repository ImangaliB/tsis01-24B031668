# Requirements baseline

Project: personal website of Imangali Bazarbay (KBTU, Information Systems, 3rd year).
All IDs below are stable and are reused in `docs/requirements.csv`, `docs/tests.csv`,
`docs/03_design.md` and the commit history.

## Target audience

| Audience | What they need from the site |
| --- | --- |
| Course teacher / graders | Check the required content, the three languages and the engineering evidence. |
| Classmates and project teammates | See my study track, my projects and how to reach me on GitHub. |
| Future admissions committees (European master's programmes) and internship recruiters | A short, truthful summary of education, completed subjects, skills and plans. |
| Kazakh-, Russian- and English-speaking visitors | Read the whole site in their own language on a phone or a laptop. |

## User goals

1. Understand in under 30 seconds who I am, where I study and what I study.
2. Read the site fully in Kazakh, Russian or English and switch language at any moment.
3. Find the list of completed KBTU subjects and see what each one covered.
4. Open my projects and my GitHub profile safely.
5. Contact me without me publishing a phone number, address or private e-mail.
6. Use the site comfortably on a 375 px phone and on a desktop screen.

## Scope

In scope (release v1.0):

- One main page (`index.html`) with the sections intro, education, subjects, activities,
  projects, plans, contact and privacy, plus a custom 404 page (`404.html`).
- Kazakh, Russian and English versions of every text, button, validation message, page title
  and meta description, switchable on every page.
- A contact form that validates input in the browser and prepares a GitHub issue; no data is
  stored on my hosting.
- Static deployment to InfinityFree free hosting on a free subdomain over HTTPS.

## Constraints

- Hosting: InfinityFree free plan and free subdomain; nothing may be bought (no paid host,
  domain or vibe-coding subscription).
- InfinityFree free plan: no outgoing e-mail from PHP, a JavaScript "browser check" in front of
  the site, and limited daily hits; therefore the site is static HTML/CSS/JS.
- Deadline: 6 December 2026, 23:59 (UTC+5).
- Public GitHub repository: no passwords, tokens, phone number, address, grades or documents.
- Only truthful information; no invented achievements.
- The automated grading script needs the `data-testid` and `data-section` markers listed in the
  submission guide.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RSK-01 | Machine-translated Kazakh/Russian text is wrong or unnatural | Medium | High | I review every string myself; one dictionary file per language key; automated key-parity check. |
| RSK-02 | AI-generated code contains placeholder text, fake claims or unused code | High | Medium | Review every generated file, remove placeholders, compare content with `docs/02_content_privacy.md`. |
| RSK-03 | InfinityFree is slow or blocks automated tools | Medium | Medium | Static site with no external requests; test deployed site in a real browser. |
| RSK-04 | Oversharing personal data | Low | High | Public/private/omitted classification before writing content. |
| RSK-05 | Mixed content (http://) breaks HTTPS | Low | High | Only relative asset paths; automated check for `http://`. |
| RSK-06 | Missing the deadline | Medium | High | Two short iterations, smallest useful scope first. |

## Exclusions

- No login / authentication (`has_auth: false`); therefore no private photos or restricted area.
- No database, no server-side storage of visitor messages, no analytics or trackers.
- No grades, transcripts, certificates, phone number or home address.
- No blog or CMS. No custom paid domain.
- Additional languages beyond kk/ru/en are not planned for v1.0.

## Functional requirements

| ID | Requirement | Priority | Iteration |
| --- | --- | --- | --- |
| FR-01 | The home page shows my name, a one-line tagline and a short introduction. | high | 1 |
| FR-02 | A language selector (KK / RU / EN) is visible on every page and switches all text, the page title and `<html lang>`. | high | 1 |
| FR-03 | The chosen language is remembered between visits and can be set by a `?lang=` link. | medium | 1 |
| FR-04 | The education section shows KBTU, the Information Systems major, year of study and my previous high school. | high | 1 |
| FR-05 | The subjects section lists completed KBTU subjects with a short accurate description of each. | high | 1 |
| FR-06 | The activities section shows hobbies, achievements and extracurricular activities truthfully. | medium | 2 |
| FR-07 | The projects section links to my project repository and its live demo; links open safely in a new tab. | medium | 2 |
| FR-08 | The plans section describes my future study and career plans. | medium | 2 |
| FR-09 | The contact section links to my GitHub profile and offers a form that validates input and prepares a GitHub issue without exposing private data. | high | 2 |
| FR-10 | A short privacy statement explains what the site does and does not collect. | high | 2 |
| FR-11 | A navigation menu links to every section; on small screens it collapses behind a menu button. | high | 1 |
| FR-12 | A custom 404 page in the current language leads the visitor back to the home page. | low | 2 |

## Non-functional requirements

| ID | Category | Requirement | Measure |
| --- | --- | --- | --- |
| NFR-01 | Responsiveness | Layout works from 320 px to 1920 px. | No horizontal scrolling at 375 px; desktop two-column layout from 900 px. |
| NFR-02 | Usability | Every section is reachable from the menu; switching language keeps the visitor at the same place. | ≤ 2 clicks/taps to any section; scroll position kept after switching. |
| NFR-03 | Accessibility | Semantic landmarks, skip link, visible keyboard focus, alt text, `aria-pressed` on language buttons, colour contrast and reduced-motion support. | WCAG 2.1 AA contrast ≥ 4.5:1; all controls reachable by keyboard. |
| NFR-04 | Privacy | No phone, address, grades, documents or private e-mail; no trackers, external fonts or CDNs. | Zero third-party requests on page load. |
| NFR-05 | Security | HTTPS only, no `http://` assets, no secrets in the repository, user input never inserted as HTML, security headers. | Automated check passes; `.htaccess` forces HTTPS. |
| NFR-06 | Performance | Small static page. | Total transfer < 150 KB; no render-blocking third-party resources. |
| NFR-07 | Maintainability | Texts for all languages live in one dictionary file separated from HTML and CSS; CSS uses custom properties. | Automated check confirms kk/ru/en have identical keys and no empty values. |
| NFR-08 | Compatibility | Works in current Chrome, Safari, Firefox and Edge; readable without JavaScript (English fallback). | Manual checks in at least two browsers. |

## User stories and acceptance criteria

| Story | Parent | Story text | Acceptance criteria |
| --- | --- | --- | --- |
| US-01 | FR-02 | As a Kazakh-speaking visitor I want to read the whole site in Kazakh so that I understand everything in my native language. | **AC-01** Given the home page in any language, When I press "ҚАЗ", Then every visible text, the page title is in Kazakh and `<html lang>` is `kk`. |
| US-02 | FR-02 | As a Russian-speaking visitor I want to read the site in Russian. | **AC-02** Given the home page in any language, When I press "РУС", Then every visible text and the page title is in Russian and `<html lang>` is `ru`. **AC-03** Given the page in Russian, When I press "ENG", Then all text returns to English and `<html lang>` is `en`. |
| US-03 | FR-03 | As a returning visitor I want the site to remember my language so that I do not choose it again. | **AC-04** Given I selected Russian, When I reload the page or open it later, Then it opens in Russian. **AC-05** Given a link with `?lang=kk`, When I open it, Then the page opens in Kazakh. |
| US-04 | FR-04, FR-05 | As a teacher or admissions officer I want to see my education and completed subjects so that I can understand my background. | **AC-06** Given any language, When I choose "Education" in the menu, Then I see KBTU, Information Systems, 3rd year (since 2024) and Iqanat High School of Burabay (2024). **AC-07** Given the subjects section, When I read it, Then all 10 completed subjects are listed, each with a short description. |
| US-05 | FR-11, NFR-01 | As a phone user I want a compact menu so that I can move around the site on a small screen. | **AC-08** Given a 375 px wide screen, When I open the menu and tap "Projects", Then the page scrolls to Projects, the menu closes and there is no horizontal scrolling. |
| US-06 | FR-09, FR-10 | As a visitor I want to send a message without needing a private phone number or e-mail. | **AC-09** Given the contact form, When I submit it with empty or too short fields, Then error messages appear in the current language next to the fields. **AC-10** Given valid input, When I submit, Then a prefilled GitHub "new issue" page opens in a new tab and nothing is stored on the website. |
| US-07 | FR-07 | As a classmate I want to open my projects so that I can see real work. | **AC-11** Given the projects section, When I click a project link, Then it opens over HTTPS in a new tab with `rel="noopener noreferrer"`. |
| US-08 | FR-12 | As a visitor who followed a broken link I want a helpful error page. | **AC-12** Given a non-existent URL on the site, When it loads, Then a 404 page with language buttons and a link to the home page is shown. |
| US-09 | NFR-03 | As a keyboard user I want to reach every control without a mouse. | **AC-13** Given the home page, When I press Tab from the top, Then the first stop is "Skip to content", focus is always visible and every link, button and field is reachable. |

## Backlog and iterations

Prioritised backlog (MoSCoW). Iteration 1 builds the smallest useful site; iteration 2 completes
the required content and quality work.

| Rank | Item | Linked IDs | Priority | Iteration | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Page skeleton, semantic sections, navigation, responsive layout | FR-01, FR-11, NFR-01, NFR-03 | Must | 1 | Done |
| 2 | Three-language dictionary and switcher with `<html lang>` and remembered choice | FR-02, FR-03, NFR-07 | Must | 1 | Done |
| 3 | Education and subjects content in kk/ru/en | FR-04, FR-05 | Must | 1 | Done |
| 4 | Activities, projects, plans content | FR-06, FR-07, FR-08 | Must | 2 | Done |
| 5 | Contact form with localized validation, privacy statement | FR-09, FR-10, NFR-04, NFR-05 | Must | 2 | Done |
| 6 | 404 page, `.htaccess` HTTPS redirect and headers | FR-12, NFR-05 | Should | 2 | Done |
| 7 | Reveal animations with reduced-motion support | NFR-03 | Could | 2 | Done |
| 8 | Automated checker script and manual tests | NFR-07, all AC | Must | 2 | Done |
| 9 | Dark theme toggle | – | Won't (v1.0) | – | Deferred |

Iteration log:

- **Iteration 1 (5 Dec 2026):** requirements and design written first, then the first AI-generated
  version (see `docs/evidence/initial-prompt.md`). Review of the output led to: content moved into
  a dictionary file, placeholder text removed, language buttons given the required `data-testid`.
- **Iteration 2 (5–6 Dec 2026):** remaining content, contact form, 404 page, automated checks,
  agentic review fixes (see `docs/05_ai_review.md`), deployment and hosted-site tests.

What changed after each supervision checkpoint is recorded in `docs/08_checkpoints.md`.
