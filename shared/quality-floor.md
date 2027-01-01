# Quality Floor: No Compromise

The minimum bar every deliverable in this pack must clear, whatever the
deadline, budget, or model tier. Speed and cheap routing may change scope,
sequencing, and who does the work. They never lower the bar. Benchmarks for
comparison live in
[../examples/benchmark-examples.md](../examples/benchmark-examples.md).

## The rule in one paragraph

If an output would lose a blind comparison against the strong benchmark
example for its type, or fails any no-compromise gate, it is a draft — label
it a draft, say what is missing, and do not sign it off. "Good enough given
the constraints" is acceptable only when the constraint, the cut, and the
residual risk are written in the output itself.

## Minimum bars by deliverable type

### Code

- Cause reproduced or behaviour specified before the change.
- Verification actually run: named command, honest result. Not-run paths listed explicitly, never implied as passing.
- Change is scoped; unrelated refactors are separate work.
- Rollback or revert path named for anything deployed, migrated, or destructive. Secrets never in code, logs, or reports.

### Research

- A recommendation or finding, not a balanced shrug.
- Sources named and dated; primary over secondary where it matters.
- Deciding evidence separated from background; conflicts shown as conflicts, with the test that would resolve them.
- Unknowns and stale claims flagged; the fact that would flip the conclusion is stated.

### Marketing

- Named reader, named job, stated mechanism (input → output).
- No metric, testimonial, logo, or result without a traceable source; hypothetical figures labelled `(illustrative)`.
- One primary call to action; claims a reader could in principle test, not superlatives.
- Legal, pricing, and comparative claims checked before publish.

### Decision

- Chosen option in one sentence, with the reasons that decided it.
- Rejected options named, including do-nothing, with why they lost.
- Cost, reversibility, and blast radius stated for the choice.
- Review trigger: the evidence or date that reopens the decision.

### Subagent handoff

- Goal, scope, exclusions, permissions, and forbidden actions in the brief itself — nothing load-bearing left in chat lore.
- Return format specified up front; claims need `file:line`, source, or measurement, not impressions.
- Done-condition and escalation trigger both written down.
- Synthesis owner named; fan-out width capped by who can reconcile.

### Eval

- Cases cover the failure modes that matter, not only happy paths.
- Pass bar set before running; no moving it after seeing results.
- Raw failures kept and shown, not averaged into a single score.
- Judge or checker strength at or above the stakes of the claim.

## Benchmark compare method

Use this when quality is in doubt, before sign-off on high-stakes work, and
whenever a cheaper or faster route produced the output.

1. **Pick the benchmark.** The strong example for the deliverable type in
   `examples/benchmark-examples.md`, or a prior signed-off output of the
   same type.
2. **Blind the pair.** Strip author, model, and tier labels. Present
   candidate and benchmark in random order to the checker — a stronger
   model, a different skill, or a human.
3. **Score pairwise, by dimension.** Correctness, evidence, specificity,
   risk honesty, reversibility, economy. Per dimension: candidate wins,
   ties, or loses, with a one-line reason citing the text, not a vibe.
4. **Apply the pass bar.** Pass requires: no dimension lost on correctness
   or evidence, no no-compromise gate failed, and at most one other
   dimension lost with a written justification. Anything else is rework.
5. **Record the verdict.** Benchmark used, dimension results, and rework
   items go in the sign-off below, so the next comparison starts from
   evidence rather than memory.

Never benchmark against the weak example. Beating weak output proves
nothing; the floor is the strong one.

## Reject / rework triggers

Send it back — do not patch around it in review — when any of these appear:

- Invented or unsourced names, numbers, quotes, or results.
- Verification claimed but not run, or failures omitted.
- Scope silently cut, substituted, or expanded.
- Irreversible action with no rollback and no warning.
- Certainty that outruns the evidence shown.
- Missing owner or next step on work that needs one.
- Checker weaker than the stakes (money, security, legal, public).
- Conflicting evidence blended away instead of surfaced.
- Output that cannot be checked: no sources, no commands, no paths.

One trigger means rework. The same trigger twice from the same route means
escalate the route, not just the output.

## When speed or cheap routing must escalate

Cheap/fast tiers scan, draft, extract, and classify. Escalate to a stronger
tier, a checker, or a human when:

- The action is irreversible or expensive to reverse: deploy, send, delete, spend, publish, sign.
- Evidence contradicts the premise the cheap route assumed.
- The blast radius grows beyond the original scope mid-task.
- The cheap tier has failed the same task twice.
- Output becomes client-facing, public, or legally load-bearing.
- Judgement, synthesis, or final review is the actual work — cheap tiers produce input for those, never the verdict.

Escalation is stated in one line: what triggered it, what tier now owns the
work, and what the cheap output is still usable for.

## Sign-off format

Every signed-off deliverable ends with this block, filled honestly. Empty
fields are a failed sign-off.

```text
Sign-off
- Deliverable: <what this is, one line>
- Benchmark: <strong example or prior output compared against>
- Compare result: <pass / rework> — <dimension losses, if any>
- Gates: <all eight clear, or the gate failed and the fix>
- Verified: <commands, sources, checks actually run>
- Not run / unknown: <explicit list, or "none">
- Risks: <what could still be wrong, and how it would surface>
- Owner / next: <who acts next, and the review trigger>
```

Drafts use the same block with `Compare result: draft` and the missing
pieces named. A draft honestly labelled beats a polished output pretending
to be done — every time.
