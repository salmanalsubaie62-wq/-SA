# Phase 2 sources

All accessed **2026-12-02** through search-engine results (direct page access blocked). YouTube sources
are listed separately in [`youtube_register.csv`](youtube_register.csv).

## Trust, privacy and compliance

| # | Source | URL | Type | Finding |
|---|---|---|---|---|
| P1 | Cursor — Security | https://cursor.com/security | Official | SOC 2 Type II (report on request), annual pentests |
| P2 | Cursor — Privacy help | https://cursor.com/help/security-and-privacy/privacy | Official doc | Privacy Mode: no training, ZDR with providers; DPA excludes individual plans; ZDR not for own API keys |
| P3 | Cursor — Privacy and data governance | https://cursor.com/docs/enterprise/privacy-and-data-governance | Official doc | Enterprise enforcement of Privacy Mode |
| P4 | OpenAI — Business data privacy, security and compliance | https://openai.com/business-data/ | Official | No training on Business/Enterprise/Edu/API by default; SOC 2 Type 2, ISO 27001, CSA STAR |
| P5 | OpenAI Help — How your data is used to improve model performance | https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance | Official doc | Personal Free/Plus/Pro share data by default; opt-out toggle |
| P6 | OpenAI Help — Data controls FAQ | https://help.openai.com/en/articles/7730893-data-controls-faq | Official doc | Separate Codex "Include environments" training setting |
| P7 | OpenAI — Running Codex safely | https://openai.com/index/running-codex-safely/ | Official blog | Sandbox, approvals, admin requirements.toml, compliance logs |
| P8 | OpenAI — Codex agent approvals & security | https://developers.openai.com/codex/agent-approvals-security | Official doc | Sandbox modes and approval presets |
| P9 | Devin docs — Security (admin) | https://docs.devin.ai/admin/security | Official doc | SOC 2 Type II; training default on with opt-out → ZDR |
| P10 | Devin docs — Enterprise security | https://docs.devin.ai/enterprise/security-access/security/enterprise-security | Official doc | "Does not train on customer data by default" (conflicts with P9) |
| P11 | Google AI forum — Is prompt data used for training | https://discuss.ai.google.dev/t/is-prompt-data-used-for-training/187167 | Vendor forum | Staff reply: consumer and Free plans not used for training |
| P12 | Google AI forum — Telemetry off: what does it stop? | https://discuss.ai.google.dev/t/personal-google-ai-ultra-what-exactly-does-enable-telemetry-off-stop-training-retention-human-review/191335 | Vendor forum | Users cite Section 5 / telemetry toggle |
| P13 | Antigravity — Terms | https://antigravity.google/terms | Official | Not retrieved (to read in Phase 3) |
| P14 | GitHub blog — Updates to Copilot interaction data usage policy | https://github.blog/news-insights/product-news/updates-to-github-copilot-interaction-data-usage-policy/ | Official blog | Individual-plan interaction data used for training unless opted out |
| P15 | GitHub changelog — Privacy Statement and ToS updates (25 Mar 2026) | https://github.blog/changelog/2026-03-25-updates-to-our-privacy-statement-and-terms-of-service-how-we-use-your-data/ | Official | Policy change |
| P16 | InfoQ — Copilot training data | https://infoq.com/news/2026/04/github-copilot-training-data | Journalism | Coverage of policy |
| P17 | GitHub changelog — Copilot compliance SOC 2 / ISO scope (2024) | https://github.blog/changelog/2024-06-03-github-copilot-compliance-soc-2-type-1-report-and-iso-iec-270012013-certification-scope/ | Official | ISO 27001 scope: Copilot Business/Enterprise |
| P18 | GitHub Copilot Trust Center | https://resources.github.com/copilot-trust-center | Official | Certifications list |
| P19 | GitHub changelog — Changes to Copilot plans for individuals (20 Apr 2026) | https://github.blog/changelog/2026-04-20-changes-to-github-copilot-plans-for-individuals/ | Official | Sign-up pause |
| P20 | GitHub community — Usage-based billing FAQ | https://github.com/orgs/community/discussions/197089 | Vendor community | Reopening and billing |
| P21 | InfoWorld — GitHub pauses new Copilot sign-ups | https://www.infoworld.com/article/4161278/github-s-new-copilot-sign-ups-as-agentic-ai-strains-infrastructure.html | Journalism | Pause cause: compute demand |
| P22 | The Register — GitHub grounds Copilot accounts | https://www.theregister.com/2026/04/20/microsofts_github_grounds_copilot_account/ | Journalism | Pause coverage |
| P23 | Kiro — Data protection | https://kiro.dev/docs/privacy-and-security/data-protection/ | Official doc | Pro/Enterprise not used for training; Free opt-out |
| P24 | Kiro — Compliance validation | https://kiro.dev/docs/privacy-and-security/compliance-validation/ | Official doc | AWS compliance programmes, HIPAA |
| P25 | Replit — Information security overview | https://docs.replit.com/teams/information-security/overview | Official doc | SOC 2 Type II; GCP US hosting; AES-256 |
| P26 | Replit — Shared responsibility model | https://docs.replit.com/references/security/shared-responsibility-model | Official doc | Responsibility split |

