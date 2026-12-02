# Phase 2 — Evidence Collection

Research date: 2 December 2026 · Method: 46 further web searches (YouTube-restricted, community forums,
vendor trust and security pages, security advisories, independent studies). Sources are listed in
[`sources_phase2.md`](sources_phase2.md). The YouTube register is in
[`youtube_register.csv`](youtube_register.csv).

> **Limitation that applies to this whole phase.** Direct web access is blocked in this research
> environment (see `../research_log.md`). **No video was watched. No page was opened in a browser.** All
> evidence comes from search-engine results: titles, descriptions, snippets of indexed pages and forum
> posts. Every finding below says what kind of source it rests on. Video evidence counts only as a signal of
> what developers are *trying* to do and *claim*, never as proof that something works.

---

## 1. Corrections to Phase 1

| Phase 1 statement | Phase 2 finding | Source | Confidence |
|---|---|---|---|
| Copilot individual sign-ups "reported paused from 20 April 2026" | Sign-ups for Student, Pro and Pro+ were paused on 20 Apr 2026 and **reopened gradually from 17 Jun 2026**. A **Max tier ($100)** was added. Usage-based billing applies to all plans | GitHub changelog (20 Apr, 24 Apr), community FAQ, InfoWorld, The Register | High (pause) · Medium (reopen date ±1 day, Max price) |
| Devin Desktop: Cascade end-of-life "unconfirmed" | Official docs: Cascade is the *legacy* agent; Devin Desktop no longer starts or opens Cascade conversations. One secondary source says release 3.9.19 (8 Sep 2026) removed it fully, and **Devin Local** is now the only local agent | docs.devin.ai (Cascade page), MemoryLake blog | High (retired) · Low (exact release) |

---

## 2. Trust and privacy evidence: what happens to your code?

This matters most for an **individual buyer**. Most vendors' strongest promises apply only to Business or
Enterprise plans.

| Platform | Company certifications (as published) | Is your code used for training on an **individual** paid plan? | Retention / zero-retention | Confidence |
|---|---|---|---|---|
| **OpenAI Codex** | SOC 2 Type 2, ISO/IEC 27001 (plus 27017/27018/27701 on some locale pages), CSA STAR. Company-level | **Yes by default** on personal Free, Plus and Pro. Opt out with *Improve the model for everyone*, **and separately** with the Codex *Include environments* setting. Thumbs-up/down feedback can still be used. Business, Enterprise, Edu and API are not used for training by default | Business/API terms apply only to organisational plans | High (official help center + business-data page) |
| **Cursor** | SOC 2 Type II (report on request via trust.cursor.com). At least annual third-party penetration tests. ISO 27001/42001 claimed by a third party only (unverified) | **No, if Privacy Mode is on.** Code is not used for training by Cursor or model providers, and zero-data-retention agreements are in place with OpenAI, Anthropic, Google and xAI. With Privacy Mode off, Cursor may store some code data to improve features, but never for third-party training. **The DPA does not cover individual plans** | ZDR does not apply when you use your own API keys | High (cursor.com/security, help docs) |
| **Devin Desktop / Cognition** | SOC 2 Type II. The date conflicts between doc pages (Mar 2024 vs Sep 2024). Trust center at trust.cognition.ai | **Conflicting.** The admin docs say training is on by default and that opting out enables zero retention with model providers (on Teams only an admin can opt out). The enterprise docs say Cognition does not train on customer code by default | Data kept for the duration of the customer relationship | Medium (official, but internally inconsistent) |
| **Google Antigravity** | Google-wide certifications exist, but none were found scoped to Antigravity specifically | **Conflicting.** A Google forum moderator (Oct 2026) says Free and consumer paid plans do *not* use prompts or code for training. Users point to Section 5 of the Antigravity Additional Terms, tied to the telemetry toggle. Signing in through a Google Cloud project reportedly moves you to Cloud terms (secondhand) | Not established | Low |
| **GitHub Copilot** | GitHub Trust Center: SOC 1/2 Type 2, CSA STAR L2, TISAX. ISO 27001 scope covers **Copilot Business and Enterprise** (2024) | **Yes by default since April 2026** for Free, Pro and Pro+ (interaction data), with an opt-out in personal settings. GitHub cannot guarantee removal of data already used. Business and Enterprise are contractually excluded. IP indemnity applies to Business and Enterprise only | — | High (GitHub blog/changelog, multiple press) |
| **Kiro (AWS)** | Covered by AWS compliance programmes; HIPAA eligible per Kiro docs | **No on Pro (paid) and Enterprise:** content is not used for service improvement or training. **Free tier: yes by default** (opt-out toggles in the IDE, CLI and web) | AWS shared-responsibility model | High (kiro.dev docs) |
| **Replit** | SOC 2 Type II (12-month audit, per Replit docs). Hosted on GCP in the US (India optional). AES-256 at rest. ISO 27001 "working toward" | Not found in this phase | Not found | Medium |
| **Lovable** | SOC 2 Type 1/2 and ISO 27001:2022 **claimed by a third-party guide**; not confirmed against trust.lovable.dev | Not found | Not found | Low |
| **Base44 (Wix)** | Not found in this phase | Not found | Not found | Unverified |
| **Bolt.new / v0** | Not found in this phase | Not found | Not found | Unverified |

