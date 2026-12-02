#!/usr/bin/env python3
"""Build the interim (Phases 1-2) research PDF from the markdown research notes.

Usage:  python3 build/build_interim_pdf.py
Output: ULTIMATE_AI_DEVELOPMENT_PLATFORM_RESEARCH_2026_INTERIM_PHASES_1-2.pdf (research folder root)

The markdown notes are the single source of truth; this script only styles them.
Rendering uses the pre-installed Chromium through Playwright (render_pdf.js).
"""
import csv
import html
import re
import subprocess
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
OUT_HTML = BUILD / "interim_report.html"
OUT_PDF = ROOT / "ULTIMATE_AI_DEVELOPMENT_PLATFORM_RESEARCH_2026_INTERIM_PHASES_1-2.pdf"

TITLE = "THE WORLD’S BEST AI SOFTWARE DEVELOPMENT PLATFORM"
SUBTITLE = "GLOBAL RESEARCH REPORT 2026"


def md_to_html(text: str, prefix: str) -> str:
    """Convert markdown to HTML with prefixed heading ids and PDF-safe links."""
    text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)

    def slugify(value, separator):
        s = re.sub(r"[^\w\s-]", "", value).strip().lower()
        return f"{prefix}-" + re.sub(r"[\s_-]+", separator, s)

    out = markdown.markdown(
        text,
        extensions=["tables", "sane_lists", "toc"],
        extension_configs={"toc": {"slugify": slugify}},
    )
    # Relative links (to other notes in the repo) do not exist inside the PDF: show them as references.
    out = re.sub(r'<a href="(?!https?://|#)[^"]*">(.*?)</a>', r'<span class="ref">\1</span>', out)
    # Bare URLs (the source tables list them as plain text) become clickable links.
    def autolink(m):
        lead, url = m.group(1), m.group(2)
        trail = ""
        while url and url[-1] in ".,;:)":
            trail = url[-1] + trail
            url = url[:-1]
        return f'{lead}<a href="{url}">{url}</a>{trail}'

    out = re.sub(r'(<td>|<li>|<p>|[\s(])(https?://[^\s<"]+)', autolink, out)
    # External links open in a new context and stay clickable in the PDF.
    out = out.replace('<a href="http', '<a target="_blank" href="http')
    # Short row ids (B5, O12, V30 ...) must not wrap letter-by-letter in narrow first columns.
    out = re.sub(r"<td>([A-Z]{1,2}\d{1,2})</td>", r'<td class="id">\1</td>', out)
    return out


def part(label: str, title: str, body_html: str, anchor: str) -> str:
    # Drop the document's own H1 (the part header replaces it).
    body_html = re.sub(r"<h1[^>]*>.*?</h1>", "", body_html, count=1, flags=re.S)
    return (
        f'<section class="part" id="{anchor}">'
        f'<div class="part-head"><div class="part-label">{label}</div><h1>{title}</h1></div>'
        f"{body_html}</section>"
    )


def youtube_table() -> str:
    rows = list(csv.DictReader(open(ROOT / "phase2" / "youtube_register.csv", encoding="utf-8")))
    trs = []
    for r in rows:
        trs.append(
            "<tr>"
            f"<td>{html.escape(r['id'])}</td>"
            f"<td>{html.escape(r['product'])}</td>"
            f'<td><a target="_blank" href="{html.escape(r["url"])}">{html.escape(r["title"])}</a></td>'
            f"<td>{html.escape(r['published'])}</td>"
            f"<td>{html.escape(r['what_listing_claims'])}</td>"
            f"<td>{html.escape(r['evidence_value'])}</td>"
            "</tr>"
        )
    return (
        '<p class="note">Every entry: <strong>watched = No</strong> (direct access blocked), '
        "<strong>sponsorship = not determinable</strong> from the listing. Channel names were not visible "
        "in most listings and are not guessed.</p>"
        '<table class="yt"><thead><tr><th>#</th><th>Product</th><th>Title (link)</th><th>Published</th>'
        "<th>What the listing claims</th><th>Evidence value</th></tr></thead><tbody>"
        + "".join(trs)
        + "</tbody></table>"
    )


PIPELINE_SVG = """
<svg class="diagram" viewBox="0 0 700 94" xmlns="http://www.w3.org/2000/svg" role="img"
     aria-label="Seven research phases, phases one and two complete">
  <defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
    <path d="M0,0 L8,4 L0,8 z" fill="#5b6270"/></marker></defs>
  {boxes}
</svg>
"""


