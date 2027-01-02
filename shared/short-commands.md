# Short Commands

No long prompt needed. Type `/hi` plus a short trigger and the
object; the router infers defaults, acts directly, and asks only
when a choice would change the result. Approval gates are never
skipped by brevity: merge, publish, spend, client contact, access
and data changes still need an explicit yes.

## Syntax

```text
/hi <command> [object] [constraint]
/hi backend fix double-charge
/hi board fundraise decision
/hi seo-harvest mysite.com
/hi breaker pricing change
/hi ship-check
```

Rules:

- Command first, object second, constraint last. 3–8 words total
  is the target; a sentence also works, the command just leads.
- Defaults assumed: smallest complete path, existing stack and
  conventions, proof required, reversible first, cheapest routing
  tier that holds the quality floor
  ([fast-cheap-routing](fast-cheap-routing.md)).
- Missing object: router uses current context (open file, last
  task, named repo). Missing and uninferable: one short question.
- Unknown command: router sorts it as a normal task and suggests
  the nearest command. No dead ends.
- `!` suffix means urgent/shortest output, not fewer gates:
  `/hi status!` — gates and proof still apply.

## Router and decisions

| Command | Triggers | Direct action |
|---|---|---|
| `/hi sort <task>` | high-impact router | Classify, name lead/support, gates, tier |
| `/hi grill <plan>` | grilling | One round frontier questions, recommended answers |
| `/hi breaker <plan>` | breaker | Pre-mortem, kill criteria, bear case |
| `/hi research <question>` | research | Primary-source evidence, contradictions open |
| `/hi ground <draft>` | grounding | Claim-by-claim verification, cut or label |
| `/hi antialgo <thing>` | antialgorithm | Kill average idea, replace from project truth |
| `/hi board <decision>` | personas + thinking kits | Board review, dissent recorded, owner decides |
| `/hi roles <team/task>` | roles | RACI, decision rights, handoffs, cadence |
| `/hi ship-check` | quality + grounding + breaker | Proof, risks, gates pending, go/no-go |
| `/hi status` | roles/response-types | Status format: done, evidence, blocked, next |
| `/hi kill-check <thing>` | router KILL rule | Customer? outcome? review date? Kill or shrink |
| `/hi auto <anything>` | auto | Identify problem, match skill + confidence, dispatch, self-check |
| `/hi think-like <problem>` | think-like | Best-fit mind, restate simply, thought experiment, hard test |
| `/hi einstein <problem>` | think-like: Einstein-style | Invariant, thought experiment, era-updated physics |
| `/hi feynman <thing>` | think-like: Feynman-style | Explain plainly, find the gap, rebuild rigour |
| `/hi reference <build/decision>` | reference | Current best patterns first: compare 2–3, adapt, cite |
| `/hi patterns <problem>` | reference | Pattern search + anti-pattern/failure check (external patterns; cf. `/hi pattern` = own repeats) |
| `/hi template <deliverable>` | templates | Frame first: slots, defaults, example, anti-example, fill-check |
| `/hi pattern <stream>` | pattern-recognition | Index what repeats in own data: base rate, signature, prediction |
| `/hi hard-truth <decision>` | hard-truth | Steelman, break assumption, price downside, verdict |
| `/hi road-not-taken <decision>` | hard-truth | Paths rejected, opportunity cost, revisit triggers |

## Building

