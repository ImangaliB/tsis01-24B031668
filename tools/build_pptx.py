#!/usr/bin/env python3
"""Build submission/05_presentation.pptx from the repository data (python-pptx).

Usage: python3 tools/build_pptx.py   (needs: pip install python-pptx)
Numbers (tests, requirements, review decisions) are read from docs/*.csv and docs/05_ai_review.md,
so the deck matches the report.
"""
import csv
import json
import os
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DARK = RGBColor(0x0A, 0x3D, 0x35)
ACCENT = RGBColor(0x0F, 0x6B, 0x5C)
SOFT = RGBColor(0xE1, 0xEF, 0xEB)
TEXT = RGBColor(0x1D, 0x1F, 0x24)
MUTED = RGBColor(0x4F, 0x55, 0x60)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GOLD = RGBColor(0xF2, 0xC1, 0x4E)
FONT_HEAD, FONT_BODY = "Cambria", "Calibri"

sub = json.load(open(os.path.join(ROOT, "submission.json"), encoding="utf-8"))
reqs = list(csv.DictReader(open(os.path.join(ROOT, "docs", "requirements.csv"), encoding="utf-8")))
tests = list(csv.DictReader(open(os.path.join(ROOT, "docs", "tests.csv"), encoding="utf-8")))
review = open(os.path.join(ROOT, "docs", "05_ai_review.md"), encoding="utf-8").read()
count = lambda t: sum(1 for r in reqs if r["type"] == t)  # noqa: E731
passed = sum(1 for t in tests if t["result"] == "PASS")
decisions = {d: len(re.findall(rf"\| {d} \|", review)) for d in ("accepted", "corrected", "rejected")}
n_ex = len([f for f in os.listdir(os.path.join(ROOT, "ai")) if f.startswith("exchange-")])
SITE = sub["site_url"]

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def text(slide, x, y, w, h, value, size=16, color=TEXT, bold=False, font=FONT_BODY, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", 0)
    lines = value if isinstance(value, list) else [value]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = line
        r.font.size, r.font.bold, r.font.italic = Pt(size), bold, italic
        r.font.color.rgb, r.font.name = color, font
    return box


def card(slide, x, y, w, h, fill=SOFT):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = 0.08
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def circle(slide, x, y, d, label, fill=ACCENT, color=WHITE, size=16):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    tf = s.text_frame
    tf.margin_left = tf.margin_right = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.size, r.font.bold, r.font.color.rgb, r.font.name = Pt(size), True, color, FONT_BODY
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return s


def title(slide, value, kicker=None):
    if kicker:
        text(slide, 0.7, 0.45, 12, 0.35, kicker.upper(), 12, ACCENT, True)
    text(slide, 0.7, 0.8, 12, 0.9, value, 34, TEXT, True, FONT_HEAD)


def notes(slide, value):
    slide.notes_slide.notes_text_frame.text = value


# 1 — title
s = prs.slides.add_slide(BLANK)
bg(s, DARK)
circle(s, 0.9, 1.2, 1.4, "IB", ACCENT, WHITE, 36)
text(s, 0.9, 3.0, 11.5, 1.0, "Vibe-coded trilingual personal website", 40, WHITE, True, FONT_HEAD)
text(s, 0.9, 4.1, 11.5, 0.5, "Software Engineering · TSIS #01 · KBTU", 20, SOFT)
text(s, 0.9, 5.2, 11.5, 1.2, [f"Bazarbay Imangali · 24B031668 · {sub['group']}", f"Live site: {SITE}",
                              "Repository: " + sub["repo_url"] + " (tag v1.0)"], 16, WHITE)
notes(s, "Introduce the project: a personal website in Kazakh, Russian and English, built with Claude Code "
         "and documented as one traceable engineering process.")

# 2 — at a glance
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "The project at a glance", "Overview")
stats = [("3", "languages: kk · ru · en"), (f"{count('FR')} + {count('NFR')}", "functional + non-functional requirements"),
         (f"{passed}/{len(tests)}", "executed tests passed"), (str(n_ex), "documented AI exchanges")]
for i, (big, small) in enumerate(stats):
    x = 0.7 + i * 3.05
    card(s, x, 2.1, 2.8, 2.6)
    text(s, x + 0.25, 2.4, 2.3, 1.1, big, 48, ACCENT, True, FONT_HEAD)
    text(s, x + 0.25, 3.6, 2.3, 0.9, small, 15, MUTED)
text(s, 0.7, 5.2, 12, 1.4, ["Static HTML, CSS and JavaScript on InfinityFree over HTTPS — no frameworks, CDNs, trackers or login.",
                            f"Requirements → design → AI generation → tests → agentic review → deployment, all traced by IDs (FR, NFR, US, AC, T, R)."], 16)
notes(s, "Key numbers come straight from requirements.csv and tests.csv.")

