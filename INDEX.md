# Index: every skill in the pack

Canonical total: **82 skills = 1 router + 81 specialists.**

- **All 82 folders live in this pack** (`skills/`): the router plus 81
  specialists, each with a compact mirror in `compact/`. The 22 formerly
  indexed-only specialists got real folders on 2027-01-02; 4 new domain
  owners were added the same day for startup coverage gaps:
  legal-compliance, tax, 3d-modeling, social-ads.

Companions: [GUIDE.md](GUIDE.md) (chains 1–23), [shared/short-commands.md](shared/short-commands.md)
(`/hi` triggers), [shared/agents-index.md](shared/agents-index.md) (role contracts),
and shared references: kra-kpi-metrics, response-types, output-formats,
reasoning-protocol, fast-cheap-routing, quality-floor, anti-rework (standing
gate), git-workflow, [automation-stack](shared/automation-stack.md) (verified
picks + install order), reels-to-skills-loop (standing per-reel
refinement workflow), [source-of-truth](shared/source-of-truth.md) (evidence hierarchy) (all in `shared/`); [examples/benchmark-examples.md](examples/benchmark-examples.md);
evals: live-eval-rubrics, prompt-injection-tests (in `evals/`).

## How to read this index

- **Lead / support tendency** — `Lead` usually owns the outcome,
  `Support` usually contributes a bounded piece, `Either` does both
  depending on the task. Every task still gets exactly one lead
  (see [GUIDE.md](GUIDE.md)); tendency is a starting guess, not a rule.
- **Chains** — numbers refer to chains 1–23, all defined in
  [GUIDE.md](GUIDE.md) (canonical for sequence/gates/output; this index
  only summarises lead + question).

## Chains at a glance

| # | Chain | Question it answers | Typical lead |
|---|---|---|---|
| 1 | New feature | Should this exist, and what is the smallest useful version? | `feature-strategy` |
| 2 | Production bug | What broke, who is affected, how is the fix proved? | `coding` |
| 3 | Client pilot | Will this customer's team adopt it in real workflow? | `business-analysis` |
| 4 | Marketing launch | Who should care, why now, how will we know it worked? | `marketing` |
| 5 | SEO harvest | What are people already searching for that we can help with? | `seo` |
| 6 | Agent system build | What runs unsupervised, what is gated, how is quality measured? | `agent-orchestration` |
| 7 | Board pitch | What is the claim, the evidence, and the ask? | `business-strategy` |
| 8 | One-person square | How does one person cover build / sell / serve / count? | `one-person-business` |
| 9 | AI feature build | Does the LLM feature work measurably, in budget, failing safely? | `ai-coding` |
| 10 | ML model to production | Does the model beat the baseline honestly and stay true? | `ml-coding` |
| 11 | Research to decision | What is actually true here, and what do we do? | `research` |
| 12 | Growth economics review | Is growth actually profitable at the margin? | `marketing-hardcore` |
| 13 | Startup validation | Do specific users want this enough to keep using / paying? | `startup` |
| 14 | Fundraise prep | Is the story true, fundable, priced with eyes open? | `thinking-ceo` |
| 15 | Finance review | Are cash, books, governance, and forecasts survivable and clean? | `thinking-cfo` |
| 16 | GTM launch | Who do we sell to, through which motion, in what order? | `gtm` |
| 17 | Persona board review | How does this look under distinct professional lenses? | `personas` |
| 18 | Hard problem, best-fit mind | How does this hard thing become easy without becoming false? | `think-like` |
| 19 | Reference-first build | What pattern do people who solved this before use, and does it fit my forces? | `reference` |
| 20 | Frame, pattern, hard truth | Avoid rework, learn what repeats, do not lie about the path? | `templates` |
| 21 | Lazy-smart build, no rework | Build once, in user's style, MVP to production without rewrite? | `lazy-smart` |
| 22 | Reels-to-skills loop | A reel/link arrived; make the pack better? | router + owning skill |
| 23 | Startup operating system | Run the whole company stage by stage? | startup + stage leads |

Chain membership is in GUIDE.md sequences; per-skill chain numbers below are the index view.

