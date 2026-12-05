# TSIS #01 personal website

Personal website of **Imangali Bazarbay**, Information Systems student at KBTU, built through a
documented vibe-coding workflow for Software Engineering TSIS #01. Kazakh, Russian and English;
desktop and mobile.

## Student

| | |
| --- | --- |
| Name | Bazarbay Imangali |
| Student ID | 24B031668 |
| Group | Thu, 14 - 17 |
| Programme | Information Systems, KBTU, 3rd year |
| Vibe-coding platform | Claude Code (Anthropic), model Claude Opus 5.5 |

## Links

- Website (HTTPS): see `submission.json` → `site_url` and `submission/04_Demo.txt`
- Repository: <https://github.com/ImangaliB/tsis01-24B031668>
- Release: tag `v1.0` (`git rev-parse v1.0` gives the graded commit)

## Scope

- One main page with the sections intro, education, subjects, activities, projects, plans,
  contact and privacy, plus a custom 404 page.
- Full kk / ru / en content, language switch on every page (`data-testid="lang-kk|lang-ru|lang-en"`),
  `<html lang>` follows the language, the choice is remembered (`localStorage`, `?lang=`).
- Contact form with localized validation that opens a prefilled GitHub issue; nothing is stored
  on the hosting.
- Static HTML/CSS/JS only: no frameworks, CDNs, web fonts, trackers or login (`has_auth: false`).
- Requirements: `docs/01_requirements.md`, `docs/requirements.csv` (12 FR, 8 NFR, 9 US, 13 AC).

## How to run

```bash
# automated checks (Python 3, standard library only)
python3 tools/check_site.py src

# local preview
python3 -m http.server 8000 --directory src
# open http://localhost:8000/?lang=kk  (or ru / en)
```

Deploy: upload the **contents** of `src/` (including the hidden `.htaccess`) into `htdocs/` of the
InfinityFree account with the File Manager, then run the hosted-site tests in `docs/04_testing.md`.

## Repository map

```
README.md            this file
AGENTS.md            instructions for AI agents: scope, commands, conventions, acceptance criteria
LICENSES.md          source, owner and licence of every item
submission.json      grading metadata
src/                 website exactly as uploaded to htdocs/
tools/check_site.py  automated checks (60 checks)
docs/
  01_requirements.md      T1 audience, goals, scope, constraints, risks, backlog, iterations
  02_content_privacy.md   T2 content inventory, public/private/omitted, ethics risks, contact
  03_design.md            T3 sitemap, wireframes, UML, architecture, decisions
  04_testing.md           T6 automated, manual and security testing, defects
  05_ai_review.md         T7 AI workflow, context engineering, agentic review table
  06_deployment.md        T8 hosting, URL, tag, screenshots, hosted checks, limitations
  07_reflection.md        400-600 word reflection
  08_checkpoints.md       supervision checkpoints
  requirements.csv, tests.csv
  diagrams/               .mmd / .puml sources + rendered SVG, sitemap, wireframes
  evidence/               initial prompt, first output, screenshots, checker output
ai/exchange-01..06.md     AI exchanges (planning, implementation, testing, debugging, refactoring, review)
submission/               01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx
```

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
