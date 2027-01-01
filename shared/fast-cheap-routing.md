# Fast and Cheap Routing

Routing weight must match stakes. Over-routing a trivial task wastes
time and context; under-routing an irreversible one wastes money,
trust, or data. Relative tiers only — no prices, because prices
change and your harness differs.

## Routing tiers

| Tier | Shape | Use when | Cost/latency |
|---|---|---|---|
| 0 Instant | No skill, direct answer/action | Trivial, reversible, already evidenced: rename, reformat, known fact with source at hand | Lowest |
| 1 Single | One specialist skill | Scoped task clearly in one lane | Low |
| 2 Lead+support | One lead, 1–2 bounded supports | Work crosses one boundary (build+check, draft+ground) | Medium |
| 3 Chain | Sequenced skills from GUIDE | Multi-stage outcome: launch, pilot, fundraise | Higher |
| 4 Fan-out | Parallel subagents + checker + synthesis | Independent subtasks, breadth matters, deadline real | Highest; coordination cost included |

Escalate a tier when: irreversibility appears, evidence contradicts
the premise, blast radius grows, or the cheap tier fails twice.
De-escalate when the task turns out smaller than feared. State the
tier in one line for tiers 2–4; tiers 0–1 need no ceremony.

## Model tiering

- **Cheap/fast models scan**: search, triage, extraction, first
  drafts, classification, test generation. Their output is input,
  not verdict.
- **Strong models decide**: decomposition, synthesis, judgement
  calls, final review, anything client-facing.
- **Checker strength ≥ builder stakes**: verification of money,
  security, or public claims never runs on the cheapest tier.
- One strong synthesis over many cheap scans beats one strong model
  doing the scanning itself — usually faster and cheaper.

## Context budget rules

- Load the lead skill, not the pack. Support skills load only the
  section they need.
- Summaries travel, transcripts do not: delegates return findings,
  not their whole working context.
- Shared files ([reasoning-protocol](reasoning-protocol.md),
  [output-formats](output-formats.md)) are referenced, not pasted
  into every skill.
- Cap fan-out width by synthesis capacity: if nobody can read and
  reconcile the outputs, the parallelism was theatre.
- Reuse before recompute: cached research, prior evals, and saved
  notes beat fresh generation. Check the index first
  ([../INDEX.md](../INDEX.md)).

## Caching and reuse

- Cache stable inputs: product context, ICP, brand rules, schemas,
  gold eval sets. Version them; stale cache is a bug with good PR.
- Prompt/response caching where the harness supports it for repeated
  system context; never cache across clients or tenants.
- Reuse artefacts: templates, checklists, rules files. Edits become
  rules; rules become cache.

## When to skip grilling

Skip — explicitly, reason noted — when the task is small,
reversible, and already evidenced: reproduced bug, scoped chore,
draft, tier 0–1 work. Grill when customer/outcome is vague, spend
or reputation commits, or an irreversible step's blast radius is
unclear. Grilling a clear task is a routing failure, not caution;
see evals.

## Latency/cost decision table

| Situation | Route |
|---|---|
| Answer needed in seconds, low stakes | Tier 0–1, cheap model, verify source if factual |
| Scoped build/fix with tests | Tier 1–2, strong model for the change, cheap for scan |
| Research breadth, one decision | Tier 4 scans (cheap) → strong synthesis → grounding |
| Public/client/money output | Tier 2–3 minimum, strong checker, approval gate |
| Irreversible or existential | Tier 3 chain + grilling + breaker, regardless of cost |
| Repeated daily task | Template + cache + tier 1; automate the sorting, keep the gate |

## Allowance-aware scheduling caution

Spending expiring plan allowance first is clever only when the work
is worth doing. Never manufacture jobs to burn allowance, never let
a balancer/router spend beyond a pre-agreed cap, and never trade
the quality floor for utilisation. Idle allowance is cheaper than
reviewing slop.

## Quality floor — never crossed for speed or cost

- **Proof**: claims carry evidence or a hypothesis label, at every tier.
- **Gates**: merge, publish, spend, client contact, access and data
  changes always need explicit human approval.
- **Grounding**: numbers, identifiers and quotes verified before
  they ship, however the draft was produced.
- **Checker ≠ builder** for anything a customer, client, or balance
  sheet depends on.
- **Consent and law**: outreach, scraping, finance and compliance
  guardrails do not have a cheap tier.

Fast and cheap is a routing discipline, not a quality discount.