## Router and decisions

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact](skills/high-impact/SKILL.md) | Master router: classify task, pick lead/support, state outcome, evidence, gates, kill criteria | Lead (always first) | All |
| [high-impact-grilling](skills/high-impact-grilling/SKILL.md) | Pressure-test a plan with frontier questions before committing | Support (pre-flight) | 1, 3, 4, 6, 7, 9, 11, 13, 14, 16, 17 |
| [high-impact-research](skills/high-impact-research/SKILL.md) | Deep research: primary sources, triangulation, contradictions | Lead | 11 |
| [high-impact-grounding](skills/high-impact-grounding/SKILL.md) | Verify load-bearing claims against evidence before they ship | Support (checker) | 9, 11, 14, 15, 17 |
| [high-impact-antialgorithm](skills/high-impact-antialgorithm/SKILL.md) | Kill the average first idea; replace it from a project-specific detail | Support | 11 |
| [high-impact-breaker](skills/high-impact-breaker/SKILL.md) | Red-team / deal-breaker discipline: pre-mortem, kill criteria, bear case | Support (checker) | 13, 14, 17 |
| [high-impact-auto](skills/high-impact-auto/SKILL.md) | Auto skill-calling: identify problem from raw input, match skill with confidence, dispatch, self-check, reroute | Lead (front door) | 18, all |
| [high-impact-think-like](skills/high-impact-think-like/SKILL.md) | Best-fit archetypal mind (Einstein/Feynman-style, era-updated), hard-yet-easy method, all-possibilities scan | Lead | 11, 18 |
| [high-impact-reference](skills/high-impact-reference/SKILL.md) | Reference-first pattern finding: docs/papers/standards, compare 2–3, adapt not copy, harden idea | Lead | 19, all |
| [high-impact-templates](skills/high-impact-templates/SKILL.md) | Template-first framing: slots/defaults/constraints/example/anti-example, fill-check | Lead | 20, all |
| [high-impact-pattern-recognition](skills/high-impact-pattern-recognition/SKILL.md) | Pattern index: base rates, signal vs noise, ethical ads/mindset reading, diary loop | Lead | 20 |
| [high-impact-hard-truth](skills/high-impact-hard-truth/SKILL.md) | Anti-sycophancy, break wrong decisions, best-path rules, road not taken | Support (checker) | 20, 17 |

## Building software

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact-coding](skills/high-impact-coding/SKILL.md) | Writing/changing code day to day; lead when a change crosses layers (DB to UI), else narrowest specialist | Lead | 2, 8 |
| [high-impact-codebase-refactor](skills/high-impact-codebase-refactor/SKILL.md) | Restructuring existing code without changing behaviour; removing duplication across services | Lead | 2 (when fault is structural) |
| [high-impact-control-flow](skills/high-impact-control-flow/SKILL.md) | Untangling branching, state, and execution paths | Support | 2 |
| [high-impact-backend](skills/high-impact-backend/SKILL.md) | APIs, services, data access, server-side logic (not idempotency/reconciliation under load — backend-scaling) | Lead | 1, 3, 6, 8 |
| [high-impact-backend-scaling](skills/high-impact-backend-scaling/SKILL.md) | Load, pooling, queues, idempotency, capacity, rollback | Lead | 6, 10 |
| [high-impact-system-design](skills/high-impact-system-design/SKILL.md) | Architecture trade-offs and system boundaries | Support | 1 |
| [high-impact-system-design-hardcore](skills/high-impact-system-design-hardcore/SKILL.md) | Capacity, consistency, partitioning, failover, cost per request | Lead | 6, 10 (serving design) |
| [high-impact-quality](skills/high-impact-quality/SKILL.md) | Testing strategy, reviews, release confidence (not agent proof gates — agent-orchestration) | Support (checker) | 1, 2, 3 |
| [high-impact-long-running-sprint](skills/high-impact-long-running-sprint/SKILL.md) | Multi-day work that must survive interruptions | Support | 8 |
| [high-impact-security](skills/high-impact-security/SKILL.md) | Threat thinking, least privilege, secrets, prompt-injection defence | Support; co-lead on exposure | 2, 6, 9 |
| [high-impact-hardcore-coding](skills/high-impact-hardcore-coding/SKILL.md) | Algorithms, complexity, concurrency, profiling, proof by tests | Lead | 2 (hot-path faults) |
| [high-impact-lazy-smart](skills/high-impact-lazy-smart/SKILL.md) | Reuse ladder, components/templates, MVP→prod seams, delete/automate, optimise after proof | Lead | 1, 21 |
| [high-impact-self-hosted-workspace](skills/high-impact-self-hosted-workspace/SKILL.md) | Own-domain email/calendar/drive build-vs-buy, deliverability, exit | Lead | 6 |

