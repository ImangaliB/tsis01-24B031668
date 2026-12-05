---
id: 5
date: 2026-12-05
tool: Claude Code — subagent (general-purpose) started from the main Claude Code session
model: Claude Opus 5.5 (model alias "opus")
stage: refactoring
---
## Prompt summary

Refactoring request after my review of the first version: (1) make the 404 page work at nested
missing URLs by switching to root-relative paths, (2) replace GitHub's trademarked logo path with
an original icon so that LICENSES.md stays true, (3) make the duplicated header markup of
index.html and 404.html consistent without introducing a build step. Behaviour must otherwise stay
identical; the checker must pass.

## Exact prompt

```
Refactoring task for a static personal website (repository root: /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668, website in src/). Read AGENTS.md and docs/03_design.md first and follow their conventions. Do not run git, do not touch files outside src/, do not change texts in js/i18n.js except where a step below says so.

Behaviour must stay identical for visitors except for the two fixes below. Make these changes:

1. 404 page paths (bug found in review): src/.htaccess has `ErrorDocument 404 /404.html`, so Apache serves 404.html at whatever URL was requested. For a nested missing URL such as /a/b/missing, the relative links in src/404.html (css/style.css, js/i18n.js, js/app.js, img/..., index.html#...) resolve to /a/b/css/... and the page renders unstyled and untranslated. Change every asset and internal link in src/404.html to root-relative paths (/css/style.css, /js/i18n.js, /js/app.js, /img/favicon.svg, /img/monogram.svg, / and /#section). Keep data-lang-link working: app.js updateLangLinks() turns data-lang-link="index.html#x" into "index.html?lang=..#x"; make the 404 links produce "/?lang=xx#section" and "/?lang=xx" (adapt the data-lang-link values; only change app.js if strictly necessary). Do not change index.html paths (it is always served at the root).

2. Licensing problem: both src/index.html and src/404.html contain an inline SVG path starting with "M8 0a8 8 0 0 0-2.53 15.59" next to the GitHub link. That is GitHub's trademarked "mark-github" logo (from Primer Octicons), but LICENSES.md says every artwork is my own. Replace it in both files with a small original, generic icon of your own (for example a simple "external link" arrow drawn with 2–3 stroke paths in a 16×16 viewBox, aria-hidden="true", focusable="false", using currentColor), and make sure the CSS still sizes/aligns it (check src/css/style.css for selectors that target the old svg).

3. Duplication: the header markup (brand, language buttons, menu button, nav) is duplicated between index.html and 404.html. Do NOT introduce templating or build steps (static hosting, no build). Instead, only make sure the two copies are now consistent with each other (same classes, same attributes, same icon), and list any differences you had to reconcile.

Finally run `python3 tools/check_site.py src` from the repository root; every check must pass (the checker treats root-relative paths as local files under src/). Reply with: a list of every changed line (file:line, before → after, shortened is fine for long SVG paths), what you reconciled in step 3, the checker summary line, and any risk you see for deployment on InfinityFree.
```

## Complete response

```
I made all three changes. The checker ends with **"51/51 checks passed"**. I did not change `app.js`, `i18n.js`, `.htaccess` or any paths in `index.html`, and I did not run git or touch anything outside `src/`.

**Changed lines**

`src/404.html` (root-relative paths):
- 10: `href="img/favicon.svg"` → `href="/img/favicon.svg"`
- 11: `href="css/style.css"` → `href="/css/style.css"`
- 12: `src="js/i18n.js"` → `src="/js/i18n.js"`
- 13: `src="js/app.js"` → `src="/js/app.js"`
- 21: `<a class="brand" href="index.html" data-lang-link="index.html">` → `<a class="brand" href="/" data-lang-link="/">`
- 22: `src="img/monogram.svg"` → `src="/img/monogram.svg"`
- 46–53: `href="index.html#X" data-lang-link="index.html#X"` → `href="/#X" data-lang-link="/#X"`, for X = intro, education, subjects, activities, projects, plans, contact, privacy
- 56: `<svg …><path d="M8 0a8 8 0 0 0-2.53 15.59…z"/></svg>` → `<svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M7 3H3v10h10V9"/><path d="M10 2h4v4"/><path d="M14 2L7 9"/></svg>`
- 70: `href="index.html" data-lang-link="index.html"` → `href="/" data-lang-link="/"`