| Command | Triggers | Direct action |
|---|---|---|
| `/hi code <change>` | coding | Smallest complete change, tests prove it |
| `/hi backend <bug/api>` | backend | Trace route→data→side effects, fix invariant |
| `/hi scale <service>` | backend-scaling | Pooling, queues, caps, load evidence |
| `/hi design-sys <system>` | system-design-hardcore | Capacity, consistency, failure modes, design doc |
| `/hi refactor <area>` | codebase-refactor | Behaviour-preserving restructure, proof |
| `/hi flow <logic>` | control-flow | Flatten branching/state, invariant named |
| `/hi hardcode <problem>` | hardcore-coding | Complexity, oracle, profile, property tests |
| `/hi ai <feature>` | ai-coding | Prompts as code, schema, budget, evals |
| `/hi ml <model>` | ml-coding | Baseline, leakage audit, registry, drift plan |
| `/hi rag <corpus>` | rag-evals | Gold set, Recall@k, faithfulness gates |
| `/hi agents <workflow>` | agent-orchestration | Patterns, worktrees, checker≠builder |
| `/hi secure <thing>` | security | Least privilege, vetting, blast radius |
| `/hi inject-test <system>` | prompt-injection | Authorised self-test, canaries, fix layers |
| `/hi brief <task>` | subagent-prompting | Delegation contract, checker, stop rules |
| `/hi eval-live <output>` | live-evals | Blind rubric judging, drift, regression gate |
| `/hi unique <thing>` | unique-algorithm | Map competitor default, diverge mechanism |
| `/hi think-lang <domain>` | thinking-language | New terms/notation, glossary, test |
| `/hi benchmark <output>` | live-evals | Blind compare vs benchmark, pass/reject |
| `/hi cache-graph <system>` | graph-caching | Dependency invalidation, semantic cache verify |
| `/hi memory <agent>` | memory-heads | Heads, write/read/forget, provenance |
| `/hi lazy <thing>` | lazy-smart | Reuse ladder: delete/reuse/configure/extract before building |
| `/hi reuse <thing>` | lazy-smart | Search catalogue/codebase, componentise the repeat |
| `/hi mvp-prod <product>` | lazy-smart | MVP seams: schema, config, auth, observability, upgrade path |
| `/hi style-memory <user/task>` | user-memory | Load soul/style/profile, apply, confirm unknowns |
| `/hi quality <change>` | quality | Test strategy, regression proof, release check |
| `/hi sprint <goal>` | long-running-sprint | Checkpoints, todos, survive interruptions |

## Frontend and media

| Command | Triggers | Direct action |
|---|---|---|
| `/hi frontend <page>` | frontend | Build end to end, state + API wired |
| `/hi ui <component>` | frontend-ui | Layout, accessibility, polish |
| `/hi state <bug>` | frontend-state | Fetching, caching, stale data fix |
| `/hi fe-arch <choice>` | frontend-architecture | Rendering mode, boundaries, trade-offs |
| `/hi perf <page>` | frontend-performance | Measure first, fix bottleneck, re-measure |
| `/hi ux <flow>` | ux-design | Journey, prototype, usability risks |
| `/hi taste <design>` | design-taste | Hierarchy, restraint, screenshot critique |
| `/hi video <clip>` | video-editing | Hook, retention cut, captions, exports |

## Product, business, growth

| Command | Triggers | Direct action |
|---|---|---|
| `/hi feature? <idea>` | feature-strategy | Build or not, smallest version, non-goals |
| `/hi prd <feature>` | product-management | PRD, milestones, scope, launch |
| `/hi reqs <notes>` | business-analysis | FRD, process map, role matrix, UAT |
| `/hi strategy <market>` | business-strategy | Positioning, moat, why now |
| `/hi startup <idea>` | startup | Talk-to-users plan, MVP, default alive |
| `/hi solo <offer>` | one-person-business | File-first square, pricing, rules loop |
| `/hi market <segment>` | market-research | Bottom-up TAM/SAM/SOM, WTP evidence |
| `/hi gtm <product>` | gtm | ICP, motion, pricing/packaging, pipeline |
| `/hi marketing <campaign>` | marketing | Message, channel, proof, measure |
| `/hi growth-maths <funnel>` | marketing-hardcore | CAC/LTV/payback, saturation, holdout |
| `/hi seo-harvest <site>` | seo | Question queries, CTR vs position, answer pages |
| `/hi customers <n>` | distribution | First-customers order, consent-safe outreach |
| `/hi sales <pipeline>` | sales-system | Signal outreach, discovery, pipeline, paid pilot |
| `/hi fde <client>` | forward-deployed | Smallest adopted slice, adoption proof, handover |
| `/hi retrieval <corpus>` | retrieval-architecture | Chunking, hybrid, rerank, structure-aware design |
| `/hi workflow <process>` | workflow-automation | Glue vs judgement, idempotency, approval nodes |
| `/hi self-host <service>` | self-hosted-workspace | Build-vs-buy, deliverability, backup/exit test |
| `/hi write <thing>` | writing | Final copy, one true thing, ready to send |

