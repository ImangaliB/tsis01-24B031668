#!/usr/bin/env python3
"""Automated static checks for the TSIS #01 website (standard library only).

Usage:  python3 tools/check_site.py [path/to/src]
Exit code 0 = all checks passed, 1 = at least one failure.

It checks the rules from the submission guide and the NFRs in docs/01_requirements.md:
markers for the grading script, metadata, alt text, HTTPS-only assets, broken local links,
translation completeness (kk/ru/en), unsafe DOM APIs, secrets and page weight.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "src")
SRC = os.path.abspath(SRC)
PAGES = ["index.html", "404.html"]
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
LANGS = ["en", "ru", "kk"]
KAZAKH_LETTERS = set("әғқңөұүһіӘҒҚҢӨҰҮҺІ")
# Values allowed to be identical in every language (proper names, codes, URLs).
SAME_OK = re.compile(r"^(https?://\S+|[A-Z0-9 +#./\-–()]{1,40}|Imangali Bazarbay|KBTU|GitHub|Student Marketplace|IB|404|ҚАЗ|РУС|ENG)$")

results = []


def check(name, ok, detail=""):
    results.append((ok, name, detail))


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []          # (tag, attrs dict)
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "title":
            self._in_title = True

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_i18n():
    text = read(os.path.join(SRC, "js", "i18n.js"))
    body = text[text.index("=") + 1:].strip().rstrip(";")
    return json.loads(body)


def main():
    # ---------- dictionary ----------
    try:
        i18n = load_i18n()
        check("i18n.js parses as JSON", True)
    except Exception as exc:  # noqa: BLE001
        check("i18n.js parses as JSON", False, str(exc))
        i18n = {}

    if i18n:
        check("i18n has en, ru, kk", all(l in i18n for l in LANGS), str(list(i18n)))
        base = set(i18n.get("en", {}))
        for lang in LANGS:
            keys = set(i18n.get(lang, {}))
            missing, extra = base - keys, keys - base
            check(f"i18n[{lang}] has the same keys as en", not missing and not extra,
                  f"missing={sorted(missing)[:5]} extra={sorted(extra)[:5]}")
            empty = [k for k, v in i18n.get(lang, {}).items() if not str(v).strip()]
            check(f"i18n[{lang}] has no empty values", not empty, str(empty[:5]))
        for lang in ("ru", "kk"):
            same = [k for k, v in i18n.get(lang, {}).items()
                    if v == i18n["en"].get(k) and not SAME_OK.match(str(v))]
            check(f"i18n[{lang}] has no untranslated (English) values", not same, str(same[:8]))
        kk_text = "".join(str(v) for v in i18n.get("kk", {}).values())
        check("kk text uses Kazakh-specific letters", len(KAZAKH_LETTERS & set(kk_text)) >= 6,
              "".join(sorted(KAZAKH_LETTERS & set(kk_text))))
        cyr = sum(1 for v in i18n.get("ru", {}).values() if re.search("[а-яА-Я]", str(v)))
        check("ru text is Cyrillic", cyr >= len(i18n.get("ru", {})) * 0.8, f"{cyr} cyrillic values")

    # ---------- pages ----------
    for page in PAGES:
        path = os.path.join(SRC, page)
        if not os.path.exists(path):
            check(f"{page} exists", False)
            continue
        html = read(path)
        c = Collector()
        c.feed(html)
        tags = c.tags
        attrs_of = lambda t: [a for tag, a in tags if tag == t]  # noqa: E731

        check(f"{page}: <meta charset=utf-8>", any(a.get("charset", "").lower() == "utf-8" for a in attrs_of("meta")))
        check(f"{page}: viewport meta", any(a.get("name") == "viewport" for a in attrs_of("meta")))
        check(f"{page}: meaningful <title>", len(c.title.strip()) >= 10, c.title.strip())
        html_tag = attrs_of("html")
        check(f"{page}: <html lang> set", bool(html_tag and html_tag[0].get("lang") in LANGS))
        testids = {a.get("data-testid") for _, a in tags if a.get("data-testid")}
        for l in ("kk", "ru", "en"):
            check(f"{page}: button data-testid=lang-{l}", f"lang-{l}" in testids)
        imgs = attrs_of("img")
        check(f"{page}: every <img> has alt", all("alt" in a for a in imgs), f"{len(imgs)} images")

        # translation keys used by the page exist
        if i18n:
            used = {a["data-i18n"] for _, a in tags if "data-i18n" in a}
            for _, a in tags:
                for pair in a.get("data-i18n-attr", "").split(";"):
                    if ":" in pair:
                        used.add(pair.split(":", 1)[1].strip())
            unknown = sorted(k for k in used if k not in i18n.get("en", {}))
            check(f"{page}: all data-i18n keys exist in dictionary", not unknown, str(unknown[:5]))

        # links and assets
        bad_rel, missing_files, insecure = [], [], []
        for tag, a in tags:
            for attr in ("href", "src"):
                url = a.get(attr)
                if not url:
                    continue
                if url.startswith("http://"):
                    insecure.append(url)
                if a.get("target") == "_blank" and not {"noopener", "noreferrer"} <= set(a.get("rel", "").split()):
                    bad_rel.append(url)
                if not re.match(r"^(https:|mailto:|#|data:|\?|/$)", url):
                    local = url.split("#")[0].split("?")[0].lstrip("/")
                    if local and not os.path.exists(os.path.join(SRC, local)):
                        missing_files.append(url)
        check(f"{page}: no http:// links or assets", not insecure, str(insecure))
        check(f"{page}: local links/assets exist", not missing_files, str(missing_files))
        check(f"{page}: target=_blank links use rel=noopener noreferrer", not bad_rel, str(bad_rel))

    index = read(os.path.join(SRC, "index.html"))
    ic = Collector()
    ic.feed(index)
    sections = {a.get("data-section") for _, a in ic.tags if a.get("data-section")}
    for s in SECTIONS:
        check(f"index.html: data-section={s}", s in sections)
    check("index.html: menu button data-testid=menu",
          any(a.get("data-testid") == "menu" for _, a in ic.tags))
    first_link = next((a for tag, a in ic.tags if tag == "a"), {})
    check("index.html: first link is the skip link", first_link.get("href", "").startswith("#main"), str(first_link))

    # ---------- code hygiene / security ----------
    insecure_any, secrets, unsafe = [], [], []
    total = 0
    secret_re = re.compile(r"(password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"]{4,}", re.I)
    for root, _, files in os.walk(SRC):
        for name in files:
            p = os.path.join(root, name)
            total += os.path.getsize(p)
            if name.endswith((".html", ".css", ".js", ".svg", ".htaccess")) or name == ".htaccess":
                text = read(p)
                for m in re.finditer(r"http://[^\s\"')]+", text):
                    if not m.group(0).startswith("http://www.w3.org/"):  # XML namespaces are not requests
                        insecure_any.append(f"{name}: {m.group(0)}")
                if secret_re.search(text):
                    secrets.append(name)
                if name.endswith(".js") and re.search(r"\.(inner|outer)HTML\s*\+?=|insertAdjacentHTML|document\.write|eval\(|new Function|javascript:", text):
                    unsafe.append(name)
    check("no http:// URLs in any source file", not insecure_any, str(insecure_any[:5]))
    check("no secrets in source files", not secrets, str(secrets))
    check("no innerHTML/eval/document.write in JS", not unsafe, str(unsafe))
    check("total size of src/ < 150 KB", total < 150 * 1024, f"{total / 1024:.1f} KB")
    ht = read(os.path.join(SRC, ".htaccess")) if os.path.exists(os.path.join(SRC, ".htaccess")) else ""
    check(".htaccess redirects to https", bool(re.search(r"^\s*RewriteRule .*https://", ht, re.M)))
    for header in ("Content-Security-Policy", "X-Content-Type-Options", "Strict-Transport-Security", "Referrer-Policy"):
        check(f".htaccess sets {header}", header in ht)

    # ---------- privacy and structure (review finding R-03) ----------
    site_text = "".join(read(os.path.join(r, n)) for r, _, fs in os.walk(SRC) for n in fs
                        if n.endswith((".html", ".js", ".css")))
    check("no e-mail address or phone number in the site", not re.search(
        r"[\w.+-]+@[\w-]+\.[a-z]{2,}|\+?[78][\s(-]*7\d{2}[\s)-]*\d{3}", site_text))
    check("exactly one <h1> in index.html", sum(1 for t, _ in ic.tags if t == "h1") == 1)
    subjects = re.search(r'data-section="subjects".*?</section>', index, re.S)
    check("subjects section lists 10 subjects (AC-07)", bool(subjects) and subjects.group(0).count('data-i18n="subj.') - 2 == 20,
          "name+desc keys found: " + str(subjects.group(0).count('data-i18n="subj.') - 2 if subjects else 0))
    labelled = {a.get("for") for t, a in ic.tags if t == "label"}
    fields = [a.get("id") for t, a in ic.tags if t in ("input", "textarea", "select")]
    check("every form field has a <label for>", all(f in labelled for f in fields), str(fields))
    if i18n:
        used_all = set(re.findall(r'data-i18n(?:-attr)?="([^"]+)"', site_text))
        flat = set()
        for u in used_all:
            flat |= {p.split(":", 1)[-1].strip() for p in u.split(";")}
        flat |= set(re.findall(r"'((?:form|ui|nav)\.[a-z.]+[A-Za-z]*)'", site_text))
        unused = sorted(k for k in i18n["en"] if k not in flat)
        check("no unused dictionary keys", not unused, str(unused[:8]))

    # ---------- report ----------
    failed = 0
    for ok, name, detail in results:
        status = "PASS" if ok else "FAIL"
        failed += not ok
        print(f"[{status}] {name}" + (f"  ({detail})" if detail and (not ok or 'KB' in detail) else ""))
    print(f"\n{len(results) - failed}/{len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