## Vulnerabilities and incidents

| # | Source | URL | Type | Finding |
|---|---|---|---|---|
| V1 | OpenAI advisory CVE-2026-19591 | https://openai.com/security/advisories/cve-2026-19591/ | Vendor advisory | PowerShell approval bypass |
| V2 | OpenAI advisory CVE-2026-19590 | https://openai.com/security/advisories/cve-2026-19590/ | Vendor advisory | Git hook in Desktop |
| V3 | OpenAI advisory CVE-2026-19592 | https://openai.com/security/advisories/cve-2026-19592/ | Vendor advisory | Git fsmonitor |
| V4 | OpenAI advisory CVE-2026-19593 | https://openai.com/security/advisories/cve-2026-19593/ | Vendor advisory | Git attribute filter (Desktop) |
| V5 | OpenAI advisory CVE-2025-59532 | https://openai.com/security/advisories/cve-2025-59532/ | Vendor advisory | Sandbox write outside workspace |
| V6 | NVD — CVE-2025-61260 | https://nvd.nist.gov/vuln/detail/CVE-2025-61260 | Official registry | Codex CLI MCP config command injection |
| V7 | Check Point — Cursor MCPoison | https://research.checkpoint.com/2025/cursor-vulnerability-mcpoison/ | Security research | MCP trust bypass |
| V8 | Tenable — CVE-2025-54135/54136 FAQ | https://www.tenable.com/blog/faq-cve-2025-54135-cve-2025-54136-vulnerabilities-in-cursor-curxecute-mcpoison | Security research | CurXecute + MCPoison |
| V9 | Tenable — CVE-2026-22708 | https://www.tenable.com/cve/CVE-2026-22708 | Registry | Shell built-in approval bypass (CVSS v4 9.2) |
| V10 | The Register — MCPoison | https://www.theregister.com/2025/08/05/mcpoison_bug_abuses_cursor_mcp/ | Journalism | Persistent code execution via MCP |
| V11 | DEV/Armor1 — CVE-2026-26268 | https://dev.to/armor1ai/how-to-check-if-youre-affected-by-cve-2026-26268-in-cursor-and-what-to-do-4nd2 | Blog | Malicious repo during git op (secondary) |
| V12 | Simon Willison — Antigravity exfiltrates data | https://simonwillison.net/2025/Nov/25/google-antigravity-exfiltrates-data/ | Independent expert | PromptArmor finding; "known issue" |
| V13 | CyberScoop — Antigravity sandbox escape | https://cyberscoop.com/google-antigravity-pillar-security-agent-sandbox-escape-remote-code-execution/ | Journalism | Secure Mode bypass RCE |
| V14 | CSA research note — agentic IDE sandbox escape | https://labs.cloudsecurityalliance.org/research/csa-research-note-agentic-ide-prompt-injection-sandbox-esc | Independent research | 22 Apr 2026 note |
| V15 | TechRadar — Antigravity security issues | https://www.techradar.com/pro/googles-ai-powered-antigravity-ide-already-has-some-worrying-security-issues | Journalism | Early issues |
| V16 | Legit Security — CamoLeak | https://legitsecurity.com/blog/camoleak-critical-github-copilot-vulnerability-leaks-private-source-code | Security research | CVSS 9.6 exfiltration |
| V17 | The Register — Copilot Chat vulnerability | https://www.theregister.com/2025/10/09/github_copilot_chat_vulnerability/ | Journalism | CamoLeak coverage |
| V18 | AWS bulletin 2026-001 | https://aws.amazon.com/security/security-bulletins/2026-001-AWS/ | Vendor advisory | Kiro fix |
| V19 | AWS bulletin 2026-009 | https://aws.amazon.com/security/security-bulletins/2026-009-AWS | Vendor advisory | Kiro fix |
| V20 | AWS bulletin 2026-074 | https://aws.amazon.com/security/security-bulletins/2026-074-aws/ | Vendor advisory | Kiro fix |
| V21 | Intezer — RCE in Kiro | https://research.intezer.com/blog/2026/07/remote-code-execution-kiro/ | Security research | Hidden web-page instruction → RCE |
| V22 | The Hacker News — AWS Kiro flaw | https://thehackernews.com/2026/07/aws-kiro-flaw-let-poisoned-web-page.html | Journalism | Coverage of V21 |
| V23 | INCIBE — CVE-2026-95985 | https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2026-95985 | Registry | Kiro file-write tool, fixed 1.0.242 |
| V24 | The Register — Replit SaaStr response | https://www.theregister.com/2025/07/22/replit_saastr_response/ | Journalism | DB deletion + safeguards |
| V25 | eWeek — Replit DB deletion | https://www.eweek.com/news/replit-ai-coding-assistant-failure/ | Journalism | Incident details |
| V26 | The Register — Lovable denies data leak | https://www.theregister.com/2026/04/20/lovable_denies_data_leak/ | Journalism | Apr 2026 BOLA response |
| V27 | The Register — Lovable app exposed 18K users | https://www.theregister.com/2026/02/27/lovable_app_vulnerabilities | Journalism | Feb 2026 |
| V28 | The Next Web — Lovable exposed for 48 days | https://thenextweb.com/news/lovable-vibe-coding-security-crisis-exposed | Journalism | BOLA timeline |
| V29 | SentinelOne — CVE-2025-48757 | https://www.sentinelone.com/vulnerability-database/cve-2025-48757/ | Registry | Lovable RLS |
| V30 | Wiz — Critical vulnerability in Base44 | https://wiz.io/blog/critical-vulnerability-base44 | Security research | Auth bypass on private apps |
| V31 | SecurityWeek — Base44 flaw | https://www.securityweek.com/flaw-in-vibe-coding-platform-base44-exposed-private-enterprise-applications/ | Journalism | Coverage |
| V32 | Vercel — April 2026 security incident bulletin | https://vercel.com/kb/bulletin/vercel-april-2026-security-incident | Vendor bulletin | Non-sensitive env vars read; closed 16 Oct |
| V33 | BleepingComputer — Vercel confirms breach | https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/ | Journalism | Coverage |
| V34 | Vercel — v0 vibe coding securely | https://vercel.com/blog/v0-vibe-coding-securely | Vendor blog | Blocks deployments with exposed secrets (vendor claim) |
| V35 | Bolt — Security audit on publish | https://bolt.new/blog/security-audit-on-publish | Vendor blog | Publish-time audit |

