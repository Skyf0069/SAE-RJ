"""Transforme les guides Markdown en PDF au thème AMeTICE.

    pip install markdown      (et Chromium installé)
    python guides/generer_guides.py
"""
import os
import pathlib
import shutil
import subprocess

import markdown

ICI = pathlib.Path(__file__).resolve().parent
THEME = (ICI.parent / "rapports" / "theme-ametice.css").read_text(encoding="utf-8")
PLUS = """
@page{margin:14mm 0 16mm;@bottom-center{content:counter(page) " / " counter(pages);font-size:8pt;color:#5b616b}} body{font-size:10.5pt}
.wrap{padding-top:14px;padding-bottom:0} h1{font-size:1.7rem}
h2,h3{break-after:avoid} table,pre,blockquote,p:has(img){break-inside:avoid}
table{width:100%;border-collapse:collapse;background:#fff;font-size:.9em;margin:10px 0}
th{background:#1b2a59;color:#fff;text-align:left} th,td{padding:7px 10px;border:1px solid #e2e5ea;vertical-align:top}
body{background:#fff} .wrap{background:#fff}
img{display:block;width:80%;margin:0 auto;border:1px solid #e2e5ea;border-radius:8px} pre{white-space:pre-wrap;word-break:break-word}
pre code{background:none;padding:0;color:inherit} a{color:#1b2a59}
blockquote{margin:12px 0;padding:8px 16px;background:#fff;border-left:4px solid #cbb359}
"""

navigateur = (os.environ.get("CHROMIUM") or shutil.which("chromium")
              or shutil.which("google-chrome") or "/opt/pw-browsers/chromium")

for source in sorted(ICI.glob("guide-*.md")):
    corps = markdown.markdown(source.read_text(encoding="utf-8"),
                              extensions=["tables", "fenced_code", "sane_lists"])
    page = ICI / (source.stem + ".tmp.html")
    page.write_text(
        f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{source.stem}</title>'
        f"<style>{THEME}{PLUS}</style></head><body>"
        '<div class="bar"><span class="t">SAÉ 3.02 · LINRJ</span>'
        '<span class="r">Jonathan BALBAS · Rayane OUERTANI · BUT R&amp;T 2A</span></div>'
        f'<div class="wrap">{corps}</div></body></html>', encoding="utf-8")
    pdf = source.with_suffix(".pdf")
    subprocess.run([navigateur, "--headless", "--no-sandbox", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}", page.as_uri()],
                   check=True, capture_output=True, timeout=60)
    page.unlink()
    print(pdf.name)
