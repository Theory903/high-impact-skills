---
name: high-impact-grilling
description: >-
  Pressure-test a plan, feature, pilot, campaign, or business decision
  before committing to it. Use when the customer, outcome, or evidence is
  vague; when the work is expensive, public, or hard to reverse; or when a
  solution has been assumed before the problem is stated; unstated
  trigger information (numbers, constraints, ICP, metric, consent,
  rollback) counts as absent. Asks one round
  of frontier questions, each with a recommended answer, and ends with
  measurable stop rules. Not for: small reversible tasks with clear
  evidence, executing work that has already been decided, factual lookups,
  or interrogating people about matters outside the decision at hand.
---

# High-Impact Grilling

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Anti-rework gate: [anti-rework](../../shared/anti-rework.md). Reuse/MVP seams: [high-impact-lazy-smart](../high-impact-lazy-smart/SKILL.md).

Stance: **customers before building, proof before claims, approval before anything irreversible.** Grill the plan, never the person.

## When to grill

- The customer is unnamed or described as "everyone."
- Success is described in adjectives ("better", "faster", "more engagement") with no number attached.
- The commitment is large: weeks of build, real spend, a public launch, a client promise.
- A solution arrived before the problem did ("we need an AI agent" with no workflow named).
- The same idea keeps returning without new evidence.

## When not to grill

- The task is small, reversible, and evidenced — a reproduced bug, a scoped edit, a draft. Just do it.
- The decision is already made and recorded; grilling it again is relitigation, not diligence. Reopen only with new evidence.
- The unknowns are cheaper to resolve by a tiny experiment than by discussion. Propose the experiment instead, with its stop rule.

## The frontier method

Do not ask questions in the order they occur to you. Find the **frontier**: the small set of questions whose answers determine everything downstream. A frontier question has three properties:

1. **Load-bearing** — if the answer changes, the plan changes.
2. **Answerable now** — the person can answer from knowledge they have or can get quickly. Questions nobody can answer become experiments, not discussion topics.
3. **Uncomfortable in the right way** — it touches the assumption the plan most wants to skip.

Typical frontier territory:

- **Customer** — who exactly, and what do they do today instead?
- **Outcome** — what number moves, from what baseline, by when?
- **Evidence** — what have we observed, versus what are we hoping?
- **Cost of being wrong** — time, money, reputation, client trust.
- **Irreversibles** — what cannot be undone, and who approves it?
- **Adoption** — who changes their behaviour, and why would they?
- **Kill criteria** — what result ends this, decided in advance?

Pick the few that are actually load-bearing for this plan. Five sharp questions beat twenty thorough ones.

## One round, with recommended answers

Ask **one round** of questions, together, so the person can answer in one pass. Never drip-feed questions across many turns; that taxes attention and lets early answers anchor the rest.

Every question carries a **recommended answer**: your best current guess, stated plainly, so the person can confirm, correct, or reject it. A question with a recommendation is faster to answer and exposes your own assumptions to correction.

Format:

> **Q1. Who is the first customer?**
> Recommended: the two pilot clients already asking for reports — they
> have the pain now, unlike the broader market we hope to reach later.

Rules for the round:

- State why each question is on the frontier, in one line.
- Mark which answers you already have evidence for and which are guesses.
- If an answer is genuinely unknown, say what experiment or check would resolve it, and what it costs.
- Accept "I don't know" as data. It usually means the plan needs a discovery step, not a bigger build.

After the round, summarise: what was decided, what changed in the plan, what remains unknown, and whether the work proceeds, shrinks to an experiment, or dies. A second round happens only if answers opened a new frontier — not to re-ask settled questions in new words.

## Irreversibles and approval gates

Surface every irreversible step (merge/release, publish, spend, client contact, access/data — gates in [fast-cheap-routing](../../shared/fast-cheap-routing.md)) and attach its gate before work starts. For each: what happens, blast radius, rollback if any, who says yes. No named approver = a finding; the plan does not proceed past it until one exists. Least privilege on every access requested: narrowest scope, shortest duration, revocable.

## Measurable stop rules

Every grilled plan leaves with stop rules written before work begins, while judgement is still cold. A stop rule has four parts:

1. **Metric** — the number that will be watched.
2. **Threshold** — the value that triggers stopping or shrinking.
3. **Window** — when it is measured ("after 30 days", "after 20 pilot users", not "soon").
4. **Action** — what happens on trigger: kill, shrink to experiment, pivot, or escalate for a fresh decision.

Examples of the shape (numbers are illustrative, set real ones per plan):

- "If fewer than 5 of the first 20 pilot users return in week two, stop building features and go observe the workflow in person."
- "If cost per acquired customer exceeds the agreed cap for two consecutive weeks, pause spend and re-grill the channel."
- "If the eval pass rate on real client cases stays below the agreed bar after two tuning rounds, do not ship to the client; report and rescope."

Work that cannot state customer, outcome and review point does not start; work that misses its stop rule does not drift.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). No official
standard governs grilling a plan, and none is invented here: the primary
sources are this pack's own evals (`evals/routing-evals.md`,
`evals/live-eval-rubrics.md`) and the decision record the grilling produces.
The external foundations below inform method; they never substitute for
evidence about the actual customer. Books: Daniel Kahneman, *Thinking, Fast
and Slow* (2011) — planning fallacy, inside versus outside view; Philip E.
Tetlock & Dan Gardner, *Superforecasting* (2015) — base rates,
decomposition, and updating instead of adjectives; Chip Heath & Dan Heath,
*Decisive* (2013) — widen options, reality-test assumptions, tripwires (this
skill's stop rules). Papers/articles: Gary Klein, "Performing a Project
Premortem" (*Harvard Business Review*, 2007) — prospective hindsight to
surface failure reasons before commitment; Bent Flyvbjerg, "From Nobel Prize
to Project Management: Getting Risks Right" (*Project Management Journal*,
2006) — reference-class forecasting for estimates. Practitioner: Jeff Bezos,
Amazon 2015 letter to shareholders — one-way versus two-way doors,
reversibility sets deliberation depth (a named practice, not measured
evidence).

## Output

End every grilling with a short record:

1. **Decision** — proceed, shrink to experiment, or kill.
2. **Customer and outcome** — as now understood, with the number.
3. **Changes to the plan** — what the round altered.
4. **Irreversibles and gates** — with named approvers.
5. **Stop rules** — metric, threshold, window, action.
6. **Open unknowns** — and the cheapest way each gets resolved.

