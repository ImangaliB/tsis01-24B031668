# Deployment and launch

## Hosting platforms (all must use HTTPS)

| Platform | Use | URL | HTTPS |
| --- | --- | --- | --- |
| InfinityFree (free plan, free subdomain) | Hosts the website (`src/` uploaded to `htdocs/`) | https://tsis01-24b03166.free.je/ | Yes — InfinityFree's system-wide certificate for free subdomains (custom certificates are not offered for free subdomains); HTTP is redirected to HTTPS by `src/.htaccess`; HSTS header set |
| GitHub | Public source repository, release tag, contact-form issues | https://github.com/ImangaliB/tsis01-24B031668 | Yes |
| Claude Code | Vibe-coding tool (runs locally, no hosted project page) | – | n/a (no public URL used) |

Nothing was bought: no paid hosting, domain or subscription.

## Public URL

**https://tsis01-24b03166.free.je/**

Direct language links: `?lang=kk`, `?lang=ru`, `?lang=en` (e.g.
https://tsis01-24b03166.free.je/?lang=kk).

The subdomain was created in the InfinityFree dashboard (Hosting Accounts → Create Account →
free subdomain on `free.je`). The subdomain is `tsis01-24b03166` (shorter than my full student ID;
the name is free to choose).

## Release tag

- Tag: **`v1.0`** in the public repository.
- Final commit: the commit that `v1.0` points to — `git rev-parse v1.0` prints the full
  40-character SHA, which is entered in the submission form and in the "Commit" line of
  `submission/04_Demo.txt` (as `v1.0`).
- The website files deployed to InfinityFree are exactly `src/` at this tag (no build step).

## Launch date

5 December 2026 (first upload and hosted tests). Deadline: 6 December 2026, 23:59 (UTC+5).

## Deployment steps (as performed)

1. InfinityFree dashboard → Hosting Accounts → Create Account → free subdomain
   `tsis01-24b03166.free.je` → status Active.
2. SSL: the SSL Certificates page reported that free subdomains "are automatically protected by a
   system-wide certificate", so no certificate request was needed. Verified the padlock.
3. Manage → File Manager → `htdocs/`: uploaded the contents of `src/` (prepared as a ZIP of `src/`).
4. First attempt returned **403 Forbidden** because the files were not directly in `htdocs/`
   (no `index.html` at the root). Moved them to the root of `htdocs/`; the site then opened.
5. Ran the hosted-site tests below.
6. Update after adding my project role: re-uploaded `index.html` and `js/i18n.js`. The re-check
   showed the browser still used the cached old `i18n.js` (defect D-06), so CSS/JS URLs got a
   `?v=1.0` version query; `index.html` and `404.html` were uploaded again (the first attempt used
   an old copy and was repeated). Final check T-28: every hosted file is byte-identical in size to
   `src/` at the release.

## Screenshots

All in `docs/evidence/screenshots/` (taken from the live URL on 5 Dec 2026):

| File | What it shows |
| --- | --- |
| `hosted-desktop-kk.png`, `hosted-desktop-ru.png`, `hosted-desktop-en.png` | Home page at 1280 px in each language |
| `hosted-mobile-kk.png`, `hosted-mobile-ru.png`, `hosted-mobile-en.png` | Home page at 375 px (mobile emulation, device scale 2) |
| `hosted-404-ru.png` | Custom 404 page at a nested missing URL |
| `local-*.png` | Same views from the local preview before upload |

## Checks on hosted site

| Check | Result | Test |
| --- | --- | --- |
| Opens over HTTPS with a valid certificate; `http://` redirects to `https://` keeping `?lang=` | PASS | T-18, T-19 |
| All assets load (HTTP 200): CSS, 3 JS files, 2 SVGs, 404.html; no `http://` resources; only own host | PASS | T-18 |
| Every language complete on the live site (all `data-i18n` texts and titles equal the dictionary), `<html lang>` = kk/ru/en | PASS | T-20 |
| UTF-8, Kazakh letters ә ғ қ ң ө ұ ү і render, no replacement characters | PASS | T-20 |
| No horizontal scroll at 375 px in kk/ru/en | PASS | T-25 |
| Custom 404 at a nested path, styled, translated, home link keeps the language | PASS | T-13 |
| Security headers present (HSTS, CSP, nosniff, X-Frame-Options, Referrer-Policy) | PASS | T-19 |
| Page weight 23.5 KB transferred, 6 requests, no third parties | PASS | T-22 |
| Navigation, form validation and links on a real phone (manual tester) | PASS, no problems reported | T-26 |
| Hosted files identical to `src/` at the release, new texts visible despite caching | PASS | T-28 |

## Hosting limitations

- **Browser check:** InfinityFree serves a JavaScript "browser check" to new visitors and sets its
  own `__test` cookie. Real browsers pass automatically; command-line tools such as `curl` and some
  bots only receive the check page. This cookie is mentioned in the site's privacy section.
- **No custom SSL certificate** for free subdomains — the platform's shared certificate is used.
- **No outgoing e-mail** (PHP `mail()` disabled on the free plan) — reason for the GitHub-issue
  contact form (DD-03).
- **Daily hit and CPU limits** on the free plan; enough for a personal site, but heavy automated
  testing could temporarily suspend the account.
- **Caching:** `Cache-Control` from the host is `max-age=0` for HTML; static files may be cached by
  browsers for 7–30 days (`mod_expires`), so after an update a hard refresh may be needed.
- **Free subdomain** on `free.je`; no custom domain was registered.
