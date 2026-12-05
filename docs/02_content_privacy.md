# Content, privacy and ethics

## Content inventory (kk, ru, en)

Every text item exists in all three languages in `src/js/i18n.js` (keys in brackets). The
English text is also the no-JavaScript fallback inside `src/index.html`.

| # | Section (`data-section`) | Content item | kk | ru | en | Source / owner |
| --- | --- | --- | --- | --- | --- | --- |
| C-01 | – (all pages) | Page title and meta description (`meta.*`) | ✓ | ✓ | ✓ | Written by me |
| C-02 | – (header) | Navigation labels, skip link, menu button, language buttons (`nav.*`, `ui.*`) | ✓ | ✓ | ✓ | Written by me |
| C-03 | intro | Name, tagline, short introduction (`intro.*`) | ✓ | ✓ | ✓ | Written by me |
| C-04 | education | KBTU, Information Systems, 3rd year since 2024; Iqanat High School of Burabay, graduated 2024 (`edu.*`) | ✓ | ✓ | ✓ | My own study record (facts only, no documents) |
| C-05 | subjects | 10 completed subjects with one-line descriptions (`subj.*`) | ✓ | ✓ | ✓ | Written by me from the course topics |
| C-06 | activities | Hobbies (gym, graphic design), honest note on achievements and extracurriculars (`act.*`) | ✓ | ✓ | ✓ | Written by me |
| C-07 | projects | Student Marketplace team project, this website (`proj.*`) | ✓ | ✓ | ✓ | Written by me; links point to public GitHub repositories |
| C-08 | plans | Master's degree in Europe (`plans.*`) | ✓ | ✓ | ✓ | Written by me |
| C-09 | contact | GitHub profile link, contact form labels, placeholders, validation and status messages (`contact.*`, `form.*`) | ✓ | ✓ | ✓ | Written by me |
| C-10 | privacy | Privacy statement (`privacy.*`) | ✓ | ✓ | ✓ | Written by me |
| C-11 | – (404 page) | Error title, text, link home (`e404.*`) | ✓ | ✓ | ✓ | Written by me |
| C-12 | – (footer) | Copyright line, "built with AI assistance" note (`footer.*`) | ✓ | ✓ | ✓ | Written by me |

### Images, icons and external items

| Item | File | Source | Owner | License / permission |
| --- | --- | --- | --- | --- |
| "IB" monogram avatar | `src/img/monogram.svg` | Drawn as SVG code for this project | Imangali Bazarbay | Own work (MIT, see `LICENSES.md`) |
| Favicon | `src/img/favicon.svg` | Same monogram, reduced | Imangali Bazarbay | Own work |
| Small UI icons (arrow, menu) | inline SVG in `src/index.html` | Drawn for this project | Imangali Bazarbay | Own work |
| Link: Student Marketplace repository and demo | external link | github.com/orazbaevdnr/student-marketplace | Team repository (owner account: orazbaevdnr) | Public repository; only linked, nothing copied |
| Link: my GitHub profile | external link | github.com/ImangaliB | Imangali Bazarbay | Own account |
| Fonts | – | System font stack only | – | No font files or font CDN used |

No photographs are used: I chose not to publish a photo of myself, and no photos of other
people are used, so no third-party photo permission is needed.

## Public / private / omitted

| Personal detail | Class | Reason |
| --- | --- | --- |
| Full name (Imangali Bazarbay) | Public | Needed to identify the site owner. |
| University (KBTU), major (Information Systems), year (3rd, since 2024) | Public | Required content, low risk. |
| Previous school (Iqanat High School of Burabay, 2024) | Public | Required content; school name only, no class or address. |
| Completed subject names | Public | Required content. |
| Grades, GPA, transcripts, certificates | Omitted | Forbidden by the assignment; sensitive. |
| Student ID (24B031668) | Public (limited) | Not written in the website text. It is part of the required repository name `tsis01-24B031668`, so it appears in the repository link and in the GitHub issue URL used by the contact form (corrected after review finding R-02). A KBTU student ID is not a secret credential; accepted. |
| City of the university (Almaty) | Public | Shown only as the location of KBTU, not as my home city. |
| Hobbies (gym, graphic design) | Public | Low risk, personal by choice. |
| GitHub profile | Public | Professional contact channel. |
| Personal e-mail address | Omitted | Avoids spam; contact goes through GitHub instead. Git commits use the GitHub no-reply address. |
| Phone number, home address, city of residence, date of birth | Omitted | Forbidden / unnecessary personal data. |
| Photos of me or of other people | Omitted | Not needed; avoids consent and privacy issues. |
| Teammates' names | Omitted | No teammate names or photos are written on my site; the link to the public team repository shows only the owner's GitHub username, which is already public. My own role (frontend and design) is stated. |
| Hosting, GitHub and e-mail passwords | Private | Never written in any file or commit. |

## Permissions

- No information or photograph about another person is published, so no permission was needed.
- The Student Marketplace project is a team repository owned by a teammate's account. I link to
  the public repository and its public demo only and describe it as a team project; I do not copy
  its code or claim sole authorship.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could go wrong | Control in this project | Residual risk |
| --- | --- | --- | --- |
| Oversharing | Publishing ID, phone, address, grades or private photos that can be misused. | Classification table above; checklist in `AGENTS.md`; manual review of every string before release; no photos. | Low |
| Copyright | Using images, icons, fonts or code without a licence. | Only own SVG artwork and system fonts; no third-party libraries; every item listed in `LICENSES.md`. | Low |
| False claims | AI-generated text inventing awards, skills or experience (the first AI output contained generic claims). | I rewrote all content from my own facts; "achievements" section states honestly that I have no competition awards yet; team project marked as team work. | Low |
| Bias in generated text | AI translations or descriptions that sound boastful, gendered or culturally odd, especially in Kazakh. | I reviewed kk/ru/en myself, used neutral wording, kept the same meaning in all three languages. | Medium (Kazakh is my second working language for technical terms) |
| Account security | Losing the GitHub or InfinityFree account, leaking credentials into the public repo. | Separate passwords for GitHub and InfinityFree, GitHub pushes with a personal access token instead of the password (enabling 2FA is my next step); no credentials in files; `.gitignore` for local secrets; credentials never pasted into AI prompts. | Low |
| Spam / abuse via contact form | Bots sending spam to me. | The form does not send anything itself; it opens a GitHub issue that requires a GitHub login, so GitHub's own spam protection applies. | Low |

## Contact method

The contact section offers two channels that do not expose a phone number or personal e-mail:

1. A link to my GitHub profile: <https://github.com/ImangaliB>.
2. A message form. After validation in the browser it opens a prefilled "New issue" page in this
   project's public GitHub repository. The visitor sees and submits the message on GitHub
   themselves; my website stores and sends nothing. The form clearly says that the message will be
   public on GitHub.