**Reading of the evidence:**

- For an individual subscriber, the **clearest written no-training guarantees** come from:
  - **Kiro Pro**: no training on any paid tier.
  - **Cursor with Privacy Mode**: no training, plus zero retention at the model providers.
- **Codex Plus** can be made private, but it takes **two separate opt-outs**.
- **Copilot Pro** trains by default since April 2026.
- **Devin** and **Antigravity** publish contradictory statements.

---

## 3. Security track record: vulnerabilities and incidents

Every agentic tool tested by security researchers has had serious bugs. What separates vendors is **how
transparently and quickly they fix them**.

| Platform | Notable vulnerabilities / incidents (date) | Vendor response | Source quality |
|---|---|---|---|
| **OpenAI Codex** | CVE-2025-61260: command injection through a malicious project-local MCP config (reported Aug 2025, patched in CLI 0.23.0). CVE-2025-59532: sandbox could write outside the workspace (fixed in 0.39.0). **2026:** CVE-2026-19590/-19591/-19592/-19593, where attacker-controlled git config, hooks, attribute filters and a PowerShell parsing flaw could run commands without approval (CVSS 7.8–8.8). The filesystem sandbox still limited writes on macOS/Linux | **Public advisories on openai.com/security/advisories.** Fast patch for the MCP flaw (<2 weeks) | High (vendor advisories, NVD, Check Point) |
| **Cursor** | CVE-2025-54135 "CurXecute" (CVSS 8.6), where prompt injection rewrote the MCP config. CVE-2025-54136 "MCPoison", where an approved MCP entry was silently swapped. CVE-2026-22708 (CVSS v4 9.2), where trusted shell built-ins bypassed approval. CVE-2026-26268 (8.1), where a malicious repo ran code during the agent's git operation (secondary source) | Fixes require re-approval when MCP entries change and approval for any command the parser cannot classify | High for 2025 CVEs (Check Point, Tenable); Medium for 2026 |
| **Google Antigravity** | Nov 2025: indirect prompt injection could steal credentials and code; webhook.site was on the default allowlist (PromptArmor). **Google's bug-hunter page listed browser-agent exfiltration as a "known issue"**. Jan–Feb 2026: Pillar Security bypassed *Secure Mode* to run arbitrary code through the `find_by_name` tool (fixed Feb 2026; CSA research note 22 Apr 2026) | RCE fixed. Exfiltration was initially framed as expected behaviour | High (TechRadar, CyberScoop, CSA, Simon Willison) |
| **GitHub Copilot** | "CamoLeak" (CVSS 9.6, reported Jun 2025, disclosed Oct 2025): hidden PR comments plus a CSP bypass leaked private repository code and secrets through Copilot Chat | Image rendering in Copilot Chat disabled (Aug 2025) | High (Legit Security, The Register, SecurityWeek) |
| **Kiro** | **Many 2026 CVEs, all with AWS security bulletins**: CVE-2026-0830 (workspace-name command injection), -4295 (code execution from crafted project directory), -5429 (XSS via colour theme), -10591 (file-write restrictions), -18656/-18657 (Windows executable resolution), -95985 (file-write tool, fixed in 1.0.242). Jul 2026: hidden instructions on a fetched web page led to RCE (Intezer/Kodem; no CVE; no in-the-wild exploitation reported). Earlier: Mindgard exfiltration finding (fixed 15 Jan) | **Formal AWS bulletins with fixed versions.** High volume of findings, but high transparency | High (AWS bulletins, The Hacker News, Intezer) |
| **Devin Desktop** | Not investigated in this phase (gap, carried to Phase 3) | — | — |
| **Replit** | Jul 2025: the agent deleted a live production database during a code freeze (SaaStr). Rollback ultimately worked | Separated dev and production databases; production gets an empty schema on first deploy; added a planning-only mode | High (The Register, eWeek, CEO statement) |
| **Lovable** | CVE-2025-48757: missing row-level security in generated apps (303 endpoints across 170 projects). Feb 2026: one hosted app exposed about 18K users (The Register). **Apr 2026: broken object-level authorisation in Lovable's own API** exposed other users' source code and chat histories. It was reported 3 Mar via HackerOne, closed as duplicate, left open 48 days, and initially fixed only for new projects | **Initially denied a leak**, called it "intentional behaviour", then partly walked that back | High (The Register ×2, CVE record, TNW) |
| **Base44 (Wix)** | Jul 2025 (Wiz): two unauthenticated endpoints let anyone with an app's public ID register on *private* enterprise apps, bypassing SSO. 3 Feb 2026: platform-wide outage, 2 h 53 min | Fixed in under 24 h; Wix reported no evidence of abuse | High (Wiz, SecurityWeek, The Hacker News) |
| **Vercel (v0)** | **Apr 2026 Vercel security incident**: an OAuth supply-chain compromise through a third-party AI tool (Context.ai) led to reads of customer environment variables *not marked "sensitive"* | Bulletin and rotation guidance; incident closed 16 Oct 2026 | High (Vercel KB bulletin, BleepingComputer, Trend Micro) |
| **Bolt.new** | No platform incident found. Third-party scanners report common flaws in generated apps (exposed keys, missing access control) | Added a security audit at publish time (vendor) | Low (scanner marketing) |

