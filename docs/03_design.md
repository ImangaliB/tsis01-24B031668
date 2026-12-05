# Design

## Sitemap and wireframes

- Sitemap: `docs/diagrams/sitemap.mmd` (Mermaid source) → rendered `docs/diagrams/sitemap.svg`.
- Desktop wireframe (≥ 900 px): `docs/diagrams/wireframe-desktop.svg`.
- Mobile wireframe (375 px, menu closed and open): `docs/diagrams/wireframe-mobile.svg`.

The site is one main page with eight anchored sections plus a 404 page:

```
index.html
├── #intro        (data-section="intro")       FR-01
├── #education    (data-section="education")   FR-04
├── #subjects     (data-section="subjects")    FR-05
├── #activities   (data-section="activities")  FR-06
├── #projects     (data-section="projects")    FR-07
├── #plans        (data-section="plans")       FR-08
├── #contact      (data-section="contact")     FR-09
└── #privacy      (data-section="privacy")     FR-10
404.html                                       FR-12
```

Desktop: a sticky left sidebar (monogram, name, tagline, language buttons, navigation, GitHub
link) and a content column on the right. Mobile: a sticky top bar with the monogram, the three
language buttons (always visible, never hidden in the menu) and a menu button that opens the
navigation as a drop-down panel.

## UML diagrams

| Diagram | Kind | Editable source | Rendered |
| --- | --- | --- | --- |
| Use cases of visitors and grader | Use-case (PlantUML) | `docs/diagrams/usecase.puml` | `docs/diagrams/usecase.svg` |
| Language switching | Sequence (Mermaid) | `docs/diagrams/sequence-language.mmd` | `docs/diagrams/sequence-language.svg` |
| Static website components | Component (PlantUML) | `docs/diagrams/component.puml` | `docs/diagrams/component.svg` |

SVG renders were produced from the sources with the public Kroki service (kroki.io); the sources
are the authoritative versions.

## Architecture and page structure

Static client-side architecture, no server code and no database:

```
src/                      (uploaded 1:1 to InfinityFree htdocs/)
├── index.html            semantic HTML, English fallback text, data-i18n keys
├── 404.html              error page, same header and language buttons
├── .htaccess             HTTPS redirect, security headers, ErrorDocument 404, caching
├── css/style.css         all presentation; design tokens as CSS custom properties
├── js/i18n.js            window.I18N = { en: {...}, ru: {...}, kk: {...} }  (content only)
├── js/app.js             behaviour: language switcher, mobile menu, form, reveal animation
└── img/monogram.svg, img/favicon.svg
```

- **Content vs presentation (NFR-07):** all visible strings live in `js/i18n.js`, keyed like
  `edu.kbtu.title`. HTML only carries structure and `data-i18n="key"` attributes; CSS only
  carries presentation. Adding a language means adding one more object to the dictionary.
- **Progressive enhancement (NFR-08):** `index.html` already contains the English text, so the
  page is readable if JavaScript fails or is disabled. JavaScript then replaces the text with the
  chosen language.
- **Safety (NFR-05):** `app.js` only writes translations with `textContent` (never `innerHTML`)
  and builds the GitHub issue URL with `URLSearchParams`, so visitor input can never become HTML
  or break the URL.

## Navigation

- One navigation list (`<nav aria-label>`) with anchor links to the eight sections; the current
  section is highlighted with `aria-current="true"` while scrolling (IntersectionObserver).
- Desktop: navigation is always visible in the sticky sidebar.
- Mobile (< 900 px): navigation is in a panel opened by the menu button
  (`data-testid="menu"`, `aria-expanded`, `aria-controls`). Choosing a link or pressing Escape
  closes the panel. Language buttons stay outside the menu, so they are visible on every screen.
- A "Skip to content" link is the first focusable element (US-09).
- `404.html` has the same header and language buttons plus a "Back to home" link.

## Language switching

Shown in `docs/diagrams/sequence-language.mmd`.

1. On load `app.js` picks the language in this order: `?lang=` URL parameter → value saved in
   `localStorage` → browser language (`navigator.language` starting with `kk`/`ru`) → English.
2. `setLanguage(code)` sets `<html lang>`, `document.title`, the meta description, every element
   with `data-i18n` (text) and `data-i18n-attr` (attributes such as `placeholder`, `aria-label`,
   `alt`), sets `aria-pressed="true"` on the active button and saves the choice.
3. The URL is updated with `history.replaceState` (`?lang=ru`) so a copied link opens in the same
   language; the scroll position is not changed (NFR-02).
4. Form validation messages are re-rendered in the new language if they are visible.
5. Unknown codes fall back to English; if `localStorage` is blocked (private mode), the switch
   still works for the current page view.

Buttons: `ҚАЗ` (`data-testid="lang-kk"`), `РУС` (`data-testid="lang-ru"`),
`ENG` (`data-testid="lang-en"`), each with `lang` and an `aria-label` in its own language.

## Storage

- `localStorage["lang"]`: the only stored value, the visitor's chosen language code. No cookies
  are set by my code. (The InfinityFree platform itself sets a technical cookie for its browser
  check; this is stated in the privacy section.)
- Contact messages are not stored: the form only builds a GitHub URL in the visitor's browser.
- Source of truth for the code and documents: this public GitHub repository (backup of the
  source files; every release is tagged).

## Design decisions and trade-offs

| ID | Decision | Alternatives considered | Why | Trade-off accepted |
| --- | --- | --- | --- | --- |
| DD-01 | One page + client-side dictionary (`i18n.js`) instead of three copies of every HTML page (`/kk/`, `/ru/`, `/en/`). | Separate static pages per language; PHP includes with `?lang`. | One structure means the three languages can never drift apart, switching is instant and keeps the scroll position, content is separated from markup. | Search engines see only the English fallback text; text depends on JavaScript (mitigated by the English fallback). |
| DD-02 | Pure HTML/CSS/JS with no framework, CDN or web fonts. | Bootstrap / Tailwind from a CDN, Google Fonts. | No third-party requests (privacy, NFR-04), nothing that can break with mixed content (NFR-05), very small page (NFR-06), every line explainable at the demo. | More CSS written by hand; system fonts look slightly different between operating systems. |
| DD-03 | Contact form opens a prefilled GitHub issue instead of sending e-mail via PHP. | PHP `mail()` (disabled on InfinityFree free plan); third-party form services (Formspree etc.); a public e-mail address. | Works on a static free host, no secrets or API keys, no personal e-mail exposed, spam handled by GitHub login. | The visitor needs a GitHub account and the message becomes public; the form says this clearly. |
| DD-04 | Language buttons always visible, never inside the mobile menu. | Putting them in the menu panel. | Visitors can switch language from every screen in one tap; the grader script finds them without opening a menu. | Slightly more crowded mobile header (solved with short labels ҚАЗ/РУС/ENG). |

## Reused components

No third-party code, library, icon set, font or image is reused. Everything in `src/` was written
for this project (with AI assistance, documented in `ai/` and `docs/evidence/`). The full list of
items, owners and licences is in `LICENSES.md`.
