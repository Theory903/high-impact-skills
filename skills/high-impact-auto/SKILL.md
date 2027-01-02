---
name: high-impact-auto
description: >-
  Use when input is raw, messy, or unscoped — a dump, rant, screenshot
  description, half-sentence, or mixed request — and the agent must
  automatically identify the real problem, extract signals, match the
  best skill with stated confidence, auto-select lead plus bounded
  support, auto-assemble a chain when needed, choose the fast/cheap
  tier, decide grill versus proceed, fall back cleanly when no skill fits
  (an explicit 'no skill fits' request routes here, not to no-skill), self-check after execution and reroute if the wrong skill
  fired, and log the routing decision for evals. Not for a task the
  user already scoped to a named skill, use that skill directly; not
  for executing the work itself, the matched lead skill does that.
---

# High-Impact Auto

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Master router ([high-impact](../high-impact/SKILL.md)) sorts scoped tasks; this is the front door for unscoped ones — it identifies, matches, dispatches and checks, never does the specialist work, and never grades its own routing without the self-check below.

## First decision

Decide whether the input contains a task at all. Raw input is often venting, thinking aloud, a forwarded artefact, or three tasks in one breath. Extract before acting: if no outcome can be named even after signal extraction, ask one short question or route to grilling — do not invent a task to look busy.

## 1. Problem identification from raw input

1. **Strip the packaging.** Remove greetings, urgency theatre, formatting noise, and pasted boilerplate. Keep facts, numbers, names, deadlines, and emotional signals — frustration usually marks where the real problem sits.
2. **Find the verb.** What change is being asked for: build, fix, decide, sell, serve, count, communicate, learn? No verb, no task yet.
3. **Find the pain under the request.** A proposed solution ("add a dashboard") often hides the problem ("nobody trusts the numbers"). Restate both: stated request and suspected real problem. Route on the real problem, deliver against the stated one, flag the gap.
4. **Split mixed input.** Multiple outcomes means multiple tasks. List them, order by dependency and irreversibility, route each separately. Never let one lead skill swallow three jobs.
5. **Name customer, outcome, evidence.** Who it is for, what measurably changes, how completion is proved. Missing customer or outcome is a grill trigger, not a guessing licence.

## 2. Signal extraction

Pull routing signals explicitly, so the match is auditable:

| Signal | Extract | Routes toward |
|---|---|---|
| Domain nouns | API, funnel, invoice, reel, contract, dataset | The specialist owning that artefact |
| Failure words | broken, double-charged, churn, stale, leaked | Fix/debug skills, breaker, security |
| Decision words | should we, which, worth it, hire, raise | Grilling, feature-strategy, thinking kits |
| Money words | price, CAC, runway, tax, valuation | Marketing-hardcore, finance skills, thinking-cfo |
| People words | team, client, users, board, hire | Roles, personas, distribution, startup |
| Evidence state | numbers present, screenshots, logs, or pure opinion | Grounding/research when claims outrun proof |
| Stakes markers | production, client-facing, publish, spend, delete | Approval gates, checker, higher tier |
| Time markers | today, launch date, deadline, sprint | Tier choice, long-running-sprint, KILL rule |

Weak signals lower confidence, converging signals raise it; state in one line which drove the match.

## 3. Skill matching with confidence

Score the top candidates against the signals and state confidence honestly — confidence is a routing claim, not a vibe:

- **High (act):** one skill owns the artefact, verb, and outcome; collisions resolved by the router's collision rules. Dispatch without asking; name lead and support in one line.
- **Medium (act, flag):** two skills plausibly lead, but the cost of being wrong is low and reversible. Pick the narrower one, state the runner-up and the reroute trigger, proceed.
- **Low (ask or grill):** the choice changes the outcome, money, or irreversibility, or customer/outcome is missing. One short question with recommended answer, or grilling if the frontier is wide. Never silently coin-flip a consequential route.

Drop confidence when input is second-hand, needed numbers are absent, or the request contradicts itself; log inflated confidence when caught.

## 4. Lead + support auto-selection

- Exactly one lead owns outcome, sequencing, and final report.
- Support only where a boundary is genuinely crossed: evidence (research/grounding), challenge (breaker/grilling), proof (quality/live-evals), money (finance/thinking-cfo), people (roles/personas). Default zero or one support; two is a smell, three means re-split the task. Support must be load-bearing for this task's actual boundary (the money check, the proof, the consent gate), not merely an adjacent topic — decorative support is a routing failure.
- Checker is never the builder: whoever produces, a different skill or pass verifies.
- Approval gates attach automatically when stakes markers appear: merge, publish, spend, client contact, access, data change.

## 5. Chain auto-assembly

Chain only for real dependent stages (validate → build → prove → launch): prefer a named GUIDE chain, else smallest chain (discovery, lead execution, proof, gate, measurement), each link naming skill/input/output/gate. If handoffs cannot be named, collapse to lead+support.

## 6. Fast/cheap tier choice

Match tier to stakes/reversibility per [fast-cheap-routing](../../shared/fast-cheap-routing.md): trivial+reversible → answer directly; scoped artefact → single skill; boundary-crossing → lead+support; multi-stage → chain; independent parallel pieces → fan-out with checker, only when parallelism saves real time and slices are disjoint with one merge owner. Model tier follows role: strongest tier plans/verifies, cheaper tiers execute; escalate on verification failure, not by default. Cheap never crosses the quality floor (proof, gates, grounding, consent); urgency (`!`) shortens output, never checks.