def pipeline_svg() -> str:
    phases = ["Discovery", "Evidence", "Technical", "Hands-on", "Scoring", "Selection", "Report"]
    parts, w, gap, y = [], 86, 12, 30
    for i, name in enumerate(phases):
        x = 8 + i * (w + gap)
        done = i < 2
        fill = "#173b38" if done else "#1f2228"
        stroke = "#4fd1c5" if done else "#3a3f48"
        txt = "#e8e9eb" if done else "#9aa0aa"
        parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="56" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
            f'<text x="{x + w/2}" y="{y + 22}" fill="{stroke}" font-size="10" font-family="JetBrains Mono" text-anchor="middle">PHASE {i+1}</text>'
            f'<text x="{x + w/2}" y="{y + 40}" fill="{txt}" font-size="12" font-family="Inter" font-weight="600" text-anchor="middle">{name}</text>'
        )
        if i < len(phases) - 1:
            parts.append(
                f'<line x1="{x + w + 1}" y1="{y + 28}" x2="{x + w + gap - 2}" y2="{y + 28}" stroke="#5b6270" stroke-width="1.4" marker-end="url(#arr)"/>'
            )
    parts.append(
        '<text x="8" y="16" fill="#4fd1c5" font-size="10.5" font-family="Inter" font-weight="600">● COMPLETE (this report)</text>'
        '<text x="190" y="16" fill="#9aa0aa" font-size="10.5" font-family="Inter">○ NEXT</text>'
    )
    return PIPELINE_SVG.format(boxes="".join(parts))


FUNNEL_SVG = """
<svg class="diagram" viewBox="0 0 700 190" xmlns="http://www.w3.org/2000/svg" role="img"
     aria-label="Candidate funnel from 29 identified to 7 in contention">
  <rect x="10"  y="10"  width="680" height="40" rx="6" fill="#1f2228" stroke="#3a3f48"/>
  <text x="26" y="35" fill="#e8e9eb" font-family="Inter" font-size="13" font-weight="600">29 products identified</text>
  <text x="674" y="35" fill="#9aa0aa" font-family="Inter" font-size="11" text-anchor="end">Phase 1 · incl. 6 eliminated (shut down, archived, out of scope) + Claude Code reference</text>
  <rect x="80"  y="60"  width="540" height="40" rx="6" fill="#1f2228" stroke="#3a3f48"/>
  <text x="96" y="85" fill="#e8e9eb" font-family="Inter" font-size="13" font-weight="600">12 shortlisted for evidence</text>
  <text x="604" y="85" fill="#9aa0aa" font-family="Inter" font-size="11" text-anchor="end">6 engineering platforms + 6 website/app builders</text>
  <rect x="150" y="110" width="400" height="40" rx="6" fill="#173b38" stroke="#4fd1c5"/>
  <text x="166" y="135" fill="#e8e9eb" font-family="Inter" font-size="13" font-weight="600">7 in contention for Phase 3</text>
  <text x="534" y="135" fill="#4fd1c5" font-family="Inter" font-size="11" text-anchor="end">core 5 + Antigravity + Replit</text>
  <text x="350" y="176" fill="#9aa0aa" font-family="Inter" font-size="11" text-anchor="middle">Core 5: Codex · Cursor · Kiro · GitHub Copilot · Devin Desktop  —  reference set: Lovable · Bolt · v0 · Base44</text>
</svg>
"""

