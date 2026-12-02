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