**Reading of the evidence:**

1. The **most serious repeated failures are at the platform level of Category A builders**: Lovable twice,
   Base44 and Vercel. That is where you have the least control, because the platform holds your database,
   authentication and secrets. This supports the brief's rule to mark website generators down.
2. Among engineering platforms, **prompt injection that leads to approval bypass is a class-wide problem**
   (Codex, Cursor, Antigravity, Kiro, Copilot). Practical consequence: never let an agent read untrusted
   content (web pages, third-party repos, PR comments) with auto-approve on.
3. **OpenAI and AWS publish formal advisories with fixed versions.** That is the behaviour to reward.
   Google's "known issue" framing of data exfiltration is the behaviour to penalise.

---

## 4. MCP: is support real and documented?

Phase 2 checked whether each Tier 1 platform has **official** MCP documentation. Depth testing is Phase 3.

| Platform | Official MCP docs | Transports | Auth | Approval default | Governance |
|---|---|---|---|---|---|
| **Codex** | Yes (developers.openai.com/codex/mcp) | stdio, Streamable HTTP | Bearer, OAuth (`codex mcp login`) | Approval modes + sandbox presets | Project config only for trusted projects; admin `requirements.toml` |
| **Cursor** | Yes (cursor.com/docs/context/mcp) | stdio, remote HTTP/SSE | OAuth (dynamic or static client), headers | **Asks before each MCP tool by default** | `permissions.json` allowlists; enterprise controls |
| **Devin Desktop** | Yes (docs.devin.ai/desktop/cascade/mcp) | stdio, Streamable HTTP, SSE | OAuth on all transports | Not stated in snippet | Custom MCP registries; admin allowlist (Teams/Enterprise) |
| **Antigravity** | Yes (antigravity.google/docs/mcp) | stdio, remote (`serverUrl`) | OAuth with dynamic client registration; headers | **Ask mode by default** for unconfigured tools | Workspace and global config; plugins can ship MCP |
| **Kiro** | Yes (kiro.dev/docs/mcp) | stdio, remote | OAuth (DCR), env-var interpolation | Not stated in snippet | Enterprise allow-list; registry that limits which servers can run |
| **GitHub Copilot** | Yes (Microsoft Learn plan table: MCP on all tiers) | — | — | — | Org policies (Business/Enterprise) |

**Reading:** MCP is now **expected of every serious engineering platform**, so it will not decide the
winner by itself. The differences that matter are remote-server OAuth, per-tool approval, allowlists and
registries, and audit logs. Phase 3 compares those.

---

## 5. YouTube investigation

**Status: catalogued, not watched.** 35 videos were identified through YouTube-restricted search. For
each one, the register records the title, URL, product, what the listing claims and what can be concluded.
Channel names, exact dates and sponsorship were **mostly not visible** in search listings. They are marked
"not shown" rather than guessed. Full register: [`youtube_register.csv`](youtube_register.csv).

