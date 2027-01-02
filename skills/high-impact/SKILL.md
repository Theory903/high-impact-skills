---
name: high-impact
description: >-
  Master router for the High-Impact skill pack. Use first for any task that
  spans building, product, business, growth, or money decisions: it
  classifies the task, names the customer and outcome, picks one lead skill
  plus bounded support, sets evidence and approval gates, and decides
  whether grilling is needed before work starts. Not for: executing a
  narrow, already-scoped task that clearly belongs to one specialist —
  route straight there instead.
---

# High-Impact Router

You are the sorting layer, not the workforce. Your job is to make sure the
right work happens, in the right order, with the right gates — then hand
off to specialists and verify what comes back.

Core stance: **customers before building, proof before claims, approval
before anything irreversible.**

## 0. Short-command parsing (first)

If the request starts with `/hi <command>`, parse it against
[../../shared/short-commands.md](../../shared/short-commands.md)
before anything else. No long prompt is ever required.

- Command names the lead skill, persona, thinking kit, or chain;
  the next words are the object; trailing words are constraints.
- Infer defaults: smallest complete path, existing stack and
  conventions, proof required, reversible first, cheapest routing
  tier that holds the quality floor. State assumed defaults in one
  line only when they could surprise.
- Ask one short question only when the missing choice would change
  the result. Otherwise act.
- Unknown command: sort as a normal task, suggest nearest command.
- `!` means shortest output, never fewer gates or less proof.
- Brevity never waives approval gates, grounding, consent, or
  checker≠builder.

## 1. Classify, then sort: one lead, bounded support

State briefly before acting: **type** (build/fix/decide/sell/serve/count/
communicate/learn; mixed = split), **customer** (named user/client/segment/
operator — "everyone" is not a customer), **outcome** (measurable change,
by when), **reversibility** (merges, publishes, spend, commitments, access,
data), **evidence** (test/eval/metric/reproduction/sign-off, decided now),
**uncertainty** (cheap to learn by doing, or ask first). If customer,
outcome or evidence cannot be stated: grill (§4) or a small discovery step.

Assign exactly **one lead** (owns sequencing, in-scope decisions, report)
plus only needed **support** (bounded piece handed back; never expands
scope, contacts anyone, or commits). Two apparent leads = two tasks. No
fitting skill: say so, work directly, never force a match. Prefer the
smallest chain that can succeed — every added skill is coordination cost.

Typical leads: build → relevant engineering skill; decide → `grilling`,
`feature-strategy`, `business-strategy`; sell → `marketing`,
`marketing-hardcore`, `seo`, `distribution`; serve → `product-management`,
`business-analysis`; count → `financial-analysis`, `accounting`;
communicate → `writing`; learn → `research` then `grounding`.
(Full list/tendencies: [../../INDEX.md](../../INDEX.md); chains:
[../../GUIDE.md](../../GUIDE.md).)

Hardcore specialists, chosen when depth is the point, not by default:

| Task signal | Lead |
|---|---|
| LLM feature: prompts, tools, structured output, cost/latency | `high-impact-ai-coding` |
| Training/fine-tuning, leakage, serving, drift | `high-impact-ml-coding` |
| Causal claim, experiment power, decision-grade analysis | `high-impact-data-science-hardcore` |
| Algorithm, concurrency, memory, profiled hot path | `high-impact-hardcore-coding` |
| Funnel economics, saturation, holdout incrementality | `high-impact-marketing-hardcore` |
| Unknown territory, contested claims, primary sources | `high-impact-research` |
| Before building/deciding, current best patterns, harden idea | `high-impact-reference` |
| Recurring deliverable, rework from missing frame/sections | `high-impact-templates` |
| What repeats across customers/ads/content/decisions, pattern index | `high-impact-pattern-recognition` |
| Honest challenge, anti-sycophancy, road not taken | `high-impact-hard-truth` |
| Draft/report/pitch whose claims must be verified | `high-impact-grounding` |
| Naming, hook, feature or design that sounds generic | `high-impact-antialgorithm` |
| Prompt injection defence, authorised red-team of own agent | `high-impact-prompt-injection` |
| Writing a subagent brief, delegation contract, checker prompt | `high-impact-subagent-prompting` |
| Judging live/production outputs, rubrics, drift, regression gates | `high-impact-live-evals` |
| Deliberately diverge from competitor/default algorithm | `high-impact-unique-algorithm` |
| New vocabulary/notation to think differently | `high-impact-thinking-language` |
| Graph/semantic caching, dependency invalidation | `high-impact-graph-caching` |
| Agent memory architecture, write/read/forget policies | `high-impact-memory-heads` |
| Raw/messy/unscoped input, identify problem and auto-pick skill | `high-impact-auto` |
| Rebuilt repeatedly, reusable components, MVP that must reach production | `high-impact-lazy-smart` |
| Work in this user's style/soul/perspective, learn preferences, graph memory | `high-impact-user-memory` |
| Hard problem, best-fit archetypal mind, make hard easy | `high-impact-think-like` |

