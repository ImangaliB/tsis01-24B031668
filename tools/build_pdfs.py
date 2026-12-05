#!/usr/bin/env python3
"""Build submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.

The Markdown and CSV files in docs/ and ai/ are the working sources; the PDFs are generated from
them so that they always say the same thing (submission guide rule).

Requirements: pandoc and Google Chrome (headless print to PDF).
Usage: python3 tools/build_pdfs.py
"""
import csv
import html
import os
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: A4; margin: 16mm 14mm; }
body { font-family: -apple-system, "Segoe UI", Roboto, Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1d1f24; }
h1 { font-size: 20pt; color: #0a4f44; border-bottom: 2px solid #0f6b5c; padding-bottom: 4px; page-break-before: always; }
h1.first, .cover h1 { page-break-before: avoid; }
h2 { font-size: 14pt; color: #0f6b5c; margin-top: 18px; }
h3 { font-size: 12pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 8.5pt; page-break-inside: auto; }
th, td { border: 1px solid #c9c6bc; padding: 3px 5px; vertical-align: top; text-align: left; word-break: break-word; }
th { background: #e1efeb; }
tr { page-break-inside: avoid; }
code { font-family: Menlo, Consolas, monospace; font-size: 8.5pt; background: #f1efe8; padding: 0 2px; }
pre { background: #f6f5f0; border: 1px solid #ddd9cd; padding: 6px; font-size: 7.8pt; white-space: pre-wrap; word-break: break-word; }
pre code { background: none; }
img.diagram { max-width: 100%; max-height: 230mm; display: block; margin: 8px auto; border: 1px solid #ddd; }
img.shot { width: 48%; margin: 1%; border: 1px solid #ccc; vertical-align: top; }
.cover { text-align: center; padding-top: 60mm; }
.cover p { font-size: 12pt; }
.small { font-size: 9pt; color: #4f5560; }
"""


def md_to_html(path, shift=0):
    args = ["pandoc", path, "-f", "gfm", "-t", "html"]
    if shift:
        args.append(f"--shift-heading-level-by={shift}")
    return subprocess.run(args, capture_output=True, text=True, check=True).stdout


def csv_to_html(path, caption):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    out = [f"<h2>{html.escape(caption)}</h2><table><tr>"]
    out += [f"<th>{html.escape(c)}</th>" for c in rows[0]]
    out.append("</tr>")
    for r in rows[1:]:
        out.append("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>")
    out.append("</table>")
    return "".join(out)


def img(rel, cls="diagram", alt=""):
    return f'<img class="{cls}" src="file://{os.path.join(ROOT, rel)}" alt="{html.escape(alt)}">'


def print_pdf(body, out_pdf, title):
    doc = f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(doc)
        tmp_path = tmp.name
    profile = tempfile.mkdtemp()
    subprocess.run([CHROME, "--headless=new", f"--user-data-dir={profile}", "--allow-file-access-from-files",
                    "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", f"file://{tmp_path}"],
                   check=True, capture_output=True, timeout=120)
    os.unlink(tmp_path)
    print("wrote", os.path.relpath(out_pdf, ROOT))


def cover(title, subtitle):
    return f"""<div class="cover"><h1 class="first">{title}</h1>
<p>{subtitle}</p>
<p>Bazarbay Imangali · Student ID 24B031668 · Group Thu, 14 - 17</p>
<p>Software Engineering · Teacher-Supervised Individual Study #01 · KBTU</p>
<p class="small">Generated from the Markdown/CSV sources in https://github.com/ImangaliB/tsis01-24B031668 (tag v1.0)</p></div>"""


def report():
    d = lambda name: os.path.join(ROOT, "docs", name)  # noqa: E731
    parts = [cover("TSIS #01 — Engineering Report", "Vibe-coded trilingual personal website")]
    parts.append("<h1>Contents</h1><ol>" + "".join(f"<li>{t}</li>" for t in [
        "Requirements baseline and Agile plan (T1)", "Content, privacy and ethics (T2)",
        "Software design and UML (T3)", "Implementation and repository (T4, T5)",
        "Testing, security and quality (T6)", "AI workflow and agentic review (T7)",
        "Deployment and launch evidence (T8)", "Reflection", "Supervision checkpoints"]) + "</ol>")
    parts.append(md_to_html(d("01_requirements.md")))
    parts.append(csv_to_html(d("requirements.csv"), "docs/requirements.csv"))
    parts.append(md_to_html(d("02_content_privacy.md")))
    parts.append(md_to_html(d("03_design.md")))
    parts.append("<h2>Diagrams (rendered from the editable sources)</h2>")
    for f, alt in [("sitemap.svg", "Sitemap"), ("wireframe-desktop.svg", "Desktop wireframe"),
                   ("wireframe-mobile.svg", "Mobile wireframe"), ("usecase.svg", "Use-case diagram"),
                   ("sequence-language.svg", "Sequence diagram: language switching"),
                   ("component.svg", "Component diagram")]:
        parts.append(f"<h3>{alt} — docs/diagrams/{f}</h3>" + img(f"docs/diagrams/{f}", alt=alt))
    parts.append(md_to_html(os.path.join(ROOT, "README.md")).replace("<h1", "<h1 style='page-break-before:always'", 1))
    parts.append(md_to_html(os.path.join(ROOT, "AGENTS.md")))
    parts.append(md_to_html(os.path.join(ROOT, "LICENSES.md")))
    parts.append(md_to_html(d("04_testing.md")))
    parts.append(csv_to_html(d("tests.csv"), "docs/tests.csv — executed tests"))
    shots = sorted(f for f in os.listdir(d("evidence/screenshots")) if f.endswith(".png"))
    cells = []
    for f in shots:
        src = os.path.join(ROOT, "docs", "evidence", "screenshots", f)
        cells.append(f"<div style='display:inline-block;width:48%;margin:1%;vertical-align:top'>"
                     f"<p class='small'>{f}</p><img src='file://{src}' alt='{f}' style='width:100%;border:1px solid #ccc'></div>")
    parts.append("<h2>Screenshots</h2>" + "".join(cells))
    parts.append(md_to_html(d("05_ai_review.md")))
    parts.append(md_to_html(d("06_deployment.md")))
    parts.append(md_to_html(d("07_reflection.md")))
    parts.append(md_to_html(d("08_checkpoints.md")))
    print_pdf("".join(parts), os.path.join(ROOT, "submission", "01_Report.pdf"), "TSIS #01 Report")


def ai_evidence():
    parts = [cover("TSIS #01 — AI Evidence", "Exact prompts, complete responses and my evaluation")]
    parts.append(md_to_html(os.path.join(ROOT, "docs", "05_ai_review.md")))
    for name in sorted(os.listdir(os.path.join(ROOT, "ai"))):
        if not name.startswith("exchange-"):
            continue
        path = os.path.join(ROOT, "ai", name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        meta, body = text.split("---", 2)[1], text.split("---", 2)[2]
        meta_rows = "".join(f"<tr><th>{html.escape(k.strip())}</th><td>{html.escape(v.strip())}</td></tr>"
                            for k, v in (line.split(":", 1) for line in meta.strip().splitlines()))
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
            tmp.write(body)
        parts.append(f"<h1>ai/{name}</h1><table>{meta_rows}</table>" + md_to_html(tmp.name))
        os.unlink(tmp.name)
        if name == "exchange-03.md":
            parts.append(md_to_html(os.path.join(ROOT, "docs", "evidence", "test-plan-ai-response.md"), shift=1))
    print_pdf("".join(parts), os.path.join(ROOT, "submission", "03_AI_Evidence.pdf"), "TSIS #01 AI Evidence")


if __name__ == "__main__":
    report()
    ai_evidence()