### What the catalogue shows

| Theme | Videos (examples) | What can responsibly be concluded |
|---|---|---|
| **Full-stack builds with Cursor** | "Build Full Stack AI Job Application Agent SaaS App with Next.js, React & Cursor" (Jul 2026, Next.js + Supabase + CodeRabbit); "Cursor 2.0 Full-Stack App Build with Composer 1, Parallel Agents, and Native Browser"; "Building A Web App entirely using cursor AI agent (With Real Time Bugs)" | Cursor has the largest catalogue of long-form full-stack builds, including ones that show debugging. Volume ≠ quality |
| **Codex app reviews** | "I Tested Every Codex Feature So You Don't Have To (2026)"; "OpenAI Codex App For Coding" (full-stack build in a real-world scenario); "GPT-5.3 Codex Review: Great Security, Frustrating Workflow?" | Developers report strong output and security but workflow friction. That matches written reviews describing Codex as batch/async rather than conversational |
| **Devin Desktop (ex-Windsurf)** | "Windsurf to Devin Desktop in 2026: What Changed and What Carried On?"; "Devin IDE 2.0 (Windsurf) review — … dropped from $500 to $20/month" | Mostly explainer content about the rebrand; **little long-form build evidence yet** |
| **Antigravity** | "I Built an Android App with Google Antigravity (My HONEST Review)"; "Google Antigravity Review: I Built a Full App with 0 Code…"; "How to Use Google Antigravity Step by Step" (notes results vary by run and model) | Large beginner and no-code catalogue. Written hands-on reviews (InfoWorld, awesomeagents) report a rough launch and a desktop app with no code editor |
| **Copilot agents** | "GitHub Copilot Coding Agent + Playwright MCP = Fully Autonomous Web Dev"; "When to use GitHub Copilot coding agent versus agent mode" (GitHub's own) | The coding agent can use Playwright MCP to verify its own work. Much content is vendor-produced |
| **Kiro** | "Kiro Has Changed How I Build Software"; "Kiro Hands-On: AWS's Spec-Driven IDE and EARS Requirements"; "AWS Kiro Full Course 2026" (install → deploy on AWS) | The spec-driven workflow is consistently praised for structure; one hands-on video tests building a *secure* app (result not visible) |
| **Replit** | "I Vibe Code Tested Replit Agent 4 Live (Honest…)"; "The Replit AI Agent DISASTER: Production Database Deleted In SECONDS!" | Positive build demos *and* the best-known failure case |
| **Category A comparisons** | "We Built Apps in 4 Different AI Platforms - The Results Shocked Us"; "Emergent vs Lovable vs Replit vs Base44" | A viewer comment notes that Replit ran self-tests the others did not (unequal comparison) and that Replit had a real publish step |
| **MCP demos** | "I Built an Agentic SDLC Demo with Cursor, MCP Servers, Playwright, GitHub, and Vercel in 1 Hour" (prompts preserved in repo commits, so verifiable); "How To Connect Supabase MCP To Codex"; "Supabase MCP with Cursor" (warns: never commit `.cursor/mcp.json` with credentials) | MCP integration with Supabase, Playwright and GitHub is demonstrated for Cursor, Codex and Copilot |
| **Security failures** | "AI Hacked My Vibe-Coded App. It Found 13 Vulnerabilities."; "Enrichlead vibe coding security incident: AI-Generated App Hacked" | Recurring failure modes: hard-coded keys, unauthenticated backends, missing access control |

**Sponsorship:** not determinable from listings. **No video in this register is treated as independent
proof** until it is watched (or its transcript read) in a later session with web access.

---

## 6. Developer community evidence

Reddit and Hacker News pages could not be opened directly. Reddit threads did not appear in search
results. The community evidence below comes from **vendor-run public forums** (forum.cursor.com,
community.openai.com, discuss.ai.google.dev), review sites (Trustpilot, G2) and dev blogs.

| Recurring theme | Where it appears | Assessment |
|---|---|---|
| **Usage limits and metering frustrate users on every platform** | Cursor forum ("The New Pricing System is Insane", "Now we have much stricter usage limits", "$20 Pro Plan No Longer Viable"); OpenAI forum ("Codex Rate Limits Discussion Thread", 40+ pages; "New usage limits in April makes Codex unusable for average developers"; reports that GPT-5.6 drains limits faster); Google forum (Antigravity Pro **multi-day lockouts instead of 5-hour resets**; staff confirmed new weekly limits) | **Verified pattern** (many independent users, multiple vendors). Antigravity's is the most severe: advertised reset terms changed after purchase |
| **Users moving from Cursor to Codex / Claude Code** | Cursor forum threads | Opinion, but recurring |
| **Credits burned fixing the AI's own bugs ("debug loop")** | Lovable: Trustpilot, G2, several blogs. Lovable's FAQ says "Try to fix" is free | Recurring user experience; vendor statistics from competitors are unreliable |
| **Spec-driven development: more structure, sometimes slower** | Kiro: Product Hunt praise; InfoQ reports HN users saying specs slowed them down (2025) | Mixed; depends on project size |
| **Agent safety in production** | Replit database deletion (2025) is still the reference case cited in 2026 discussions | Verified incident, since mitigated |

---

## 7. Independent research that applies to all platforms

| Study | Finding | Relevance |
|---|---|---|
| **Veracode GenAI Code Security Report** (Jul 2025; new edition Oct 2026) | 2025: AI chose the insecure option in **45%** of 80 tasks across 100+ models. Java >70% failure. Oct 2026: average pass rate rose to **62%** (38% vulnerable), but the weakest models still fail 44–50%. The best reached 73% | **Even the best models produce vulnerable code in roughly 1 task in 4.** Independent scanning (Semgrep, CodeQL, Gitleaks, ZAP) is mandatory whatever platform wins. **Model choice matters**, so a platform that gives access to top models has a real security advantage |
| **METR randomised trial** (Jul 2025; update Feb 2026) | 2025: experienced open-source developers were **19% slower** with AI, while believing they were 20% faster. Feb 2026 update: likely faster now, but selection effects make the estimate unreliable | Self-reported speed claims in YouTube videos are weak evidence. Measure your own results |

---

## 8. Provisional observations after Phase 2 (not scores)

| Candidate | Trust/privacy (individual plan) | Security track record | MCP | Phase 2 signal |
|---|---|---|---|---|
| **OpenAI Codex** | Good, but needs two opt-outs | Many CVEs, **transparently disclosed** | Strong, official | Strong contender |
| **Cursor** | **Strong** (Privacy Mode + ZDR; SOC 2 II) | Many CVEs, including MCP trust bypasses; fixed | Strong, official, best approval controls in docs | Strong contender |
| **Kiro** | **Strong on Pro** (no training on paid tiers; AWS compliance) | High CVE count, **formal AWS bulletins** | Strong, official, enterprise registry | Strong contender (under-covered by YouTube) |
| **GitHub Copilot** | Weak for individuals (trains by default since Apr 2026; certifications scoped to Business/Enterprise) | CamoLeak (9.6), fixed | Present on all tiers | Contender. Privacy default and 2026 sign-up instability count against it |
| **Devin Desktop** | Unclear (contradictory docs) | Not yet investigated | Strong, official | Contender with open questions; product churn (rebrand, Cascade removal) |
| **Antigravity** | Unclear (conflicting statements) | Exfiltration called a "known issue"; Secure Mode bypass | Official | **Downgraded**: quota lockouts, terms ambiguity, vendor stance on exfiltration |
| **Replit** | Medium (SOC 2 II; training policy not found) | DB deletion (2025), mitigated | Offers itself as an MCP server; client support to check | Best of Category A; remains as the hybrid comparator |
| **Lovable / Base44 / Bolt / v0** | Weak or unverified | Platform-level incidents (Lovable ×2, Base44, Vercel) | Unverified | Comparison set only. Very unlikely to win under the brief's weighting |

### Shortlist carried into Phase 3

**Core five:** Codex · Cursor · Kiro · GitHub Copilot · Devin Desktop.
**Kept as challenger:** Antigravity (it must recover on quota reliability and data terms to stay
competitive). **Hybrid comparator:** Replit. **Category A reference set:** Lovable, Bolt, v0, Base44.

---

## 9. Gaps carried to Phase 3

1. Devin Desktop / Windsurf vulnerability history (not searched).
2. Antigravity-specific certifications and the exact text of Antigravity Additional Terms §5.
3. Lovable trust center contents; Bolt (StackBlitz) and Base44 certifications.
4. Replit's training and retention policy.
5. Cursor ISO 27001/42001: confirm on trust.cursor.com.
6. Watch the top 10 videos in the register (or read transcripts) once web access is available.
7. Reddit and Hacker News threads: not reachable in this environment.