EXEC_SUMMARY = f"""
<section class="part" id="exec">
<div class="part-head"><div class="part-label">SUMMARY</div><h1>Executive summary — status after Phases 1–2</h1></div>
<div class="callout warn"><strong>No winner has been selected yet.</strong> This interim report covers market
discovery and evidence collection. Technical comparison, hands-on testing, weighted scoring, the 200-control
security framework and the final recommendation come in Phases 3–7.</div>
{pipeline_svg()}
<h2 id="exec-findings">Key findings so far</h2>
<ol class="findings">
<li><strong>The market changed shape in 2026.</strong> Windsurf is now <em>Devin Desktop</em> (2 June 2026).
Google is closing Jules and Firebase Studio and moving everything onto Antigravity 2.0. Roo Code was archived.
Augment Code's core is moving to Harness. <strong>How stable the vendor is now counts as part of trust.</strong></li>
<li><strong>Every major platform now charges by usage.</strong> The $20 headline price is the minimum, not the real cost.
User forums for Cursor, Codex and Antigravity are full of complaints about limits. Antigravity's are the most severe:
multi-day lockouts, and Google confirmed new weekly limits after users had paid.</li>
<li><strong>For an individual buyer, privacy defaults differ sharply.</strong> Kiro (paid tiers) and Cursor (Privacy Mode)
give the clearest written no-training guarantees. Codex Plus can be made private, but only with two separate
opt-outs. GitHub Copilot's individual plans train on your data by default since April 2026. Devin and Antigravity
publish contradictory statements.</li>
<li><strong>Every agentic tool has a vulnerability history.</strong> Prompt injection leading to approval bypass affects
Codex, Cursor, Antigravity, Kiro and Copilot. The difference between vendors is transparency. OpenAI and AWS publish
formal advisories with fixed versions. Google first described a data-exfiltration path as a "known issue".</li>
<li><strong>Website builders failed at the platform level.</strong> Lovable had two exposures, the second left open
48 days and initially denied. Base44 had an authentication bypass on private apps, and Vercel had a 2026 breach
that exposed environment variables. When the platform holds your database and secrets, its mistakes become yours.</li>
<li><strong>MCP is now standard.</strong> Every core candidate has official MCP documentation with OAuth and per-tool
approval. The differences that matter are governance controls (allowlists, registries, logs), not whether MCP exists.</li>
<li><strong>Independent research says verification is not optional.</strong> Veracode (October 2026) finds even
improved models produce vulnerable code in about 38% of tasks on average. METR found experienced developers'
sense of how much AI speeds them up is unreliable. Whatever platform wins, independent scanning and testing
are required.</li>
</ol>
<h2 id="exec-funnel">Candidate funnel</h2>
{FUNNEL_SVG}
<div class="callout info"><strong>Evidence limitation.</strong> This research environment blocks direct web access.
No YouTube video was watched and no page was opened in a browser. Evidence comes from search-engine results,
including indexed text from official documentation. Every claim carries a confidence label (High / Medium / Low /
Unverified). Phase 2 should be repeated with direct access before the final report.</div>
</section>
"""

METHOD = """
<section class="part" id="method">
<div class="part-head"><div class="part-label">PART I</div><h1>Research methodology and limitations</h1></div>
<h2 id="method-rules">Evidence rules</h2>
<ul>
<li>Source priority follows the brief: official technical documentation → official security documentation →
independent audits → hands-on testing → detailed demonstrations → independent reviews → GitHub → community →
journalism → marketing.</li>
<li><strong>Confidence labels:</strong> <span class="pill hi">High</span> official source, or several independent sources
agree · <span class="pill md">Medium</span> credible secondary sources agree · <span class="pill lo">Low</span> a single
secondary source, or sources conflict · <span class="pill uv">Unverified</span> claimed but not confirmed.</li>
<li>Facts, reported experiences, analysis and conclusions are kept separate. No invented prices, certifications,
benchmarks, MCP support or test results. A missing value is written as "not found" or "not confirmed".</li>
<li><strong>Category A</strong> (AI website/app generators) and <strong>Category B</strong> (AI software engineering
platforms) are judged against the same weighted framework. A generator does not earn points for visual polish
if its backend is weak or not portable.</li>
</ul>
<h2 id="method-scope">What this interim report does not contain yet</h2>
<ul>
<li>Weighted scores (Phase 5). Scores are deliberately withheld until technical and hands-on evidence exists.</li>
<li>The 200+ control security framework (Phase 7, built during Phase 3).</li>
<li>Hands-on benchmark results (Phase 4). None have been run, and none are implied.</li>
<li>KWD pricing from a sourced exchange rate (Phase 5).</li>
</ul>
"""