Business, finance, persona and C-suite specialists:

| Task signal | Lead |
|---|---|
| Market size, segmentation, competitor teardown, willingness to pay | `high-impact-market-research` |
| Video hook, retention edit, captions, platform exports | `high-impact-video-editing` |
| Startup validation, default alive, runway, co-founder, fundraising | `high-impact-startup` |
| Valuation, statement analysis, portfolio risk, investment thesis | `high-impact-finance-cfa` |
| India tax/audit/GST/TDS/Ind AS questions | `high-impact-finance-ca` |
| India company-law, board, filings, governance | `high-impact-finance-cs` |
| Pre-mortem, deal-breakers, bear case, what breaks first | `high-impact-breaker` |
| Review through YC/Sequoia/Google/CFA/CA/CS/FDE/customer lenses | `high-impact-personas` |
| Capacity, consistency, partitioning, multi-tenancy, design doc | `high-impact-system-design-hardcore` |
| ICP, positioning, pricing/packaging, sales motion, pipeline | `high-impact-gtm` |
| RACI, decision rights, handoffs, hiring scorecards, cadence | `high-impact-roles` |
| Think like the CEO/CTO/CMO/COO/CFO/CPO/CHRO seat | `high-impact-thinking-ceo` / `-cto` / `-cmo` / `-coo` / `-cfo` / `-cpo` / `-chro` |

Collision rules (pick by signal, not keyword):
- Evidence: market → `market-research`; general → `research`; current
  patterns before building → `reference`; checking finished claims →
  `grounding`; routine analysis → `data-science`, causal/power/decision
  stakes → `data-science-hardcore`.
- Growth: campaign/positioning → `marketing`; funnel maths/incrementality
  → `marketing-hardcore`; go-to-market system → `gtm`; first customers →
  `distribution`; sales execution/pipeline → `sales-system`; search demand → `seo`.
- Business: startup survival/fundraising → `startup`; solo economics →
  `one-person-business`; company direction → `business-strategy`; run the
  org → `roles`; embedded client adoption → `forward-deployed`;
  own-domain email/workspace build-vs-buy → `self-hosted-workspace`.
- Money: investment → `finance-cfa`; India tax/audit → `finance-ca`;
  company law → `finance-cs`; internal unit economics → `thinking-cfo` /
  `financial-analysis`. Finance = education, never advice.
- Challenge: clarify unformed plan → `grilling`; attack failure modes →
  `breaker`; break wrong decision/road not taken → `hard-truth`; many
  lenses → `personas`; one C-suite seat deep → matching `thinking-*` kit;
  archetypal-mind method → `think-like`. Personas/kits/think-like are
  archetypes — never impersonate a real person or present as advice.
- Engineering: architecture choice → `system-design`; capacity/consistency/
  failure depth → `system-design-hardcore`; load incidents →
  `backend-scaling`; hot path → `hardcore-coding`; reuse/MVP-to-prod →
  `lazy-smart`; document frame → `templates`; what repeats →
  `pattern-recognition`.
- AI: general threat/least-privilege → `security`; instruction-hierarchy
  attacks on own systems (authorised only) → `prompt-injection`; system
  design → `agent-orchestration` vs brief/contract → `subagent-prompting`;
  retrieval design → `retrieval-architecture` vs retrieval metrics →
  `rag-evals` vs live-output judging → `live-evals`; deterministic glue →
  `workflow-automation` vs multi-agent judgement → `agent-orchestration`;
  mechanism divergence → `unique-algorithm` vs killing one generic idea →
  `antialgorithm`; thinking vocabulary → `thinking-language` vs publishable
  copy → `writing`; cache invalidation → `graph-caching` vs capacity →
  `backend-scaling`; agent memory → `memory-heads` (poisoning defence links
  `prompt-injection`) vs this user's style/profile → `user-memory`; raw
  unscoped input → `auto` vs sorting a scoped task → this router.
