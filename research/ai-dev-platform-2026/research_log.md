# Research log

## 2026-12-02 — Phase 1

### What worked
- Web search (search-engine results and snippets, including indexed text from official documentation pages)
  worked normally. 39 search queries were run.

### Limitation: direct page access blocked
- Opening pages directly failed for every external site tried. The page fetcher returned DNS failures
  (`ENOTFOUND`), and `curl` from the container returned no response. Sites tried: cursor.com,
  developers.openai.com, docs.github.com, devin.ai, docs.devin.ai, cognition.ai, antigravity.google,
  replit.com, lovable.dev, bolt.new, base44.com, v0.app, youtube.com, reddit.com.
- Cause: the cloud environment's network policy is "limited" with no extra allowed hosts. This is a
  configuration setting, not an outage.
- Effect on Phase 1: availability, ownership and pricing facts come from search results. Where an
  official page was indexed by the search engine (e.g. developers.openai.com/codex/mcp, docs.replit.com,
  kiro.dev, firebase.google.com, zed.dev, warp.dev newsroom, blog.jetbrains.com, github.blog), its text was
  used and labelled as an official source. Pricing is labelled Medium/Low confidence unless an official page
  confirmed it in the snippet.
- Effect on later phases: Phase 2 (YouTube, Reddit, official security and trust pages) and Phase 4 (hands-on
  tests) need direct web access. Without it, YouTube evidence would be limited to search-engine summaries,
  and that limitation would be stated in the report.

### Not yet done (by design, belongs to later phases)
- YouTube investigation, community sentiment, security/trust documents, MCP deep-dive, Cloudflare MCP, hands-on
  testing, KWD conversion with a sourced exchange rate.

## 2026-12-02 — Phase 2

### What was done
- 46 further web searches covering trust and privacy documentation, security advisories and incidents, MCP
  documentation, YouTube listings and vendor community forums for the shortlisted products.

### Limitation: same as Phase 1
- Direct page access was still blocked, so no page was opened and **no YouTube video was watched**. The 35
  videos in `phase2/youtube_register.csv` are catalogued from search listings only; every row says
  "watched: No (blocked)" and sponsorship is "not determinable".
- Reddit could not be reached. Community evidence comes from vendor forums and other pages that the search
  engine indexed, and is labelled as such.

### Corrections made to Phase 1
- GitHub Copilot: individual sign-ups were paused on 20 Apr 2026 and reopened gradually from 17 Jun 2026.
  Updated in `phase1/01_market_discovery.md` and `phase1/candidate_register.csv`.
- Devin Desktop: the Cascade agent is retired (official docs); Devin Local is the local agent. The exact
  removal release is single-sourced (Low). Recorded in `phase2/02_evidence_collection.md` §1.

### Interim report
- Built `ULTIMATE_AI_DEVELOPMENT_PLATFORM_RESEARCH_2026_INTERIM_PHASES_1-2.pdf` (33 pages) from the Phase 1–2
  notes with `build/build_interim_pdf.py`. All 217 unique source and video URLs are clickable in the PDF.
