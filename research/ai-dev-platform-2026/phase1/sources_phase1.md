# Phase 1 sources

All sources were accessed **2026-12-02** through web search results. Direct page loads were blocked (see
`../research_log.md`), so "Finding" is what the search engine returned from that page. These must be
re-checked against the live page in Phase 2 wherever they support a scored claim.

Source type follows the brief's evidence order: **Official doc**, **Official blog/newsroom** (vendor),
**Journalism**, **Third-party tracker/blog**, **Community**.

## Official vendor sources

| # | Source | URL | Published | Type | Finding |
|---|---|---|---|---|---|
| O1 | OpenAI — Codex MCP docs | https://developers.openai.com/codex/mcp | — | Official doc | MCP config in `~/.codex/config.toml` or project `.codex/config.toml` (trusted projects only); stdio and Streamable HTTP servers; bearer and OAuth; `codex mcp add/list/login`; shared across app, CLI, IDE extension |
| O2 | OpenAI — Codex pricing | https://developers.openai.com/codex/pricing | — | Official doc | Indexed but plan details not visible in snippet; Codex included in ChatGPT plans, API-key usage billed separately |
| O3 | OpenAI — "Codex for (almost) everything" | https://openai.com/index/codex-for-almost-everything/ | Apr 2026 | Official blog | Background computer use, 90+ plugins, in-app browser, SSH devboxes (alpha) |
| O4 | OpenAI — Codex flexible pricing for teams | https://openai.com/index/codex-flexible-pricing-for-teams/ | 2026 | Official blog | Credit-based pricing for teams |
| O5 | Cursor — Models & pricing docs | https://cursor.com/docs/models | — | Official doc | Pro includes $20 of API agent usage plus bonus; Pro+ and Ultra described as multiples |
| O6 | Cursor — 3.0 changelog | https://cursor.com/changelog/3-0 | 2 Apr 2026 | Official blog | Agent-first interface, Agents Window |
| O7 | Cursor — Composer page | https://cursor.com/composer | — | Official | Composer 2.5 described as improvement over Composer 2 |
| O8 | Cognition — Introducing Devin Desktop | https://cognition.ai/blog/introducing-devin-desktop | Jun 2026 | Official blog | Devin Desktop is the next generation of Windsurf |
| O9 | Devin docs — Devin Desktop FAQ | https://docs.devin.ai/desktop/devin-desktop-faq | 2026 | Official doc | Windsurf settings ported automatically |
| O10 | Cognition — New self-serve plans for Devin | https://cognition.ai/blog/new-self-serve-plans-for-devin | 14 Apr 2026 | Official blog | Restructured self-serve plans |
| O11 | Devin — Windsurf pricing plans | https://devin.ai/blog/windsurf-pricing-plans | 2026 | Official blog | Quota-based plans |
| O12 | Google — I/O 2026 developer highlights | https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-developer-highlights/ | 19 May 2026 | Official blog | Antigravity 2.0 desktop app, managed agents, migration advice |
| O13 | Google — Antigravity pricing | https://antigravity.google/pricing | — | Official | Enterprise standard/Plus from $30/seat; pay-as-you-go $0 seat fee for eligible Gemini Enterprise customers |
| O14 | Firebase — Studio sunset and migration | https://firebase.google.com/docs/studio/migrating-project | 2026 | Official doc | Sign-ups disabled 22 Jun 2026; sunset 22 Mar 2027; migrate to Antigravity |
| O15 | GitHub — Copilot plans docs | https://docs.github.com/en/copilot/get-started/plans | — | Official doc | Plan structure (tables partially rendered in snippet) |
| O16 | GitHub blog — usage-based billing | https://github.blog/?p=95572 | 2026 | Official blog | Copilot moving to usage-based billing |
| O17 | GitHub blog — Universe 2026 | https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/ | Oct 2026 | Official blog | Copilot app, Projects, Fusion |
| O18 | GitHub blog — Copilot app | https://github.blog/news-insights/product-news/github-copilot-app-the-agent-native-desktop-experience/ | 2026 | Official blog | Agent-native desktop app |
| O19 | Microsoft Learn — Compare Copilot plans | https://learn.microsoft.com/en-in/training/modules/get-started-github-copilot/3-compare-github-copilot-plans | — | Official doc | MCP listed on Free, Pro, Pro+, Business, Enterprise; coding agent on Pro/Pro+ |
| O20 | Kiro — pricing | https://kiro.dev/pricing/ | 2026 | Official | Pro $20, Pro+ $40, Pro Max $100, Power $200; add-on credits $0.04 |
| O21 | Kiro — Pro Max announcement | https://kiro.dev/blog/kiro-pro-max/ | Jun 2026 | Official blog | New $100 tier |
| O22 | Kiro — billing docs | https://kiro.dev/docs/billing/ | 2026 | Official doc | Five tiers; trial credits from 1 Nov 2026 |
| O23 | Replit — Pro plan / Core price change | https://replit.com/blog/pro-plan | Feb 2026 | Official blog | Core cut from $25 to $20; Pro $100 |
| O24 | Replit docs — Core plan | https://docs.replit.com/billing/plans/replit-core | 2026 | Official doc | $20 credits, Agent Plan/Build modes, 7-day DB restore |
| O25 | Replit — Introducing Agent 4 | https://replit.com/blog/introducing-agent-4-built-for-creativity | Mar 2026 | Official blog | Parallel agents, infinite canvas |
| O26 | Replit changelog 2026-04-17 | https://docs.replit.com/updates/2026/04/17/changelog | 17 Apr 2026 | Official doc | Agent modes; Replit Agent as MCP server on Google Cloud Marketplace |
| O27 | Replit changelog 2026-04-24 | https://docs.replit.com/updates/2026/04/24/changelog | 24 Apr 2026 | Official doc | Security Agent groups findings into fix tasks |
| O28 | Vercel — Updated v0 pricing | https://vercel.com/blog/updated-v0-pricing | 2026 | Official blog | Token-metered credits |
| O29 | JetBrains — Introducing Air | https://blog.jetbrains.com/blog/2026/09/22/introducing-jetbrains-air/ | 22 Sep 2026 | Official blog | Agentic development environment |
| O30 | JetBrains — Air public preview | https://blog.jetbrains.com/air/2026/03/air-launches-as-public-preview-a-new-wave-of-dev-tooling-built-on-26-years-of-experience/ | Mar 2026 | Official blog | Free public preview (macOS first) |
| O31 | JetBrains — Air in IDEs EAP | https://blog.jetbrains.com/ai/2026/10/air-in-ides-eap/ | Oct 2026 | Official blog | EAP plugin / 2026.3 EAP builds |
| O32 | JetBrains — Air plans and pricing | https://www.jetbrains.com/help/air/plans-and-pricing.html | — | Official doc | AI credits, 1 credit = $1 provider cost |
| O33 | Factory — individual plans docs | https://docs.factory.ai/pricing/individuals | 2026 | Official doc | Pro $20, Plus $100 |
| O34 | Warp — pricing | https://www.warp.dev/pricing?product=warp | — | Official | Build includes $20 agent usage; Max $200 |
| O35 | Warp — Oz launch press release | https://www.warp.dev/newsroom/2026/2/10/warp-launches-oz-the-orchestration-platform-for-cloud-coding-agents | 10 Feb 2026 | Official newsroom | Oz cloud agent orchestration |
| O36 | Warp — open-source ADE press release | https://www.warp.dev/newsroom/2026/4/28/warp-open-sources-its-agentic-development-environment | 28 Apr 2026 | Official newsroom | Client open-sourced |
| O37 | Zed — pricing | https://zed.dev/pricing | — | Official | Personal $0, Pro $10; unlimited use with own keys/external agents |
| O38 | Zed — Anthropic billing changes | https://zed.dev/blog/anthropic-subscription-changes | May–Jun 2026 | Official blog | ACP usage of Claude subscriptions status |
| O39 | Augment — token-based pricing docs | https://docs.augmentcode.com/models/token-based-pricing | 2026 | Official doc | Provider list price + 40% service fee |
| O40 | Mistral — Vibe 2.0 | https://mistral.ai/en/news/mistral-vibe-2-0/ | 27 Jan 2026 | Official blog | Vibe on Le Chat Pro/Team |
| O41 | Mistral — Devstral 2 + Vibe CLI | https://mistral.ai/news/devstral-2-vibe-cli/ | 9 Dec 2025 | Official blog | Devstral 2 models, open-source CLI |
| O42 | Anthropic — Choosing a Claude plan | https://support.claude.com/en/articles/11049741-choosing-a-claude-plan | 2026 | Official doc | Pro/Max include Claude Code (reference point only) |
| O43 | Qwen Code npm README | https://cdn.jsdelivr.net/npm/@qwen-code/qwen-code@0.17.0/README.md | 2026 | Official (project) | Qwen OAuth free tier discontinued 15 Apr 2026 |