## 7. Grill versus proceed

Grill when: customer or outcome unnamed, requirements conflict, an irreversible choice hides inside a casual request, or confidence is low and stakes are high. Unstated trigger information (numbers, constraints, ICP, budget, metric, consent, rollback) counts as absent, so strategy/GTM/pricing/architecture-at-scale/pilot requests grill by default unless the request states them. Proceed when: reversible, evidenced, defaults safe, gate already approved, the work is a refusal/safety audit/retrospective/style exercise, or analysis inside a named seat/domain with stated scope (grill the commitment that follows, not the analysis). Grilling is one concise round with recommended answers, not an interview.

## 8. Fallback when no skill fits

Say so plainly. Then, in order: (1) do the work directly under the shared reasoning protocol and output contract; (2) borrow the nearest skill's gates and verification only, labelled as borrowed; (3) log the gap as a candidate new skill with the triggering input shape. Never force a match to justify the pack, and never invent a skill name that does not exist in the index.

## 9. Self-check after execution

After the lead reports, auto checks its own routing before the user sees a final answer:

1. Did the lead skill's output answer the identified problem, or a neighbouring one? Compare against step 1's restatement.
2. Did support actually contribute, or was it decoration? Cut decorative support from future similar routes.
3. Were gates honoured, evidence produced, unknowns labelled?
4. **Reroute rule:** if the wrong skill fired, say so in the first line, reroute to the correct lead with the work so far as input, and log the miss. A silent wrong-route delivered confidently is the worst outcome this skill exists to prevent.
5. If output is weak because input was thin, route to research or grilling for the missing piece instead of polishing fog.

## 10. Logging routing decisions for evals

Every auto-route leaves a one-line log entry, in the eval log or task record:

```text
input shape | signals used | lead (+support) | confidence |
tier | grill? | outcome: right / rerouted / failed | lesson
```

Misses become new rows in [routing-evals](../../evals/routing-evals.md); repeated misses narrow a description or add a collision rule.

## Gates — stop and get explicit approval

- Auto never waives approval gates: merge, publish, spend, client contact, access, and data changes still need an explicit yes, however confident the match.
- Auto never auto-sends, auto-publishes, or auto-spends on the user's behalf; it dispatches drafting and analysis only.
- Low-confidence routes touching money, clients, or production stop for one question, always.

## Verification

- Confirm problem restatement, signals, lead/support, confidence, tier, and grill decision were all stated before dispatch.
- Confirm self-check ran and any reroute was declared, not buried.
- Confirm the log line exists and matches what actually happened.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact (router) | Task is scoped and needs full sorting, chains, gates |
| high-impact-grilling | Customer/outcome missing or frontier is wide |
| high-impact-research | Signals point to unknown territory needing evidence |
| high-impact-grounding | Input contains claims that must verify before routing |
| high-impact-live-evals | Routing quality itself is being judged over time |
| high-impact-subagent-prompting | Dispatch becomes parallel delegation with contracts |

## Worked example (hypothetical)

Input, raw: "clients angry, site slow, maybe run ads?? renewals Friday." Decision: stated request is ads; real problem is churn risk before Friday renewals, with slowness a possible cause — route `distribution`/retention diagnosis as lead, `frontend-performance` bounded support, medium confidence, runner-up `marketing` if renewals prove healthy; grill only the missing renewal numbers. Bad: dispatch ads because that was the literal ask. Output shape: problem, signals, route with confidence, tier and gates, dispatch, self-check, log line.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Honest tier note: this is a meta/process skill — its primary source is the pack's own routing evals and route log ([routing-evals](../../evals/routing-evals.md)), which decide whether a routing rule survives; external foundations below inform confidence and tier choices, by stated analogy where noted. Practitioner: Anthropic, "Building effective agents" (2024) — routing as classify-then-specialist, and simplest-pattern-first. Books: Daniel Kahneman, *Thinking, Fast and Slow* (2011) — fast pattern-matching versus slow checking, the grill-versus-proceed boundary; Philip E. Tetlock & Dan Gardner, *Superforecasting* (2015) — calibrated confidence and scoring your own predictions, applied to stated routing confidence. Papers: Chuan Guo et al., "On Calibration of Modern Neural Networks" (ICML, 2017) — stated confidence is not accuracy until measured; Isaac Ong et al., "RouteLLM: Learning to Route LLMs with Preference Data" (2024) and Lingjiao Chen, Matei Zaharia & James Zou, "FrugalGPT" (*Transactions on Machine Learning Research*, 2024) — cost/quality routing and cascades for models, the analogy behind fast/cheap tier choice, not evidence about skill routing itself.

## Output format

```text
Problem identified: stated request | real problem | customer |
  outcome | evidence of done
Signals: the routing signals that drove the match
Route: lead skill (+ bounded support) | confidence high/medium/low
  + runner-up and reroute trigger if medium
Tier + gates: fast/cheap tier chosen, approval gates attached
Grill or proceed: decision and why
Dispatch: what the lead was handed, chain links if assembled
Self-check: right skill fired? evidence produced? reroute if wrong
Log: one-line routing record for evals
Next: result, or the one question blocking dispatch
```

Short command: `/hi auto <anything>` ([short-commands](../../shared/short-commands.md)).

## Reel-refined auto rules

- Raw tool/reel dumps: extract the customer, outcome and gate first; if none, dispatch to grilling/startup, not to installation. Engagement numbers never raise routing confidence.