## Frontend and experience

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact-frontend](skills/high-impact-frontend/SKILL.md) | Building web interfaces end to end | Lead | 1, 3, 8 |
| [high-impact-frontend-ui](skills/high-impact-frontend-ui/SKILL.md) | Components, layout, visual implementation | Support | 1 |
| [high-impact-frontend-state](skills/high-impact-frontend-state/SKILL.md) | Client state, data flow, synchronisation | Support | 1 |
| [high-impact-frontend-architecture](skills/high-impact-frontend-architecture/SKILL.md) | Frontend structure that stays maintainable | Support | 1 |
| [high-impact-frontend-performance](skills/high-impact-frontend-performance/SKILL.md) | Speed, bundle, rendering performance | Support | 5 |
| [high-impact-ux-design](skills/high-impact-ux-design/SKILL.md) | Flows, usability, interaction design | Support | 1 |
| [high-impact-design-taste](skills/high-impact-design-taste/SKILL.md) | Visual judgement: hierarchy, restraint, polish | Support (checker) | 1, 4, 7, 14, 16 |

## AI systems

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact-agent-orchestration](skills/high-impact-agent-orchestration/SKILL.md) | Multi-agent design, delegation, supervision, proof gates | Lead | 3, 6 |
| [high-impact-rag-evals](skills/high-impact-rag-evals/SKILL.md) | Retrieval quality and evaluation harnesses (gold sets, Recall@k) | Support (checker) | 3, 6, 9 |
| [high-impact-data-science](skills/high-impact-data-science/SKILL.md) | Routine analysis, dashboards, modelling (not experiment validity/power or causal claims — data-science-hardcore) | Lead | 12 (supporting) |
| [high-impact-ai-coding](skills/high-impact-ai-coding/SKILL.md) | LLM features: prompts as code, tools, budgets, guardrails | Lead | 9 |
| [high-impact-ml-coding](skills/high-impact-ml-coding/SKILL.md) | Training pipelines: leakage, baselines, registry, drift | Lead | 10 |
| [high-impact-data-science-hardcore](skills/high-impact-data-science-hardcore/SKILL.md) | Causal inference, experiment power, decision-grade analysis | Support (checker) | 10, 12, 15 |
| [high-impact-prompt-injection](skills/high-impact-prompt-injection/SKILL.md) | Injection defence, authorised red-team, canary tests | Support (checker) | 6, 9 |
| [high-impact-subagent-prompting](skills/high-impact-subagent-prompting/SKILL.md) | Subagent briefs, handoff contracts, checker prompts | Support | 3, 6 |
| [high-impact-live-evals](skills/high-impact-live-evals/SKILL.md) | Live output rubrics, blind judging, drift gates | Support (checker) | 3, 6, 9 |
| [high-impact-unique-algorithm](skills/high-impact-unique-algorithm/SKILL.md) | Diverge from competitor/default mechanism | Support | 1, 4, 16 |
| [high-impact-thinking-language](skills/high-impact-thinking-language/SKILL.md) | New vocabulary/notation for clearer thinking | Support | 1, 11 |
| [high-impact-graph-caching](skills/high-impact-graph-caching/SKILL.md) | Graph cache, dependency invalidation, semantic verify | Support | 6, 9 |
| [high-impact-memory-heads](skills/high-impact-memory-heads/SKILL.md) | Episodic/semantic/procedural memory, forget policies | Lead/Support | 3, 6 |
| [high-impact-user-memory](skills/high-impact-user-memory/SKILL.md) | User style profile, soul, perspective, graph memory with provenance | Lead/Support | 21, all |
| [high-impact-retrieval-architecture](skills/high-impact-retrieval-architecture/SKILL.md) | Corpus/chunking/hybrid/rerank/structure-aware retrieval design | Lead | 9 |
| [high-impact-workflow-automation](skills/high-impact-workflow-automation/SKILL.md) | Deterministic glue, idempotency, approval nodes, safe workflow imports | Lead | 6 |