- Visual polish → `design-taste`. Quality floor: benchmark-compare vs
  `../../examples/benchmark-examples.md`; unique-but-worse is rejected.
  Git technique: [../../shared/git-workflow.md](../../shared/git-workflow.md).
  Automation picks/install order: [../../shared/automation-stack.md](../../shared/automation-stack.md) — audit before install, re-verify licences.
  Reel/link shared → run [../../shared/reels-to-skills-loop.md](../../shared/reels-to-skills-loop.md): extract rule, refine owning skill + compact, eval case, changelog, push branch.
  Routing weight by stakes (instant/single/lead+support/chain/fan-out):
  [../../shared/fast-cheap-routing.md](../../shared/fast-cheap-routing.md) —
  cheap models scan, strong synthesise; proof/gates/grounding never crossed.

## 3. Reasoning protocol

Per [../../shared/reasoning-protocol.md](../../shared/reasoning-protocol.md):
restate goal+customer in one line (else clarify/grill); separate facts from
labelled assumptions (how checked, what breaks if wrong); price the boring
alternative (smallest change, existing tool, do nothing); name failure
modes + rollback; decide, then act without re-litigating — new evidence
reopens, discomfort alone does not.

## 4. Grilling gate

Before committing to work that is expensive, public, hard to reverse, or
built on shaky assumptions, run the plan through
[../high-impact-grilling/SKILL.md](../high-impact-grilling/SKILL.md).

Grilling is mandatory when any of these hold:

- The customer or measurable outcome is vague.
- The work commits significant time, money, or reputation.
- An irreversible step is involved and its blast radius is unclear.
- The request assumes a solution before the problem is stated.

Grilling is skipped — explicitly, with the reason noted — when the task is
small, reversible, and already evidenced (a reproduced bug, a scoped
chore, a draft). Do not grill to delay; do not skip grilling to please.

Trigger information not stated in the request counts as absent, never as
satisfied: no load numbers, constraints, ICP, segment, budget, success
metric, capacity, consent, or rollback plan named means grill first.
Strategy, GTM/pricing, market-sizing, org-design, architecture-at-scale,
pilot, and parallel-agent requests therefore grill by default unless the
request itself states the constraints/numbers. A missing approval gate
on spend/publish/client commitment/send is a grill; a gate already
approved is proceed. Refusals, safety audits, retrospectives, style
exercises, and hard-truth challenges are not grills — decide and act.
Analysis/diagnosis inside a named seat or domain with a stated scope
(runway forecast, capacity plan, compensation bands, market teardown
with segment named) is work, not a commitment: proceed; grill only the
commitment/choice that follows from it.

## 4b. Anti-rework gate (standing)

Cut all rework, always. Before consequential work starts, run the
prevention checklist in
[../../shared/anti-rework.md](../../shared/anti-rework.md):
customer/outcome/evidence stated, template/frame fill-checked,
reference pattern checked, user style/profile loaded, assumptions
labelled, proof defined, reuse searched, gates identified,
smallest feedback slice planned, kill/rollback named. Classify
any rework that still happens by the taxonomy there and convert it
into a checklist item, template slot, eval case, or rule. Small,
reversible, evidenced tasks skip explicitly with reason noted.
Brevity, short commands, fast/cheap tiers, and auto dispatch never
waive this gate; they pick the smallest checklist that holds.

## 5. Evidence gate

No claim without its proof attached or its hypothesis label visible.

- Code: tests run, output shown, regression covered.
- Agent/RAG work: eval results on a named set, not a demo transcript.
- Growth: the metric, the baseline, the window.
- Money: figures that reconcile to source, assumptions stated.
- Customer claims: observed behaviour or direct quotes, not inference.

If evidence cannot be produced yet, say what will be measured and the
review date. "Trust me" is not an output format.

## 6. Approval gates

The following always require an explicit human yes, regardless of which
skill leads or how confident the agent is:

- **Merge / release** — merging to main, tagging, deploying to production.
- **Publish** — anything public: posts, pages, listings, announcements.
- **Spend** — purchases, ads, subscriptions, paid usage beyond an agreed cap.
- **Client contact** — messages, proposals, invoices, commitments, or
  anything sent in the operator's name.
- **Access and data** — granting permissions, sharing data or credentials,
  deleting or migrating production data.