## MCP documentation

| # | Source | URL | Finding |
|---|---|---|---|
| M1 | Cursor — MCP | https://cursor.com/docs/context/mcp | Remote + stdio, OAuth (static/DCR), approval by default |
| M2 | Antigravity — MCP | https://antigravity.google/docs/mcp | mcp_config.json, serverUrl, OAuth DCR, Ask mode default |
| M3 | Devin Desktop — MCP | https://docs.devin.ai/desktop/cascade/mcp | stdio/Streamable HTTP/SSE, OAuth, registries |
| M4 | Kiro — MCP configuration | https://kiro.dev/docs/mcp/configuration/ | Workspace/user mcp.json, OAuth DCR |
| M5 | Kiro — MCP governance | https://kiro.dev/docs/enterprise/governance/mcp/ | Admin allow-list |
| M6 | OpenAI — Codex MCP | https://developers.openai.com/codex/mcp | (Phase 1 O1) |

## Community and product experience

| # | Source | URL | Finding |
|---|---|---|---|
| C1 | Cursor forum — "The New Pricing System is Insane" | https://forum.cursor.com/t/the-new-pricing-system-is-insane-a-main-reason-i-ll-switch-platforms/135489 | Pricing frustration |
| C2 | Cursor forum — "Now we have much stricter usage limits" | https://forum.cursor.com/t/now-we-have-much-stricter-usage-limits/152209 | Limits |
| C3 | OpenAI forum — Codex Rate Limits Discussion Thread | https://community.openai.com/t/codex-rate-limits-discussion-thread/1378553 | Plus limit complaints |
| C4 | OpenAI forum — April limits make Codex unusable | https://community.openai.com/t/new-usage-limits-in-april-makes-codex-unusable-for-average-developers/1379568 | Limits |
| C5 | OpenAI forum — Codex limits after GPT-5.6 (Plus) | https://community.openai.com/t/confused-about-codex-limit-usage-after-gpt-5-6-release-plus-plan/1388758 | Limit consumption |
| C6 | Google forum — Antigravity quota 10-day lockout | https://discuss.ai.google.dev/t/google-ai-pro-subscription-antigravity-quota-not-working-as-advertised-10-day-lockout-instead-of-5-hour-reset/118505 | Quota lockouts |
| C7 | Google forum — Why quotas are not resetting | https://discuss.ai.google.dev/t/here-is-why-your-quotas-are-not-resetting/133465 | Weekly limits |
| C8 | Devin docs — Cascade | https://docs.devin.ai/desktop/cascade | Cascade legacy/retired |
| C9 | MemoryLake — Devin Desktop removed Cascade | https://www.memorylake.ai/ko/blogs/devin-desktop-removed-cascade | 3.9.19 release (secondary) |
| C10 | danilchenko.dev — Devin Desktop review | https://www.danilchenko.dev/posts/devin-desktop-review/ | Devin Local comparable experience |
| C11 | InfoQ — Kiro spec-driven agent | https://infoq.com/news/2025/08/aws-kiro-spec-driven-agent | HN users: specs slowed some down |
| C12 | Lovable FAQ — Error loops & wasted credits | https://lovable.dev/faq/ai-agent/errors/wasted-credits-bugs | "Try to fix" free (vendor) |
| C13 | Trustpilot — Lovable reviews | https://uk.trustpilot.com/review/lovable.dev?page=3 | Credit-burn complaints |
| C14 | InfoWorld — Hands on with Antigravity 2 | https://www.infoworld.com/article/4234567/hands-on-with-antigravity-2-no-ide-just-agent-chat.html | Desktop app lacks code editor |
| C15 | awesomeagents — Antigravity 2.0 review | https://awesomeagents.ai/reviews/review-google-antigravity-2/ | "Rocky launch" |
| C16 | Built In — Claude Code vs Codex vs Cursor vs Copilot | https://builtin.com/articles/claude-code-codex-cursor-github-copilot-comparison | Six-month comparison (written) |
| C17 | Morph — Cursor vs Claude Code vs Codex | https://www.morphllm.com/comparisons/cursor-vs-claude-code-vs-codex | IDE vs terminal vs cloud sandbox framing |

## Independent research

| # | Source | URL | Finding |
|---|---|---|---|
| R1 | Veracode — 2025 GenAI code security press release | https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/ | 45% insecure choices |
| R2 | Veracode — Oct 2026 update | https://veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62 | Pass rate 62%; weakest 44–50% vulnerable |
| R3 | METR — Early-2025 experienced OS developer study | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | 19% slower |
| R4 | METR — Feb 2026 uplift update | https://metr.org/blog/2026-02-24-uplift-update/ | Likely faster now; selection effects |
