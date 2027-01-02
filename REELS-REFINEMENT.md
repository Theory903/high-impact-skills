# Reels refinement map

All 41 reels Abhi shared (30 Dec 2026–1 Jan 2027) cross-checked against
the v2 pack on 2027-01-02. Item 42 (shared 2027-01-02, build systems not
companies) noted at the end. Original wording; no creator text copied;
creator claims stay labelled unproven.

## Mapping: item → skill refined → change

| # | Reel theme | Skill(s) refined | Change made |
|---|---|---|---|
| 1 | GTM vs outreach agency | gtm, distribution | GTM system vs message volume; copy iterates on recorded "no" reasons; signal + per-person channel |
| 2 | Code-rendered video (raea) | video-editing | Versioning only after one proven message; inspect installers; licence check via security vetting |
| 3 | Story audit / winners vs losers | marketing-hardcore | Compare winners vs losers in writing before scaling |
| 4 | Anti-AI-slop design skills | design-taste | Restraint stack: one taste skill + DESIGN.md + screenshot-critique |
| 5 | 137 agents run company | agent-orchestration, router | Agent count ≠ capability; gates/logbooks required; claim labelled |
| 6 | 3 people, 9 AI departments | agent-orchestration | Permanent publishing/spending gates; department memory + logbook; one department to start |
| 7 | Daily local lead-gen | distribution | Signal-based lead prep, human sends one by one, consent |
| 8 | TinyASR offline ASR | ai-coding | Benchmark local models on own Hinglish data before adopting claims |
| 9 | 0toAI roadmap | ai-coding, rag-evals | Evals/safety as production skill (already covered; reinforced) |
| 10 | Faceless course maths | marketing-hardcore, grounding | Income maths without distribution = labelled claim, not forecast |
| 11 | Prompt Pyramid | ai-coding | Outcome→research→interview→examples→constraints→verification |
| 12 | Creative diversification | marketing-hardcore | Audience × angle cells, not wording variants |
| 13 | Customers first | startup, router, auto | Customers-before-building gate; no-customer builds route to startup/grilling |
| 14 | Moat tiers | startup | S/A/B/F moat filter; generic software F-tier |
| 15 | 50 skills to install | router | Install-count anti-pattern; pick by job, one at a time |
| 16 | Startup credits/grants | startup | Credits-as-runway check; expiry/eligibility; credits don't choose architecture |
| 17 | Three essays: feedback loops | agent-orchestration | Manage by correction speed; repeated-game/logbook discipline |
| 18 | SEO/AEO/GEO terms | seo | Being cited is position one; acronyms collapse to crawlable structured facts |
| 19 | Least-privilege agents | security | Monitor/reverse/explain power rule; own identity, gateway, scoped read/write |
| 20 | Top-10 Claude repos | research, security, video-editing | Verify repo identity; star counts are claims; high-privilege scoping |
| 21 | 8 Muse tools | security, research | Skill vetting checklist; overlap/one-at-a-time rule |
| 22 | 4,343 n8n workflows | security | Imported workflows: strip keys, verify targets, unknown MCP = stop |
| 23 | SEO team personas | seo | Analyst before writer; approval gates between steps |
| 24 | GST Portal payments | backend-scaling | Browser ≠ transaction; state machine, idempotency, reconciliation |
| 25 | 19 taste repos | design-taste | Restraint stack; extra taste repos refused |
| 26 | Antialgorithm | design-taste (cross-ref) | Justified-different; already a skill, linked |
| 27 | 68 startups by assets | startup, memory-heads | Pick by starting assets; company-brain gates |
| 28 | STAIR structure-aware RAG | rag-evals | Structure-aware retrieval eval; heading-aware cheap approximation; egress review |
| 29 | Self-hosted email | security | Self-hosting moves trust; deliverability; throwaway subdomain test |
| 30 | 7 video repos | video-editing | Toolbox not studio; verify names; cheapest pair first |
| 31 | Thiel/chess/second | distribution, roles | Control the centre; gambit buys position; named second/checker |
| 32 | First 100 customers | distribution | B2B subset first; paid pilot metrics upfront; funnels not benchmarks |
| 33 | Jan Koum principle | startup | One deciding principle; survivorship warning |
| 34 | 53 marketing skills / KILL | marketing-hardcore | Mechanical ad KILL rule; spend caps, approval gates |
| 35 | Forward Deployed Engineers | personas | FDE lens: adoption over demo; embedded-shipped-adopted proof |
| 36 | Motion-graphics skill (DM-gated) | research, video-editing | Lead-magnet rule: find public source; defer install till real job |
| 37 | 8 security layers | security | Defence-in-depth layer list |
| 38 | Search Console regex | seo | Question-query harvest method with position/CTR filters |
| 39 | 7 AI sales employees | distribution, security | Unnamed pitch refused; scraping/consent risks (eval 196) |
| 40 | One-person business agents | one-person-business | Recurring file, blind test, edits→rules, price on speed |
| 41 | Spool orchestrator | agent-orchestration | Proof before merge (fail→pass), human inbox, allowance routing within caps |
| 42 | Build systems not companies (2027-01-02) | one-person-business, templates | Documentation-before-automation already in templates/one-person rules; no new change, template prices = don't-buy claim |

## Gaps found and filled
Ad KILL rule, creative diversification, question-query harvest, logbooks,
lead-magnet handling, install-count anti-pattern, customers gate in
router/auto, structure-aware retrieval, payment state machine,
self-host trust, FDE lens, moat/asset/principle filters, credits check.

## Contradictions resolved
- "Install everything" reels (15, 20, 25) vs restraint lessons (4, 26):
  pack sides with restraint; router now states it.
- "Agents run it all" (5, 6, 39) vs gates (6, 19, 23): autonomy earned
  gate by gate; publishing/spending/sending stay human-gated.
- Cheap versioning (2, 30) vs diversification (12): proven message first,
  then version.

## No-change items and why
None wholly unchanged; items 9 and 42 reinforced existing rules without
new text beyond cross-reference, because coverage was already strong.

## Validation
20 skills + compact versions updated; routing evals 185–196 added;
CHANGELOG entry added; counts unchanged (73 canonical, 51 v2 folders).
Ready to push to `v2-powerhouse` branch (not pushed in this task).


## Standing workflow (2027-01-02)
Abhi's standing instruction: every reel he shares improves these
skills. Documented loop: [shared/reels-to-skills-loop.md](shared/reels-to-skills-loop.md)
(note → extract rule → map to skill → refine skill+compact → eval case
→ changelog → validate → push branch → sync installed skills → report).

## Missing skills created (2027-01-02)
self-hosted-workspace (29), retrieval-architecture (28), forward-deployed (35), workflow-automation (n8n/departments), sales-system (39/32). Not duplicated: video-studio, GTM, first-100, security layers, Search Console harvest, company brain — already owned, see CHANGELOG.