## Journalism

| # | Source | URL | Published | Finding |
|---|---|---|---|---|
| J1 | TechCrunch — Antigravity 2.0 | https://techcrunch.com/2026/05/19/google-launches-antigravity-2-0-with-an-updated-desktop-app-and-cli-tool/ | 19 May 2026 | Desktop app + CLI launch |
| J2 | The Next Web — Antigravity platform | https://thenextweb.com/news/google-antigravity-2-desktop-cli-sdk-io-2026 | May 2026 | Desktop app, CLI, SDK |
| J3 | The Register — Antigravity price protest | https://www.theregister.com/2026/03/12/users_protest_as_google_antigravity/ | 12 Mar 2026 | User backlash over pricing/quotas |
| J4 | TechCrunch — Cognition acquires Windsurf | https://www.techcrunch.com/2025/07/14/cognition-maker-of-the-ai-coding-agent-devin-acquires-windsurf/ | 14 Jul 2025 | Ownership history |
| J5 | Fortune — Codex app launch | https://fortune.com/2026/02/02/openai-launches-codex-app-to-bring-coding-models-to-more-users-openclaw-ai-agents/ | 2 Feb 2026 | Codex desktop app (macOS) |
| J6 | MacRumors — $100 ChatGPT tier | https://www.macrumors.com/2026/04/09/openai-pro-subscription-tiers/ | 9 Apr 2026 | New $100 tier for heavier Codex use |
| J7 | VentureBeat — Cursor Composer 2 | https://venturebeat.com/technology/cursors-new-coding-model-composer-2-is-here-it-beats-claude-opus-4-6-but | Mar 2026 | Composer 2 release |
| J8 | InfoWorld — GitHub multi-agent overhaul | https://www.infoworld.com/article/4242710/github-bets-on-multi-agent-software-development-with-copilot-overhaul.html | Oct 2026 | Universe 2026 coverage |
| J9 | The Next Web — Copilot Fusion | https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents | Oct 2026 | Copilot Fusion launch |
| J10 | TechRadar — Google kills Jules | https://techradar.com/pro/google-kills-off-jules-its-ai-coding-agent-which-promised-to-do-all-the-jobs-you-didnt-want-to | 2026 | Jules wind-down |
| J11 | TechRepublic — Firebase Studio shutdown | https://www.techrepublic.com/article/news-firebase-studio-shutdown-march-2027-migration/ | 2026 | Shutdown March 2027 |
| J12 | VentureBeat — Meta Muse Code | https://venturebeat.com/ai/meta-enters-the-ai-coding-wars-with-muse-spark-1-2-and-muse-code-with-persistent-async-background-agents/ | Aug 2026 | Muse Code + Muse Spark 1.2 |
| J13 | InfoWorld — Muse Code | https://www.infoworld.com/article/4206084/meta-launches-muse-code-for-complex-software-work-with-persistent-ai-agents.html | Aug 2026 | Persistent background agents |
| J14 | The Register — Trae telemetry | https://www.theregister.com/2025/07/28/bytedance_trae_telemetry/ | 28 Jul 2025 | Telemetry continued with tracking disabled (report predates 2026 builds) |
| J15 | The Register — Kiro pricing backlash | https://www.theregister.com/2025/08/18/aws_updated_kiro_pricing/ | 18 Aug 2025 | 2025 pricing criticised; AWS cited a bug |
| J16 | TechTarget — Kiro coding agents | https://www.techtarget.com/it-infrastructure/news/366627715/AWS-Kiro-coding-agents-highlight-spec-driven-development | 2026 | Spec-driven workflow; Pro+ tier |
| J17 | The Register — Augment pricing model | https://www.theregister.com/2025/10/15/augment_pricing_model/ | 15 Oct 2025 | Pricing history |
| J18 | DevOps.com — JetBrains Air + Junie CLI | https://devops.com/jetbrains-launches-air-and-junie-cli-to-blend-traditional-ide-with-ai-agents/ | 2026 | Air launch coverage |
| J19 | Fast Company — Warp | https://www.fastcompany.com/91489692/warp-unveils-new-software-for-collaborative-ai-coding | 2026 | Warp collaborative AI coding |
| J20 | InfoWorld — guide to AI dev environments | https://www.infoworld.com/article/4206868/a-brief-guide-to-ai-powered-software-development-environments.html | 2026 | Market overview |
| J21 | Unite.ai / Taiwan News — Emergent Series C | https://www.taiwannews.com.tw/en/news/6403445 | 17 Jul 2026 | $130M Series C at $1.5B (company press release) |
| J22 | eWeek — Emergent Series B | https://www.eweek.com/news/emergent-vibe-coding-funding/ | Jan 2026 | $70M Series B |