## Product and business

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact-feature-strategy](skills/high-impact-feature-strategy/SKILL.md) | Deciding which features earn their place | Lead | 1 |
| [high-impact-product-management](skills/high-impact-product-management/SKILL.md) | Roadmaps, prioritisation, delivery | Either | 3, 8 |
| [high-impact-business-analysis](skills/high-impact-business-analysis/SKILL.md) | Requirements, processes, stakeholder needs, workflow mapping | Lead | 3, 8 |
| [high-impact-business-strategy](skills/high-impact-business-strategy/SKILL.md) | Positioning, moats, market-entry choices (not capital allocation or killing a product line — thinking-ceo) | Lead | 7, 14 |
| [high-impact-one-person-business](skills/high-impact-one-person-business/SKILL.md) | Running a leveraged solo operation (the square) | Lead | 8 |
| [high-impact-startup](skills/high-impact-startup/SKILL.md) | Venture-scale startup: users, retention, default alive/dead, fundraising basics | Lead | 13, 14 |
| [high-impact-roles](skills/high-impact-roles/SKILL.md) | All-roles operating system: RACI, DRIs, handoffs, cadence, hiring loops | Support | 8 (solo role-switching) |
| [high-impact-personas](skills/high-impact-personas/SKILL.md) | Structured persona review by role archetypes (see below) | Lead | 13, 14, 17 |
| [high-impact-forward-deployed](skills/high-impact-forward-deployed/SKILL.md) | Embedded client delivery: smallest adopted slice, adoption proof, handover | Lead | 8 |

## Growth, GTM, and money

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact-marketing](skills/high-impact-marketing/SKILL.md) | Campaigns, messaging, positioning in market; funnel-entry diagnosis (signup conversion), publish/spend approval gates (not funnel maths at scale — marketing-hardcore) | Lead | 4, 8, 16 |
| [high-impact-marketing-hardcore](skills/high-impact-marketing-hardcore/SKILL.md) | Funnel maths, CAC/LTV/payback, incrementality, saturation | Lead | 12, 16 |
| [high-impact-seo](skills/high-impact-seo/SKILL.md) | Search visibility built on useful content and Search Console evidence | Lead | 5, 8, 12, 16 |
| [high-impact-distribution](skills/high-impact-distribution/SKILL.md) | Channels, partnerships, repeatable reach, first customers | Either | 4, 5, 8, 12, 13, 16 |
| [high-impact-gtm](skills/high-impact-gtm/SKILL.md) | ICP, positioning, pricing/packaging, motion, launch sequencing | Lead | 16 |
| [high-impact-market-research](skills/high-impact-market-research/SKILL.md) | Bottom-up TAM/SAM/SOM, segmentation, willingness-to-pay tests | Support | 13, 16 |
| [high-impact-sales-system](skills/high-impact-sales-system/SKILL.md) | Ethical sales execution: signal outreach, discovery, pipeline, paid pilots | Lead | 4, 16, 22 |
| [high-impact-financial-analysis](skills/high-impact-financial-analysis/SKILL.md) | Unit economics and investment cases (not runway/board survivability — thinking-cfo; not listed-company valuation — finance-cfa) | Support | 7, 8, 14, 15 |
| [high-impact-accounting](skills/high-impact-accounting/SKILL.md) | Books, journal entries incl. GST advances, reconciliation, financial hygiene | Support | 7, 8, 14, 15 |
| [high-impact-finance-ca](skills/high-impact-finance-ca/SKILL.md) | CA tradition (India): books, GST/TDS concepts, audit evidence, controls | Support | 14, 15 |
| [high-impact-finance-cfa](skills/high-impact-finance-cfa/SKILL.md) | CFA tradition: statement quality, DCF/multiples, portfolio risk, thesis | Support | 14, 15 |
| [high-impact-finance-cs](skills/high-impact-finance-cs/SKILL.md) | CS tradition (India): board/shareholder governance, filings, registers | Support | 14, 15 |
| [high-impact-legal-compliance](skills/high-impact-legal-compliance/SKILL.md) | Contracts prep, entity/IP/employment/privacy issue-spotting, compliance calendar (education/prep, hire-lawyer gates) | Lead | 23 |
| [high-impact-tax](skills/high-impact-tax/SKILL.md) | India-first GST/TDS/income-tax preparation, records, notices (verify current law, hire-CA gates) | Lead | 15, 23 |
| [high-impact-social-ads](skills/high-impact-social-ads/SKILL.md) | Social content ops + paid ads execution, creative diversification, KILL rules, policy/consent | Lead | 4, 16, 23 |