# 3 — history timeline
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "Development history", "From first prompt to launch")
steps = [("1", "Requirements", "12 FR, 8 NFR, 9 user stories, 13 acceptance criteria, backlog in 2 iterations"),
         ("2", "Design", "Sitemap, desktop/mobile wireframes, use-case, sequence and component UML"),
         ("3", "First prompt", "Context-engineered prompt → first version generated by a Claude Code agent"),
         ("4", "Test & debug", "Browser tests found D-01 (URL too long) and D-02 (320 px overflow)"),
         ("5", "Review", "Agentic review: 12 findings, verified one by one"),
         ("6", "Launch", "Upload to InfinityFree, HTTPS, hosted tests, tag v1.0")]
line = s.shapes.add_connector(1, Inches(1.2), Inches(2.55), Inches(12.1), Inches(2.55))
line.line.color.rgb = SOFT
line.line.width = Pt(4)
for i, (n, head, body) in enumerate(steps):
    x = 0.75 + i * 2.1
    circle(s, x + 0.2, 2.15, 0.8, n)
    text(s, x, 3.2, 1.95, 0.4, head, 17, TEXT, True)
    text(s, x, 3.7, 1.95, 2.6, body, 13, MUTED)
notes(s, "Two iterations: iteration 1 = skeleton, languages, education; iteration 2 = remaining content, form, 404, quality.")

# 4 — key features
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "Key features and attributes", "What the visitor gets")
feats = [("ҚАЗ · РУС · ENG", "Language buttons on every page; html lang, title and meta follow; choice remembered"),
         ("Mobile first", "No horizontal scroll from 320 px; sticky header with menu; desktop sidebar"),
         ("Accessible", "Skip link, landmarks, visible focus, AA contrast, aria-live errors, reduced motion"),
         ("Private by design", "No phone, address, grades or e-mail; no cookies or trackers"),
         ("Safe contact form", "Localized validation; opens a prefilled GitHub issue; nothing stored"),
         ("Secure hosting", "HTTPS redirect, HSTS, CSP 'self', nosniff, frame protection")]
for i, (head, body) in enumerate(feats):
    x, y = 0.7 + (i % 3) * 4.05, 2.0 + (i // 3) * 2.45
    card(s, x, y, 3.8, 2.15)
    text(s, x + 0.25, y + 0.25, 3.3, 0.5, head, 18, ACCENT, True)
    text(s, x + 0.25, y + 0.85, 3.3, 1.2, body, 14, TEXT)
notes(s, "Each feature traces to requirements: FR-02/03, NFR-01, NFR-03, NFR-04, FR-09, NFR-05.")

# 5 — screenshots
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "The website", "Desktop and mobile")
shots = os.path.join(ROOT, "docs", "evidence", "screenshots")
desk = "hosted-desktop-kk.png" if os.path.exists(os.path.join(shots, "hosted-desktop-kk.png")) else "local-desktop-kk.png"
mob = "hosted-mobile-ru.png" if os.path.exists(os.path.join(shots, "hosted-mobile-ru.png")) else "local-mobile-ru.png"
s.shapes.add_picture(os.path.join(shots, desk), Inches(0.7), Inches(1.9), height=Inches(5.0))
s.shapes.add_picture(os.path.join(shots, mob), Inches(10.0), Inches(1.9), height=Inches(5.0))
text(s, 0.7, 6.95, 12, 0.4, f"Left: desktop in Kazakh ({desk}). Right: mobile in Russian ({mob}).", 11, MUTED)
notes(s, "Show the live site during the demo: switch languages, open the menu, submit the empty form.")

# 6 — architecture
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "Architecture and design decisions", "How it works")
boxes = [("index.html / 404.html", "structure + English fallback"), ("js/i18n.js", "all texts: en · ru · kk"),
         ("js/app.js", "switcher · menu · form"), ("css/style.css", "design tokens, responsive"),
         (".htaccess", "HTTPS · headers · 404")]
for i, (head, body) in enumerate(boxes):
    y = 1.9 + i * 0.98
    card(s, 0.7, y, 4.6, 0.82)
    text(s, 0.95, y + 0.1, 4.2, 0.35, head, 15, ACCENT, True)
    text(s, 0.95, y + 0.45, 4.2, 0.3, body, 12, MUTED)
decs = [("DD-01", "One page + dictionary instead of 3 copies of HTML", "languages cannot drift; text depends on JS (English fallback)"),
        ("DD-02", "No framework, CDN or web fonts", "privacy, no mixed content, 84 KB; more hand-written CSS"),
        ("DD-03", "Form opens a GitHub issue instead of PHP mail", "works on free static hosting; visitor needs GitHub")]
for i, (idd, head, trade) in enumerate(decs):
    y = 1.9 + i * 1.62
    circle(s, 5.9, y + 0.05, 0.75, idd[-2:], ACCENT, WHITE, 14)
    text(s, 6.85, y, 5.9, 0.5, head, 17, TEXT, True)
    text(s, 6.85, y + 0.55, 5.9, 0.9, "Trade-off: " + trade, 14, MUTED, italic=True)
notes(s, "Language switching: ?lang → localStorage → browser language → English; textContent only.")

