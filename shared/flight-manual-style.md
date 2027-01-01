# Flight-Manual Style: how skills are written and run

Original house style for this pack, borrowing the *conventions* of
flight manuals — checklists, severity blocks, normal/abnormal/
emergency procedures, limits, brevity codes — without copying any
manual's text. The point is operational: under time pressure, an
agent (or human) should find the next correct action in seconds,
and a checker should be able to audit whether it was taken.

Companion: [compact-notation](compact-notation.md) for the terse
line grammar. This file governs structure and discipline.

## Anatomy of a skill

Write every skill in this order; omit a section only by writing
`None` under it, so absence is a decision, not an oversight.

```text
1. PURPOSE      one line: outcome, for whom
2. LIMITS       hard bounds (below); exceeding = gate, not judgement call
3. PREFLIGHT    checks before starting
4. NORMAL       the standard procedure, numbered
5. ABNORMAL     known failures and their handling
6. EMERGENCY    rare, high-harm events: stop-loss first, diagnose second
7. OUTPUT       format + evidence required ([output-formats](output-formats.md))
8. EXIT         done criteria, handoff, rollback
```

## Checklist format

Two kinds, labelled as such:

- **Do-verify:** act from memory/skill, then verify with the list.
  For short, well-known sequences.
- **Read-do:** read one line, do it, confirm, next line. For
  irreversible, multi-step, or rarely-run procedures. Default when
  unsure.

Line rules:

- Imperative verb first, one action per line: `Run tests.`
  not `Tests should be run at some point.`
- Every line ends in an observable expected result:
  `[ ] CI status ... EXPECT green on head commit`
- Challenge–response where a second party (or checker agent)
  exists: challenge names the item, response states the observed
  value — never just "done" (see compact-notation).
- A failed item stops the checklist at that line. Fix, escalate,
  or abort; never continue and "come back to it" silently.
- Memory items: the few steps that must happen before any lookup
  (e.g. stop the send, revoke the key). Keep to five or fewer;
  everything else is reference, read from the page.

## WARNING / CAUTION / NOTE

Placed **before** the step they guard. Severity = consequence:

- **WARNING** — ignoring this risks harm, loss, or an irreversible
  act (send, publish, spend, delete, merge to prod). Rare by design.
- **CAUTION** — ignoring this likely causes damage, rework, or a
  degraded result (unchecked scan shown to a client, stale source).
- **NOTE** — context that prevents confusion (tier needs no
  ceremony, where a file lives). Safe to skim.

One severity block per hazard; state the hazard and the required
action in the same block. Never use WARNING for emphasis, style
preferences, or anything reversible and cheap — inflation trains
readers to skip the real ones.

## Normal / abnormal / emergency

- **Normal:** the expected path when inputs are as declared.
  Numbered, in order, no branching beyond one `IF` per step.
  Example: draft → check → approve → publish → verify live.
- **Abnormal:** foreseeable deviations with a planned response.
  Each entry: symptom → immediate action → resume or exit point.
  Examples: tests fail, source contradicts premise, approver
  silent, data missing, cheap tier fails twice (escalate a tier,
  [fast-cheap-routing](fast-cheap-routing.md)).
- **Emergency:** rare events where delay compounds harm. Order is
  fixed: **stop the harm → preserve evidence → notify owner →
  diagnose.** Examples: secret committed/published (revoke first,
  rewrite history second), wrong email sent (recall/correct before
  explaining), prod data being deleted (halt job, snapshot, then
  investigate), spend runaway (kill fan-out, then count cost).

If an abnormal case recurs three times, promote its handling into
Normal or Preflight. If an emergency has no written procedure,
the procedure is: stop, preserve, notify — then write one.

## Brevity codes and standard phraseology

Short fixed words with one meaning each (full table in
[compact-notation](compact-notation.md)): `GO`, `NO-GO`, `HOLD`,
`ABORT`, `ESC:<who>`, `BLK:<why>`, `CLR`, `UNK`, `ACK`. Reports use
standard phrases so status is parseable at a glance:

```text
"Gate held: G/APPR:owner — awaiting GO."
"Blocked: <cause>. Need: <one thing>. Owner: <who>."
"Aborted at <step>. Rolled back: <what>. State: <now>."
```

No synonyms inside gates and checklists ("probably fine", "looks
ok" are not states; `OK|FAIL|UNK` are).

## Limits sections

Every skill declares its envelope before its procedure:

```text
LIMITS
- Scope in / non-goals out:   <...>
- Max tier / fan-out / retries: T3 / 4 / 2
- Spend / time ceiling:       <...> or "none authorised"
- Never without G/APPR:       send, publish, spend, delete, merge
- Kill criteria:              <evidence that stops this work>
```

A limit is not advice. Hitting one triggers `HOLD` + `ESC:owner`;
only the owner raises it, in writing, for that run.

## Preflight checks

Run before consequential work; skip only explicitly, with reason
logged, for small reversible tasks ([anti-rework](anti-rework.md)).

```text
PF [ ] Customer + outcome + proof stated, one line each
   [ ] Lead skill + tier chosen; supports bounded
   [ ] Template/reference checked where a pattern exists
   [ ] Assumptions listed, load-bearing ones grilled
   [ ] Gates + limits + rollback named, with owners
   [ ] Smallest first slice / earliest feedback point planned
Any FAIL -> grill or discovery first. Do not start and hope.
```

## Applying this to skills and the router

- **Router** is the checklist discipline, not another specialist:
  it runs preflight, assigns one lead, sets tier and limits, holds
  gates, and calls abnormal/emergency procedures when symptoms
  appear. It does not do the lead's work.
- **Lead skill** owns Normal procedure and output; **support
  skills** contribute bounded checklist sections, loaded only as
  needed. **Checker != builder** at every proof point.
- New skill = new manual section: fill the anatomy above, keep
  WARNINGs rare, write abnormal cases from real failure modes
  (not imagination), and give every checklist line an expected
  result a checker can verify without trusting the builder.
- Review rule: a procedure nobody can run cold, from the page,
  under time pressure, is not finished — simplify until they can.
