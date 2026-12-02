# Global AI Software Development Platform Investigation — 2026

Research cutoff: **2 December 2026** · Final deliverable: `ULTIMATE_AI_DEVELOPMENT_PLATFORM_RESEARCH_2026.pdf`

Goal: pick **one** AI development platform (Claude Code is excluded from winning) that best combines
trustworthiness, security-engineering support, real full-stack capability, MCP flexibility and long-term
value for a solo developer moving from AI-generated websites to commercial software.

## Phase status

| Phase | Scope | Status | Output |
|---|---|---|---|
| 1. Discovery | Global candidate market, availability status, category A/B | **Complete (search-based; see limitations)** | [`phase1/01_market_discovery.md`](phase1/01_market_discovery.md), [`phase1/candidate_register.csv`](phase1/candidate_register.csv), [`phase1/sources_phase1.md`](phase1/sources_phase1.md) |
| 2. Evidence collection | Official docs, YouTube, Reddit/HN/GitHub, reviews | **Complete (search-based; videos catalogued, not watched)** | [`phase2/02_evidence_collection.md`](phase2/02_evidence_collection.md), [`phase2/youtube_register.csv`](phase2/youtube_register.csv), [`phase2/sources_phase2.md`](phase2/sources_phase2.md) |
| 3. Technical investigation | Full-stack, MCP, security, testing, deployment, Cloudflare | Not started | — |
| 4. Practical verification | Same benchmark across tools where legitimate access exists | Not started | — |
| 5. Comparison | Weighted scoring (100 pts), KWD costing | Not started | — |
| 6. Final selection | One winner, or a statement that none qualifies | Not started | — |
| 7. Report | PDF + references + 200-control security framework | Not started | — |

## Interim report

[`ULTIMATE_AI_DEVELOPMENT_PLATFORM_RESEARCH_2026_INTERIM_PHASES_1-2.pdf`](ULTIMATE_AI_DEVELOPMENT_PLATFORM_RESEARCH_2026_INTERIM_PHASES_1-2.pdf)
covers Phases 1–2 only (33 pages, no winner selected). Rebuild it with `python3 build/build_interim_pdf.py`
(needs the `markdown` and `pypdf` Python packages and the pre-installed Playwright Chromium).

## Evidence rules used throughout

- Every claim carries a confidence label: **High** (official source, or several independent sources agree),
  **Medium** (credible secondary sources agree, no primary confirmation), **Low** (one secondary source, or
  sources conflict), **Unverified** (claimed, not confirmed).
- Facts, reported experiences, analysis and conclusions are kept separate.
- No invented prices, certifications, benchmarks, MCP support or test results. Where a value could not be
  confirmed it is written as "not confirmed".

## Research log

See [`research_log.md`](research_log.md) for tool limitations and what each one affects.