Finance note: `finance-ca`, `finance-cfa`, and `finance-cs` are
discipline lenses, not substitutes for a retained CA, a licensed
adviser, or a practising company secretary where the law requires one.

## Communication and media

| Skill | One-line purpose | Tendency | Chains |
|---|---|---|---|
| [high-impact-writing](skills/high-impact-writing/SKILL.md) | Clear docs, posts, proposals, explanations, short-form edits, client-email craft and send decision; campaign headline/copy leads with marketing, writing supports | Support | 4, 5, 7, 8, 14, 16 |
| [high-impact-video-editing](skills/high-impact-video-editing/SKILL.md) | Edit for retention and clarity: hook, pacing, captions, exports | Lead | 16 (launch assets) |
| [high-impact-3d-modeling](skills/high-impact-3d-modeling/SKILL.md) | Blender modelling/UV/PBR/render, glTF delivery, licence + performance budgets | Lead | 23 |

## C-suite thinking kits

Board-style lenses, not job descriptions. Each kit carries the metrics,
questions, red flags, and weekly rhythm of its seat. Use one kit to
review a decision, or several inside chain 17. Full agent contracts:
[shared/agents-index.md](shared/agents-index.md); metrics:
[shared/kra-kpi-metrics.md](shared/kra-kpi-metrics.md).

| Skill | Seat | One-line purpose | Tendency | Chains |
|---|---|---|---|---|
| [high-impact-thinking-ceo](skills/high-impact-thinking-ceo/SKILL.md) | CEO | Capital allocation, strategy as sacrifice, default-alive arithmetic, hiring bar | Either | 15, 17 |
| [high-impact-thinking-cto](skills/high-impact-thinking-cto/SKILL.md) | CTO | Build vs buy, architecture as options, reliability, AI strategy | Either | 17 |
| [high-impact-thinking-cpo](skills/high-impact-thinking-cpo/SKILL.md) | CPO | Product vision vs roadmap, discovery vs delivery, outcome metrics | Either | 17 |
| [high-impact-thinking-cmo](skills/high-impact-thinking-cmo/SKILL.md) | CMO | Positioning/category, brand vs demand, pipeline contribution | Either | 16, 17 |
| [high-impact-thinking-coo](skills/high-impact-thinking-coo/SKILL.md) | COO | Operating cadence, capacity, bottlenecks, quality systems | Either | 17 |
| [high-impact-thinking-cfo](skills/high-impact-thinking-cfo/SKILL.md) | CFO | Cash truth, runway/burn, unit economics, controls, scenarios | Lead | 15, 17 |
| [high-impact-thinking-chro](skills/high-impact-thinking-chro/SKILL.md) | CHRO | Org design, hiring systems, calibration, comp bands, attrition | Either | 17 |

## Personas (10 archetypes)

From [high-impact-personas](skills/high-impact-personas/SKILL.md); contracts
(inputs/outputs/gates) in [shared/agents-index.md](shared/agents-index.md).
Composite archetypes only — never real people or implied endorsement.
Default panel 2–3, hard maximum 4; personas advise, a named human decides:
accelerator partner, venture partner, product manager, staff engineer,
CFA analyst, chartered accountant (CA), company secretary (CS),
forward-deployed engineer (FDE), growth marketer, sceptical customer.

## Count check

| Group | Skills |
|---|---|
| Router and decisions | 12 |
| Building software | 13 |
| Frontend and experience | 7 |
| AI systems | 16 |
| Product and business | 9 |
| Growth, GTM, and money | 15 |
| Communication and media | 3 |
| C-suite thinking kits | 7 |
| **Total** | **82 (1 router + 81 specialists)** |

All 82 have folders in this pack (56 original v2 + 22 indexed added + 4 new domain owners, 2027-01-02) and compact mirrors.