# 7 — challenges
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "Challenges and how they were solved", "Defects found by testing and review")
ch = [("D-01", "2000 Kazakh letters → 9903-char GitHub URL", "Limit 1000 chars + 8000-char guard; worst case 7045"),
      ("D-02", "«Конфиденциальность» overflowed a 320 px screen", "Headings wrap: overflow-wrap anywhere"),
      ("D-03", "My checker passed without the HTTPS rule", "Stronger checks, proved by a mutation test"),
      ("D-05", "404 page broke at nested URLs; trademarked GitHub logo", "Root-relative paths; my own icon")]
for i, (idd, prob, fix) in enumerate(ch):
    x, y = 0.7 + (i % 2) * 6.1, 1.95 + (i // 2) * 2.5
    card(s, x, y, 5.8, 2.2)
    text(s, x + 0.25, y + 0.2, 5.3, 0.4, idd, 14, ACCENT, True)
    text(s, x + 0.25, y + 0.6, 5.3, 0.8, prob, 16, TEXT, True)
    text(s, x + 0.25, y + 1.4, 5.3, 0.7, "Fix: " + fix, 14, MUTED)
notes(s, "Also: translation quality in Kazakh, free hosting limits (browser check, no mail).")

# 8 — AI workflow
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "AI workflow and agentic review", "Claude Code · Claude Opus 5.5")
for i, (k, v) in enumerate([("accepted", decisions["accepted"]), ("corrected", decisions["corrected"]), ("rejected", decisions["rejected"])]):
    x = 0.7 + i * 2.2
    card(s, x, 2.0, 2.0, 2.0)
    text(s, x, 2.2, 2.0, 0.9, str(v), 48, ACCENT, True, FONT_HEAD, PP_ALIGN.CENTER)
    text(s, x, 3.2, 2.0, 0.5, k, 16, MUTED, align=PP_ALIGN.CENTER)
text(s, 0.7, 4.4, 6.4, 2.6, ["Every prompt carried requirements, AGENTS.md, the exact files and the checker as acceptance test.",
                             "Review findings verified before deciding; example rejected: autocomplete change (R-12)."], 15)
stages = ["planning", "implementation", "testing", "debugging", "refactoring", "review"]
for i, st in enumerate(stages):
    y = 2.0 + i * 0.8
    circle(s, 7.8, y, 0.6, f"{i + 1:02d}", ACCENT, WHITE, 12)
    text(s, 8.6, y + 0.12, 4.0, 0.4, f"exchange-{i + 1:02d}: {st}", 16, TEXT)
notes(s, "Exact prompts and complete responses are in 03_AI_Evidence.pdf.")

# 9 — testing
s = prs.slides.add_slide(BLANK)
bg(s, WHITE)
title(s, "Testing, security and quality", "Evidence")
cats = {}
for t in tests:
    cats[t["category"]] = cats.get(t["category"], 0) + 1
for i, (c, n) in enumerate(sorted(cats.items(), key=lambda kv: -kv[1])):
    y = 1.95 + i * 0.47
    text(s, 0.7, y, 2.4, 0.4, c, 15, TEXT)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.1), Inches(y + 0.07), Inches(0.55 * n), Inches(0.28))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()
    text(s, 3.2 + 0.55 * n, y, 0.6, 0.4, str(n), 14, MUTED)
card(s, 7.6, 1.95, 5.0, 4.9)
text(s, 7.9, 2.2, 4.5, 4.5, [f"{passed} of {len(tests)} tests PASS (tests.csv)",
                             "Every AC-01…AC-13 mapped to a test",
                             "60 automated checks (tools/check_site.py)",
                             "Manual test with another person",
                             "HTTPS + HSTS + CSP; no secrets in git history",
                             "Hosted site checked in kk, ru, en on desktop and phone"], 16, TEXT)
notes(s, "Tests per category; details and defects in 04_testing.md.")

# 10 — summary
s = prs.slides.add_slide(BLANK)
bg(s, DARK)
text(s, 0.9, 0.8, 11.5, 0.9, "Summary of the report", 36, WHITE, True, FONT_HEAD)
lims = sub.get("known_limitations") or []
text(s, 0.9, 1.9, 6.0, 4.8, ["T1–T3: requirements, privacy, design and UML written before code",
                             "T4–T5: AI-generated first version refined to full kk/ru/en",
                             "T6–T7: traced tests, real defects found and fixed, agentic review",
                             "T8: deployed on InfinityFree over HTTPS, tagged v1.0"], 17, WHITE)
text(s, 7.4, 1.9, 5.2, 0.5, "Known limitations", 18, GOLD, True)
text(s, 7.4, 2.5, 5.2, 3.0, lims[:4] or ["See 04_Demo.txt"], 14, SOFT)
text(s, 7.4, 5.4, 5.2, 0.5, "Next improvement", 18, GOLD, True)
text(s, 7.4, 5.95, 5.2, 1.0, "Pre-render each language as static HTML for search engines and no-JS visitors", 14, SOFT)
notes(s, "Close with the live demo and questions.")

out = os.path.join(ROOT, "submission", "05_presentation.pptx")
prs.save(out)
print("wrote", os.path.relpath(out, ROOT), len(prs.slides), "slides")
