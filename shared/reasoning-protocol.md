# Reasoning Protocol

Shared thinking method for every skill in this pack. Presentation
rules live in [output-formats.md](output-formats.md); this file
governs how conclusions are reached before they are shown. Source
weight: [source-of-truth.md](source-of-truth.md).

## 1. Classify the task

Name the kind of work before doing any of it:

- **Decide** — choose between options with incomplete information.
- **Build** — create or change something that must work.
- **Diagnose** — find why something is broken or underperforming.
- **Evaluate** — judge quality against a standard or competitor.
- **Sell** — persuade a specific buyer toward a commitment.
- **Learn** — reduce uncertainty before committing resources.

Misclassification wastes the effort: building when the task was to
learn, or researching when the task was to decide. If the request is
ambiguous, state the assumed classification and proceed; do not stall.

Also classify stakes: reversible or irreversible, cheap or expensive,
private or public. Stakes set the depth of everything that follows.

## 2. Inventory the evidence

List what is actually known, in three tiers:

- **Measured** — data from a named source: exports, tests, logs,
  screenshots, signed commitments, money received.
- **Observed** — sampled or anecdotal: conversations, manual checks,
  small samples. Useful, labelled with sample size.
- **Assumed** — beliefs, analogies, other people's claims, model
  memory. Allowed as hypotheses, never presented as facts.

Rules:

- Every load-bearing claim traces to a tier. If it cannot, it is an
  assumption and gets labelled as one in the output.
- Absence of evidence is noted, not filled with invention. No
  invented volumes, prices, benchmarks, or quotes.
- Prefer the cheapest evidence that could change the decision.
  A one-hour check that kills a bad plan beats a week of polish.
- Distrust evidence that only confirms the preferred answer; look
  for the observation that would prove it wrong.
- **Source check** (external claims, per
  [source-of-truth.md](source-of-truth.md)): rank each source —
  primary/official > peer-reviewed > canonical books >
  reputable practitioner > blogs/social (leads only); prefer the
  primary over any summary; re-verify volatile facts (prices,
  APIs, law, policy) live and date them; label strength
  verified / plausible / unproven; note thin or contested
  evidence, consider counter-evidence, and name what would change
  the conclusion. Never invent a citation to fill a gap.

## 3. Generate paths, including do-nothing

Always consider at least:

1. **Do nothing** — the baseline. What happens if nothing changes?
   Sometimes the honest answer is "very little", and that wins.
2. **Smallest complete path** — the least work that fully solves the
   stated problem, end to end, with no placeholder steps.
3. **Ambitious path** — the version worth doing if stakes justify it.
4. **Reversal path** — when relevant, undoing or removing something
   instead of adding. Deletion is a design move.

For each path state: cost, time, reversibility, what it proves, and
what it risks. A path that cannot be described this way is not ready
to choose.

## 4. Choose the shortest complete path

- Default to the smallest path that completely achieves the outcome.
  "Complete" means verified working, not merely attempted.
- Shortcuts that skip verification, consent, or safety are not
  shorter; they move the cost to later, with interest.
- Expand scope only when evidence shows the small path cannot reach
  the outcome, or when the marginal cost is trivial and the gain is
  proven, not hoped.
- Write down what the chosen path deliberately excludes, so scope
  creep has to argue its way in.

## 5. Prove it at the right level

Match proof to stakes and audience:

- **Junior level** — it runs / it exists. A demo, a screenshot, a
  single successful case. Enough for exploration.
- **Senior level** — it holds up. Tests pass, edge cases handled,
  numbers reconcile, before/after compared, failure modes named.
  Required for anything a client or user depends on.
- **Staff level** — it holds up in the system. Trade-offs documented,
  alternatives rejected for stated reasons, impact on adjacent work
  considered, rollback or exit defined, and the decision is
  explainable to someone who was not in the room.

Claim only the level actually reached. "Works on my example" is
junior proof even when the work is excellent. Stating the level
honestly is what lets others trust the claim.

## 6. Grill or proceed

Decide whether to interrogate the request or execute it:

**Grill when:**

- The goal is vague and the cost of building the wrong thing is high.
- Evidence contradicts the request's premise.
- The action is irreversible, public, or spends someone else's money.
- Consent, legality, or safety is unclear.
- Stakes are high and a load-bearing claim has no source, or only
  a weak one (blog/social/single practitioner): grill, or bring
  in research/grounding support, before proceeding — do not
  proceed on an unproven claim in a verified voice.
- The same request has failed before for an unnamed reason.

Grilling means asking the few questions whose answers change the
path — not an interrogation for its own sake. Ask, recommend a
default for each, and state what happens if there is no reply.

**Proceed when:**

- The outcome is clear, stakes are low or reversible, and evidence
  is sufficient for the level of proof required.
- A small test answers the open question faster than discussion.
- Delay costs more than a wrong-but-reversible attempt.

Proceeding still includes stating assumptions in the output, so a
wrong assumption can be spotted and corrected cheaply.

## 7. Close the loop

- Compare result against the original classification and goal.
- Record what was learned, especially where evidence surprised.
- Convert corrections into rules: a mistake that becomes a checklist
  item only happens once.
- State what remains unproven and what would prove it.
- Hand off using the matching format in
  [output-formats.md](output-formats.md): lead with the answer,
  show proof, list what was not run, name risks, give the next step.

## Anti-patterns

- Answering the question that was easy instead of the one asked.
- Research as procrastination when a decision or test is due.
- Precision theatre: exact-looking numbers built on assumptions.
- Scope that grows because stopping felt uncomfortable.
- Confidence performed instead of evidence shown.
- Treating a method (a way to generate hypotheses) as evidence
  (proof a hypothesis is true).
