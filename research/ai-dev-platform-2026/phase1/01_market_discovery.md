# Phase 1 — Global Market Discovery

Research date: 2 December 2026 · Method: 39 web searches across vendor documentation, vendor blogs, trade
press (TechCrunch, The Register, InfoWorld, VentureBeat, The New Stack, The Next Web, TechRepublic) and
third-party pricing trackers. Direct page access was blocked for this phase (see `../research_log.md`), so
every row below carries a confidence label. Sources are in [`sources_phase1.md`](sources_phase1.md).

> **Scope of this phase:** who exists, who is actually available, who owns them, and which category they
> belong to. Phase 1 does **not** rank quality, security or value. That comes in Phases 2–5.

---

## 1. The market in December 2026: six things that changed this year

These shape the whole investigation, because several products the brief names have been renamed, merged
or shut down since 2025.

1. **Windsurf no longer exists under that name.** Cognition (maker of Devin, which bought Windsurf in July
   2025) renamed the Windsurf IDE to **Devin Desktop** on 2 June 2026. It shipped as an over-the-air update
   and settings carry over. It is now the local front end for Devin's cloud agents. *(High: Cognition blog
   post title, Cognition docs FAQ, several trade reports agree.)* In this research "Windsurf" means Devin
   Desktop.
2. **Google is consolidating on Antigravity.** Antigravity 2.0 launched at Google I/O on 19 May 2026 with a
   standalone desktop app, a CLI (`agy`) and an SDK. Google's other coding products are closing:
   - **Jules** (async coding agent) is being wound down by 31 December 2026.
   - **Firebase Studio** stopped accepting new sign-ups on 22 June 2026 and closes on 22 March 2027
     (Google's official migration page).
   - **Gemini CLI** stopped serving free and individual accounts on 18 June 2026.
   *(High.)*
3. **Every major tool now puts agents first.** Each of these launched an interface built around running
   several agents in parallel: Cursor 3 (2 April 2026), Devin Desktop (June), Antigravity 2.0 (May), the
   GitHub Copilot app (Build, June; extended at Universe, 28–29 October) and the OpenAI Codex desktop app
   (2 February). *(High.)*
4. **Almost everyone moved to usage metering in 2026.** Codex (credits since April 2026), Cursor
   (dollar-denominated agent allowance), GitHub Copilot (AI Credits since 1 June 2026), Devin/Windsurf
   (daily and weekly quotas), v0 (tokens), Replit (credits) and Lovable/Bolt (credits or tokens) all charge
   this way now. **The headline monthly price is a floor, not the real cost.** Phase 5 has to model real
   usage. *(High that metering is universal. The individual numbers have Medium confidence.)*
5. **Smaller players are consolidating or disappearing.**
   - Roo Code's repository was archived on 15 May 2026.
   - Augment Code announced on 8 October 2026 that its Cosmos platform, Auggie CLI and Context Engine are
     joining Harness.
   - Amp spun out of Sourcegraph in December 2025 and changed its pricing several times in 2026.
   **Vendor stability is a real trust factor**, not a theoretical one. *(Medium–High.)*
6. **New large entrants appeared.**
   - Meta: Muse Code, beta from 5 August 2026.
   - JetBrains: Air, public preview March 2026, Early Access in its IDEs October 2026.
   - AWS: Kiro (now has 4 paid tiers) and its "Kiro Crew" team workflows (Low confidence).
   - Factory: Droid.
   - Warp: open-sourced its agentic environment (April 2026) and launched Oz cloud agents (February 2026).

---

## 2. Category definitions used in this research

| Category | Definition | Typical signs |
|---|---|---|
| **A — AI website/app generator** | Turns prompts into a hosted app quickly. Visual-first. The platform owns the runtime, database and deploy pipeline. | Browser-only, built-in hosting, one-click deploy, credits per message, limited terminal and test control |
| **B — AI software engineering platform** | Works on a real codebase that you own: reads and edits many files, runs the terminal, git, tests and builds, debugs, and connects to external tools. | Local or cloud agent on your repo, terminal access, git/PR workflow, MCP, test running, no runtime lock-in |
| **A/B hybrid** | A hosted builder with real engineering features (terminal, git sync, tests), or an engineering tool with a hosted runtime. | Both columns partly true |

---

## 3. Candidate register

Status key: **GA** = generally available · **Public preview/beta** = open to the public but labelled
pre-release · **EAP** = early access programme · **Sunsetting** = announced shutdown · **Archived** =
discontinued.

Prices are the **entry paid tier in USD/month as reported**, with Medium confidence unless marked. Every
price is re-verified in Phase 5.

### 3.1 Category B — engineering platforms (main contest)

| # | Product | Company (owner) | Status (Dec 2026) | Surfaces | Entry paid tier (reported) | MCP (Phase 1 signal) | Confidence |
|---|---|---|---|---|---|---|---|
| B1 | **OpenAI Codex** | OpenAI | GA | Desktop app (macOS Feb 2026; Windows/Linux not confirmed), CLI, IDE extension, cloud tasks | Included in ChatGPT Plus $20. Pro $100 / $200. Business $25/user. Free/Go tiers have limited access. Credits since April 2026 | **Documented officially:** `config.toml`, local stdio and Streamable HTTP servers, bearer and OAuth auth, `codex mcp add/list/login` | High (existence, MCP) · Medium (prices) |
| B2 | **Cursor** | Anysphere | GA | Desktop IDE (VS Code fork), Agents Window, cloud agents, CLI | Hobby free. Pro $20 (includes $20 of agent usage at API rates). Pro+ ~$60, Ultra ~$200 (third-party figures) | Expected; not confirmed in Phase 1 snippets | High (existence) · Medium (prices) |
| B3 | **Devin Desktop (formerly Windsurf) + Devin cloud agents** | Cognition AI | GA (renamed 2 June 2026) | Desktop IDE with agent command center, CLI, cloud agents | Free. Pro $20. Max $200. Teams $40/seat ($80 minimum). Daily/weekly quotas | Not confirmed in Phase 1 | High (rename) · Medium (prices) |
| B4 | **Google Antigravity 2.0** | Google | GA for individuals (reported global from launch). Enterprise surfaces in preview | Desktop app, CLI (`agy`), SDK | Free individual tier with quotas. Paid tiers through Google AI plans; a $100 Ultra tier was added and the top tier cut from $250 to $200. Enterprise from $30/seat | Not confirmed in Phase 1 | High (launch) · Low (quota rules: reported as unpublished) |
| B5 | **GitHub Copilot** (coding agent + Copilot app) | GitHub / Microsoft | GA. Individual sign-ups were paused 20 Apr 2026 and **reopened gradually from 17 Jun 2026** (GitHub changelog; corrected in Phase 2) | VS Code/JetBrains/others, Copilot app (desktop), cloud coding agent, CLI | Pro $10. Pro+ $39. Max $100 (added Jun 2026). Usage-based AI Credits since 1 June 2026 | Microsoft Learn plan table lists MCP on all tiers including Free | High (product) · Medium (sign-up reopening; per-region status not confirmed) |
| B6 | **Kiro** | Amazon Web Services | GA (preview ended late 2025) | Desktop IDE (Code OSS fork), CLI | Free (50 credits). Pro $20 (1,000). Pro+ $40. Pro Max $100 (added June 2026). Power $200. Add-on credits $0.04 | Not confirmed in Phase 1 | High (tiers from kiro.dev) |
| B7 | **Factory Droid** | Factory | GA | CLI/agent, IDE integrations, remote "Droid Computers" | Pro $20. Plus $100. Max $200. Rolling rate limits | Not confirmed | Medium. "Droid 1.0, 29 Oct 2026" **unverified** |
| B8 | **Warp (ADE) + Oz** | Warp | GA. Client open-sourced 28 April 2026 | Terminal-based agentic dev environment, Agent CLI, Oz cloud agents | Free. Build $20 (includes $20 agent usage). Max $200 | Not confirmed | Medium–High |
| B9 | **Amp** | Amp, Inc. (spun out of Sourcegraph, Dec 2025) | GA, pricing unstable | CLI, editor extensions | Conflicting (pay-as-you-go at zero markup vs $20 individual). Free tier reported paused | Not confirmed | Low |
| B10 | **JetBrains Air / Junie** | JetBrains | Public preview (Mar 2026), EAP in IDEs (Oct 2026) | Standalone app + IDE plugin, Junie CLI. Hosts Codex, Claude Agent, Gemini CLI, Junie | AI credits (1 credit = $1 of provider cost). Free promo to end of 2026 | ACP-based host; MCP not confirmed | High (preview status) |
| B11 | **Zed** | Zed Industries | GA | Editor; external agents through ACP | Free editor. Pro $10 (includes $5 of tokens) | ACP (open protocol); MCP not confirmed in Phase 1 | High (zed.dev) |
| B12 | **Open-source agents: Cline, Kilo Code, OpenCode** | Cline Bot Inc. / Kilo Code / OpenCode community | GA, open source (Apache-2.0 / MIT / MIT) | VS Code/JetBrains extensions, terminal | Free software; you pay the model provider (bring your own key) | Cline and Kilo are known MCP hosts; to verify in Phase 3 | Medium |
| B13 | **Trae / Trae SOLO** | ByteDance | GA | Desktop IDE, SOLO web/desktop agent | Reported $3–$10 entry | Not confirmed | Medium. **Trust flag:** 2025 report of telemetry continuing with tracking disabled (The Register) |
| B14 | **Meta Muse Code** | Meta | Beta from 5 Aug 2026; one report says it left beta within a month (conflicting) | CLI (macOS/Linux), Meta Model API | Pay-as-you-go | Not confirmed | Low (status) |
| B15 | **Mistral Vibe 2.0** | Mistral AI | GA (Jan 2026) | Open-source CLI (Devstral models) | Bundled with Le Chat Pro/Team; API pay-as-you-go | Not confirmed | Medium (info dated Jan 2026) |
| B16 | **Qwen Code / Kimi Code CLI** | Alibaba / Moonshot AI | GA, open source (Apache-2.0) | CLI | Qwen free OAuth tier discontinued 15 Apr 2026; Kimi free or ~$19 | Not confirmed | Low–Medium |
| — | **Augment Code** | Augment (core assets moving to Harness) | GA but in corporate transition | IDE extensions, Auggie CLI | Business $100 | — | Medium |

### 3.2 Category A and A/B hybrids — generators and hosted builders

| # | Product | Company (owner) | Status | Category | Entry paid tier (reported) | Backend / portability signal | Confidence |
|---|---|---|---|---|---|---|---|
| A1 | **Replit (Agent 4)** | Replit | GA (Agent 4 launched 11 Mar 2026) | **A/B hybrid**: real workspace, terminal, database, deployments | Core $20 (cut from $25 on 25 Feb 2026). Pro $100 | Built-in database with 7-day restore on Core. Security Agent (Apr 2026). Replit Agent offered as an MCP server on Google Cloud Marketplace | High (official changelog and blog) |
| A2 | **Lovable** | Lovable | GA | A, leaning hybrid | Pro ~$25. Business ~$50 | Lovable Cloud backend runs on Supabase. GitHub sync. Backend usage draws from credits after launch | Medium |
| A3 | **Bolt.new** | StackBlitz | GA | A | Pro $25 (some sources say $20). Teams $30/member | Bolt Cloud hosting and built-in database; database provider choice on paid tiers | Medium |
| A4 | **v0** | Vercel | GA (rebuilt Feb 2026 on a sandbox runtime) | A, leaning hybrid | Team/Plus $30/user. Business $100/user. Token-metered | Full-stack sandbox, API routes, Supabase connections; permission modes Ask/Auto/Full (reported) | Medium |
| A5 | **Base44** | Wix (acquired June 2025) | GA | A | Reported between $16 and $50 entry (sources conflict) | **Backend not portable:** exported code still depends on Base44 for data, auth and functions. Outage of 2 h 53 min on 3 Feb 2026 | Medium (lock-in) · Low (prices) |
| A6 | **Emergent** | Emergent Labs | GA. $130M Series C (July 2026) | A | Not confirmed | Multi-agent builder producing React/Next.js + Node/Python; mobile apps | Medium (company-reported) |
| A7 | **Rork**, **Mocha**, **Anything** | various | GA | A (Rork is mobile-first) | Not confirmed | Thin independent evidence | Low |

### 3.3 Eliminated at discovery (not available, or out of scope)

| Product | Reason | Confidence |
|---|---|---|
| **Claude Code** | Reference point only; excluded from winning by the brief | — |
| **Google Jules** | Being wound down by 31 Dec 2026; Google points users to Antigravity | High |
| **Firebase Studio** | Sign-ups closed 22 Jun 2026; shuts 22 Mar 2027 | High (official Google doc) |
| **Windsurf (as a separate product)** | Became Devin Desktop; evaluated as B3 | High |
| **Roo Code** | Repository archived 15 May 2026; users pointed to Cline or Kilo Code | Medium–High |
| **Gemini CLI (individual tier)** | Retired for free and individual accounts 18 Jun 2026; replaced by Antigravity CLI | High |
| **Xcode 27 agents** | Apple-platform development only; the brief is web and full-stack | High |
| **Augment Code** | Core platform moving to Harness (Oct 2026). $100 entry is far above budget. Too much uncertainty to justify deep evaluation; revisit only if Phase 2 shows a stable product | Medium |
| **Rork / Mocha / Anything** | Mobile-first or too little independent evidence for a commercial-grade recommendation | Low–Medium |

---

## 4. Shortlist going into Phase 2

### Tier 1 — full investigation (YouTube, community, trust, security, MCP, pricing)

| Candidate | Why it is on the list |
|---|---|
| **OpenAI Codex** | Named in the brief. GA on every surface. MCP is documented officially. Included in a $20 plan |
| **Cursor** | Named in the brief. The most widely used agentic IDE. $20 entry |
| **Devin Desktop (ex-Windsurf)** | Named in the brief (as Windsurf). Now includes Devin cloud agents. $20 entry |
| **Google Antigravity 2.0** | Named in the brief. Free individual tier. Google is moving all its coding products onto it |
| **GitHub Copilot** | Not named, but a major Category B player. $10 entry, MCP on all tiers. Sign-ups reopened June 2026 (Phase 2 correction) |
| **Kiro (AWS)** | Not named. GA with a clear tier ladder from $20. Its spec-driven workflow matters for architecture discipline |

### Tier 2 — Category A comparison set (the brief asks for these explicitly)

**Replit**, **Lovable**, **Bolt.new**, **v0**, **Base44**, plus **Emergent**. Replit is the only one with a
realistic chance of scoring as a hybrid. The others are expected to be judged mainly on backend reliability
and portability, which the brief says must be marked down hard if weak.

### Tier 3 — watch list (lighter check in Phase 2; promote if evidence is strong)

**Factory Droid**, **Warp/Oz**, **Zed** (+ACP), **JetBrains Air** (still preview), **Cline / Kilo Code /
OpenCode** (open source, bring your own key; may be the best value if paired with a cheap model), **Amp**,
**Mistral Vibe**, **Meta Muse Code** (too new), **Trae** (needs a trust screen before anything else).

---

## 5. Budget lens (provisional, recomputed in Phase 5)

The brief's budget is **5–10 KWD per month**. A sourced exchange rate has **not** been fetched yet. As a
working assumption only (unsourced), the KWD has traded around 3.2–3.3 USD per KWD in recent years, which
puts the budget at roughly **$16–33 per month**. On that assumption:

- **Inside budget:** GitHub Copilot Pro ($10), Zed Pro ($10), and the $20 tiers: Codex via ChatGPT Plus,
  Cursor Pro, Devin Pro, Kiro Pro, Replit Core, Warp Build, Factory Pro. Lovable and Bolt at ~$25 are at
  the top edge.
- **Slightly above:** Copilot Pro+ ($39), Kiro Pro+ ($40).
- **Well above:** everything at $60–$200. These are only justified if Phase 5 shows the $20 tier cannot
  sustain real project work.
- **Not included in these figures:** hosting, database, domains, payment processing and security tools.
  The brief requires those to be costed separately.

---

## 6. Open questions Phase 2 must answer

1. **Codex:** has the desktop app shipped on Windows? What exactly is the Plus credit allowance, and how many
   real tasks does it buy?
2. **Copilot:** ~~are individual sign-ups open?~~ Answered in Phase 2: reopened gradually from 17 June 2026.
3. **Antigravity:** published quota numbers, data-use terms for the free tier (is code used for training?),
   and MCP support.
4. **Devin Desktop:** after the rename, is MCP still supported as it was in Windsurf? What did the end of
   Cascade change?
5. **Cursor:** the actual dollar prices of Pro+ and Ultra, and how fast the $20 Pro allowance runs out in
   agent-heavy work.
6. **All Category B tools:** SOC 2 / ISO 27001 evidence, zero-retention options, whether code is used for
   training, sandboxing and approval controls.
7. **Category A tools:** documented security incidents (vibe-coded apps leaking data through misconfigured
   row-level security has been a recurring 2025–2026 theme to investigate) and how portable the exported
   code really is.
8. **Factory "Droid 1.0" (29 Oct 2026):** confirm or discard.

---

## 7. Confidence summary for Phase 1

- **High confidence:** which products exist, renames and shutdowns (Windsurf→Devin Desktop, Jules, Firebase
  Studio, Gemini CLI, Roo Code), major launch dates, Kiro and Replit tiers, Codex MCP documentation.
- **Medium confidence:** most entry prices, which come from multiple third-party trackers that mostly agree.
- **Low confidence / unverified:** upper-tier prices for Cursor, Base44 and Amp;
  Muse Code GA status; Factory Droid 1.0; Antigravity quota rules.