`src/index.html`:
- 55: the same GitHub-logo SVG → the same new external-link SVG as in `404.html`.

`src/css/style.css`:
- 200: `.nav-github svg { fill: currentColor; }` → `.nav-github svg { flex: none; fill: none; stroke: currentColor; stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }`
  - The new icon is drawn with lines, so the old fill rule would have rendered it as a filled blob. The new rule follows the existing `.menu-icon` style.
  - `flex: none` is a small extra I added so the icon cannot shrink inside the inline-flex link. Size (18×18) and alignment (`align-items: center`, `gap: 8px`) are unchanged.

`app.js` did not need changing. `updateLangLinks()` splits on `#`, so `data-lang-link="/"` becomes `/?lang=xx` and `"/#intro"` becomes `/?lang=xx#intro`.

The new icon is my own: a box with one open corner and a diagonal arrow, three stroke paths, `currentColor`. A search of `src/` finds no trace of the old logo.

**Step 3: header consistency**

After the icon swap, the two headers match in every class and attribute: brand markup, monogram, the three language buttons with their testids, labels and `aria-pressed`, the menu button and its SVG, nav ids and labels, and the GitHub link with its `rel`, new-tab text and icon.

The only differences left are deliberate link targets, which differ because the pages are served from different places:
- **Brand link:** `index.html` has `href="#intro"`; `404.html` has `href="/" data-lang-link="/"`.
- **Nav links:** `index.html` uses `#section`; `404.html` uses `/#section` plus `data-lang-link`.
- **Monogram path:** `img/monogram.svg` in `index.html` vs `/img/monogram.svg` in `404.html`, as you asked.

There was nothing else to reconcile; the swapped icon was the only shared-markup difference I had to fix.

**Risks for InfinityFree deployment**
1. **Site must sit at the domain root.** Root-relative paths only work if `src/` contents are uploaded into `htdocs/` at the root of the (sub)domain. In a subfolder or under a path-based preview URL, the 404 page loses its styles again. `ErrorDocument 404 /404.html` already assumed this.
2. **Host may use its own 404 page.** InfinityFree sometimes shows its own error page instead of a custom `ErrorDocument`, or wraps it. Test a nested missing URL such as `/a/b/missing` after upload in kk, ru and en.
3. **Cached old files.** If browsers or the host cache keep the old `style.css` (with the fill rule), the new icon could briefly show as a filled shape until a hard refresh.
4. **No local test of the 404 page.** `python3 -m http.server` ignores `.htaccess`, so the fixed paths on a nested missing URL can only be checked on the live server.
5. **Documents outside `src/`.** If `LICENSES.md`, `docs/` or `docs/tests.csv` mention the old GitHub logo or 404 behaviour, they may need a matching note; I did not edit them because they are outside `src/`.

Files changed:
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/src/404.html
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/src/index.html
- /Users/imangali_bazarbay/Desktop/soft/tsis01-24B031668/src/css/style.css
```

## Output used

- All changes, committed as `e2125b1` ("Refactor: root-relative paths on 404 page, replace GitHub
  logo with own icon, align headers").
- Risk 1 and 2 were turned into deployment instructions (upload into the root of `htdocs/`) and
  test T-13 (nested missing URL on the hosted site).

## Problems found

- The agent could not test the 404 page at a nested URL locally (Python's server ignores
  `.htaccess`); this is only verifiable after deployment.
- Root-relative paths mean the 404 page no longer works when opened as a local file (`file://`);
  accepted, because 404.html is only served by Apache.

## Changes made

- None to the code. I re-ran the checker (51/51) and opened `/404.html?lang=ru` at 375 px in the
  browser: styled, Russian text, language buttons visible.

## Verification sources

- `python3 tools/check_site.py src` → 51/51.
- Screenshot check of `http://localhost:8765/404.html?lang=ru` at 375×812.
- Test T-13 on the hosted site (see `docs/tests.csv`).