## Third-party trackers and blogs (used only for cross-checking prices and dates)

| # | Source | URL | Finding |
|---|---|---|---|
| T1 | DEV — "Windsurf is now Devin Desktop" | https://dev.to/jovan_chan_9500711396d4e6/windsurf-is-now-devin-desktop-what-the-june-2-rebrand-agent-command-center-default-surface-and-5d0i | Rebrand date 2 Jun 2026 |
| T2 | Digital Applied — Windsurf to Devin Desktop | https://digitalapplied.com/blog/windsurf-becomes-devin-desktop-ide-migration-2026 | Migration notes (5 Jun 2026) |
| T3 | PricingSaaS — Windsurf | https://pricingsaas.com/companies/windsurf | Plans incl. Teams |
| T4 | eesel — Codex pricing | https://eesel.ai/blog/openai-codex-pricing | Plan lineup, credit change dates |
| T5 | UI Bakery — Codex pricing | https://uibakery.io/blog/openai-codex-pricing | Credits and rate card |
| T6 | DEV — Cursor pricing 2026 | https://dev.to/rahulxsingh/cursor-pricing-in-2026-hobby-pro-pro-ultra-teams-and-enterprise-plans-explained-4b89 | Pro+ $60, Ultra $200 (third-party) |
| T7 | Finout — Cursor pricing changes | https://www.finout.io/blog/what-happened-to-cursor-pricing-2026-guide-5-cost-cutting-tips | Auto mode joining the meter (Aug 2026) |
| T8 | DEV — Antigravity 2.0 review | https://dev.to/jovan_chan_9500711396d4e6/google-antigravity-20-review-2026-browser-subagent-20month-pro-and-the-quota-problem-6ob | Quota complaints |
| T9 | Korben — Antigravity pricing | https://korben.info/en/google-antigravity-free-to-275-per-month.html | Price escalation complaint |
| T10 | DEV — Copilot Pro tier paused | https://dev.to/techsifted/github-copilot-pricing-2026-pro-tier-paused-what-you-need-to-know-jh2 | Individual sign-up pause claim |
| T11 | Tech Insider — Copilot usage billing | https://tech-insider.org/ie/github-copilot-usage-based-billing-2026/ | AI Credits at $0.01 |
| T12 | Morph — Kiro pricing | https://www.morphllm.com/kiro-pricing | Credit allowances |
| T13 | AlternativeTo — Replit plan restructure | https://alternativeto.net/news/2026/2/replit-restructures-plans-with-lower-core-pricing-and-launches-pro-for-advanced-teams | Core $20, Pro launch |
| T14 | eesel — Lovable pricing | https://www.eesel.ai/blog/lovable-pricing | Plans, credits, hidden costs |
| T15 | Activepieces — Lovable Cloud pricing | https://www.activepieces.com/blog/lovable-cloud-pricing-in-2026-and-what-a-build-costs | Cloud usage costs |
| T16 | Dupple — Bolt pricing | https://dupple.com/learn/bolt-new-pricing | Free/Pro/Teams |
| T17 | UI Bakery — v0 pricing | https://uibakery.io/blog/vercel-v0-pricing-explained-what-you-get-and-how-it-compares | Tiers, credits |
| T18 | Morph — Base44 review | https://www.morphllm.com/base44-review | Export / lock-in notes |
| T19 | Coddy — Base44 review | https://coddy.tech/build/vs/base44 | Backend non-portable in ZIP exports |
| T20 | Tailkits — Base44 | https://tailkits.com/tools/base44/ | Builder tier features |
| T21 | Fourweekmba — Jules exit guide | https://fourweekmba.com/ai-google-shuts-jules-exit-guide-points-users-to-claude-code/ | Wind-down by 31 Dec 2026 |
| T22 | wetheflywheel — open-source agents | https://wetheflywheel.com/en/guides/open-source-ai-coding-agents-2026/ | Cline/Kilo/OpenCode comparison |
| T23 | Kilo — Roo vs Cline vs Kilo | https://kilo.ai/compare/roo-vs-cline-vs-kilo | Roo archived 15 May 2026 (vendor page) |
| T24 | fast.io — Augment review | https://fast.io/resources/augment-ai-review-2026/ | Completions sunset; Harness move |
| T25 | Developers Digest — Droid plans | https://www.developersdigest.tech/coding-agent-plans/droid | Factory tiers |
| T26 | Paralect — top agentic IDEs | https://www.paralect.com/stack/top-agentic-ides | Market overview |
| T27 | Terminal Trove — Kimi vs Qwen | https://terminaltrove.com/compare/ai-coding-agents/kimi-cli-vs-qwen-code/ | Apache-2.0 licensing |
| T28 | Zapier — Lovable vs Bolt | https://zapier.com/blog/lovable-vs-bolt/ | Category A positioning (Jul 2026) |
| T29 | Morph — best vibe coding tools | https://www.morphllm.com/best-vibe-coding-tools | Category A landscape incl. Emergent |
| T30 | Vellum — best AI coding agents | https://www.vellum.ai/blog/best-ai-coding-agents | Market overview (secondary) |