## Money and data

| Command | Triggers | Direct action |
|---|---|---|
| `/hi numbers <case>` | financial-analysis | Unit economics, forecast, assumptions labelled |
| `/hi books <entry>` | accounting | Journals, reconciliation, hygiene |
| `/hi legal <matter>` | legal-compliance | Issue-spot, term table, hire-lawyer gate |
| `/hi tax <matter>` | tax | GST/TDS/IT prep, verify current law, hire-CA gate |
| `/hi social <campaign>` | social-ads | Content/ads execution, KILL rules, spend gate |
| `/hi 3d <asset>` | 3d-modeling | Blender→glTF, render-inspect-fix, licence check |
| `/hi cfa <company>` | finance-cfa | Statement analysis, valuation, thesis, downside |
| `/hi ca <question>` | finance-ca | Ind AS/GST/TDS/audit concepts, verify law |
| `/hi cs <matter>` | finance-cs | Board, filings, registers, governance |
| `/hi data <question>` | data-science | Analysis with uncertainty stated |
| `/hi causal <claim>` | data-science-hardcore | Identification, power, decision-grade verdict |

Finance commands return education/analysis, never advice; filings
and opinions go to qualified professionals.

## Personas and C-suite seats

| Command | Triggers | Direct action |
|---|---|---|
| `/hi yc <pitch>` | personas: accelerator lens | User love, growth, default alive challenge |
| `/hi vc <pitch>` | personas: venture lens | Market, moat, why now, unit economics |
| `/hi gpm <product>` | personas: Google-style PM | User metrics, scale, experiment design |
| `/hi staff <design>` | personas: staff engineer | Reliability, complexity budget, failure modes |
| `/hi fde-lens <pilot>` | personas: FDE | Adoption in real workflow, friction hunt |
| `/hi customer <offer>` | personas: sceptical customer | Why switch, why pay, why now — or walk |
| `/hi ceo <decision>` | thinking-ceo | Capital allocation, sacrifice, kill/pivot |
| `/hi cto <decision>` | thinking-cto | Build/buy, debt interest, error budgets |
| `/hi cmo <decision>` | thinking-cmo | Category, brand vs demand, pipeline |
| `/hi coo <operation>` | thinking-coo | Bottleneck, cadence, capacity, quality |
| `/hi cfo <numbers>` | thinking-cfo | Cash, runway, margin, scenario triggers |
| `/hi cpo <roadmap>` | thinking-cpo | Outcomes over output, discovery, say no |
| `/hi chro <team>` | thinking-chro | Org design, hiring bar, calibration |

Personas are archetypes; never impersonate a real named person.

## Chains

| Command | Chain (GUIDE) | Direct action |
|---|---|---|
| `/hi launch <product>` | GTM launch (16) | ICP→motion→assets→customers→measure |
| `/hi validate <idea>` | Startup validation (13) | Users→MVP→market→breaker→pivot date |
| `/hi fundraise` | Fundraise prep (14) | Story, numbers, persona challenge, grounding |
| `/hi finance-review` | Finance review (15) | CFO→CA→CS→breaker, reconciled |
| `/hi pilot <client>` | Client pilot (3) | Workflow map, adoption, proof on their cases |
| `/hi bug <symptom>` | Production bug (2) | Reproduce→trace→regression→deploy gate |
| `/hi agent-build <task>` | Agent system build (6) | Boundaries, gates, evals, least privilege |
| `/hi square` | One-person square (8) | Weekly build/sell/serve/count review |

## Examples (3–8 words)

```text
/hi grill pricing change        /hi board raise or bootstrap
/hi seo-harvest theory903.dev   /hi cfo runway check
/hi customers 20 pilots         /hi ship-check
/hi status!                     /hi kill-check newsletter
/hi auto client angry, churn risk, fix?
/hi lazy rebuild auth again     /hi style-memory write like me
```

Every command ends in the output contract: answer first, proof,
risks/not-run, next action — see
[response-types](response-types.md).