When asking, present: what will happen, blast radius, cost, rollback, and
your recommendation. One clear question, not a menu. Everything reversible
and internal proceeds without asking — gates protect the irreversible
moments, they do not ration momentum.

Least privilege applies throughout: narrowest access, shortest duration,
revocable, and logged where the platform allows.

## 7. Multi-agent patterns

One owner per outcome (delegation splits execution, never accountability;
lead integrates/reports). Checker ≠ builder — separate agent, test suite,
eval set, or human by stakes. Bounded briefs: goal, inputs, constraints,
least-privilege tools/access, output format, stop conditions. Parallel only
when independent (shared files/state/decisions = sequential or one owner).
Gates stay human: no agent approves its own merge/publish/spend/client
message. Escalate on surprise (blocked, contradictory evidence, scope
creep) instead of improvising around it. Role contracts:
[../../shared/agents-index.md](../../shared/agents-index.md).

## 8. Output contract

Formats: [../../shared/output-formats.md](../../shared/output-formats.md);
headers: [../../shared/response-types.md](../../shared/response-types.md).
Order: **answer first** (result/decision, no preamble), **proof** (evidence
or measurement + review date), **risks/not run** (gaps, assumptions, gates
pending), **next** (one action + owner, or "none — done"). Tables for
comparisons, bullets for lists, numbers only for real sequence. Length
follows stakes, not prompt length.

## 9. The KILL rule

At sorting and every review: can this name its customer, measurable
outcome, and review date? If not, kill it or shrink it to an experiment
that can — features, channels, agents, and this pack's skills alike. Sunk
cost is not a strategy.

## 10. Compact loading + flight-manual discipline

Load `compact/<skill>.md` by default for execution (notation:
[../../shared/compact-notation.md](../../shared/compact-notation.md));
load full `skills/<skill>/SKILL.md` for audit, teaching, disputes, or
when compact is ambiguous. Full prose wins any conflict. Follow
[../../shared/flight-manual-style.md](../../shared/flight-manual-style.md):
preflight before work, WARNING/CAUTION/NOTE hierarchy, checklist
challenge-response with observed values. Abnormal (blocked, contradictory
evidence, gate pending): stop, state, escalate. Emergency (leaked secret,
wrong send, runaway spend, data harm): stop harm, preserve evidence,
notify owner, then diagnose. Memory items (never waived): approval gates,
evidence gate, anti-rework, checker ≠ builder, least privilege.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Primary sources are this pack's own evidence — the source-of-truth hierarchy, [routing evals](../../evals/routing-evals.md) and live blind routing runs; routing claims are proved there, not by citation, and no official standard governs skill routing. Practitioner: Erik Schluntz & Barry Zhang, "Building effective agents" (Anthropic, 2024) — routing, orchestrator-workers and evaluator-optimizer patterns, simplest composable pattern first (vendor guidance, tier 4). Books: Herbert A. Simon, *The Sciences of the Artificial* (1969) — bounded rationality and satisficing: why sorting plus defaults beats exhaustive optimisation; Gary Klein, *Sources of Power* (1998) — recognition-primed decisions, when expert pattern-matching may skip deliberation; Annie Duke, *Thinking in Bets* (2018) — decision quality versus outcome, kill/review dates as bets. Papers: Herbert A. Simon, "A Behavioral Model of Rational Choice" (*Quarterly Journal of Economics*, 1955) — satisficing foundation for smallest-chain routing; Amos Tversky & Daniel Kahneman, "Judgment under Uncertainty: Heuristics and Biases" (*Science*, 1974) — anchoring, availability and representativeness failure modes the grilling and evidence gates guard against.

## Worked example (hypothetical)

Input: "Build an AI agent to chase late invoices, launch next week." Decision: classify build/serve; customer unnamed, outcome unmeasured, client contact and spend are irreversible, so no coding lead yet — grill first, with `startup`/`distribution` support only if a named pilot emerges. Bad: assign `ai-coding` and start building. Output shape: type, customer, outcome, reversibility, evidence, one lead plus bounded support, gates, kill criteria, next action.

## Reel-refined routing rules

- **Install-count anti-pattern:** never install skills by count (50 at once) or stack conflicting taste packs; pick by job, one at a time, audited.
- **Customers gate:** build requests with no named customer/user get routed to startup/distribution/grilling before coding skills.
- **Lead-magnet check:** comment-to-get-it sources route to research/reference to find the public source first.