def main():
    p1 = (ROOT / "phase1" / "01_market_discovery.md").read_text(encoding="utf-8")
    p2 = (ROOT / "phase2" / "02_evidence_collection.md").read_text(encoding="utf-8")
    s1 = (ROOT / "phase1" / "sources_phase1.md").read_text(encoding="utf-8")
    s2 = (ROOT / "phase2" / "sources_phase2.md").read_text(encoding="utf-8")
    log = (ROOT / "research_log.md").read_text(encoding="utf-8")

    log_html = md_to_html(log, "log")
    log_html = re.sub(r"<h1[^>]*>.*?</h1>", "", log_html, count=1, flags=re.S)
    log_html = log_html.replace("<h2", "<h3").replace("</h2>", "</h3>")
    method = METHOD + '<h2 id="method-log">Research log</h2>' + log_html + "</section>"

    sections = [
        EXEC_SUMMARY,
        method,
        part("PART II", "Phase 1 — Global market discovery", md_to_html(p1, "p1"), "p1"),
        part("PART III", "Phase 2 — Evidence collection", md_to_html(p2, "p2"), "p2"),
        f'<section class="part" id="appA"><div class="part-head"><div class="part-label">APPENDIX A</div>'
        f"<h1>YouTube register (35 videos)</h1></div>{youtube_table()}</section>",
        part("APPENDIX B", "Phase 1 sources", md_to_html(s1, "s1"), "appB"),
        part("APPENDIX C", "Phase 2 sources", md_to_html(s2, "s2"), "appC"),
    ]
    body = "".join(sections)

    # Table of contents from part headers (h1) and their h2 children.
    toc_items = []
    for sec in re.finditer(r'<section class="part" id="([^"]+)">(.*?)</section>', body, flags=re.S):
        sid, content = sec.group(1), sec.group(2)
        label = re.search(r'<div class="part-label">(.*?)</div>', content).group(1)
        h1 = re.search(r"<h1>(.*?)</h1>", content).group(1)
        toc_items.append(f'<li class="t1"><a href="#{sid}"><span>{label}</span>{h1}</a></li>')
        if sid.startswith("app"):
            continue
        for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', content):
            toc_items.append(f'<li class="t2"><a href="#{m.group(1)}">{m.group(2)}</a></li>')
    toc = (
        '<section class="toc"><div class="part-head"><div class="part-label">CONTENTS</div>'
        "<h1>Contents</h1></div><ul>" + "".join(toc_items) + "</ul></section>"
    )

    cover = f"""
<section class="cover">
  <div class="cover-top">INDEPENDENT GLOBAL TECHNOLOGY RESEARCH · 2026</div>
  <div class="cover-main">
    <div class="cover-kicker">INTERIM REPORT · PHASES 1–2 OF 7</div>
    <h1 class="cover-title">{TITLE}</h1>
    <div class="cover-sub">{SUBTITLE}</div>
    <div class="cover-rule"></div>
    <p class="cover-desc">Market discovery and evidence collection for selecting one AI development platform
    for professional full-stack, security-conscious, MCP-enabled software engineering.
    Claude Code is used as a reference point and is not eligible to win.</p>
  </div>
  <div class="cover-meta">
    <div><span>Research cutoff</span>2 December 2026</div>
    <div><span>Status</span>Discovery + evidence complete · no winner selected</div>
    <div><span>Candidates identified</span>29 · 7 in contention</div>
    <div><span>Evidence base</span>183 written sources · 35 videos catalogued</div>
  </div>
</section>"""

    css = (BUILD / "report.css").read_text(encoding="utf-8")
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{SUBTITLE} — Interim (Phases 1–2)</title><style>{css}</style></head>
<body>{cover}{toc}{body}</body></html>"""
    OUT_HTML.write_text(doc, encoding="utf-8")
    subprocess.run(["node", str(BUILD / "render_pdf.js"), str(OUT_HTML), str(OUT_PDF)], check=True)
    paint_page_underlay(OUT_PDF)
    print(f"Wrote {OUT_PDF}")


def paint_page_underlay(pdf_path):
    """Paint the background colour under every page.

    Chromium leaves a sub-point unpainted strip at the right and bottom page edges because its
    page box is not a whole number of device pixels. A full-page rectangle drawn first fills it.
    """
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import ArrayObject, DecodedStreamObject, NameObject

    reader = PdfReader(str(pdf_path))
    writer = PdfWriter(clone_from=reader)
    for page in writer.pages:
        box = page.mediabox
        x0, y0, w, h = float(box.left), float(box.bottom), float(box.width), float(box.height)
        under = DecodedStreamObject()
        under.set_data(f"q 0.0863 0.0941 0.1098 rg {x0 - 2:.2f} {y0 - 2:.2f} {w + 4:.2f} {h + 4:.2f} re f Q\n".encode())
        contents = page.get_object()[NameObject("/Contents")]
        existing = list(contents.get_object()) if isinstance(contents.get_object(), ArrayObject) else [contents]
        page[NameObject("/Contents")] = ArrayObject([writer._add_object(under)] + existing)
    with open(pdf_path, "wb") as fh:
        writer.write(fh)


if __name__ == "__main__":
    main()
