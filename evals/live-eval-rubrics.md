# Live eval rubrics

Ready-to-use rubrics for scoring agent/LLM outputs in production or
pre-release evaluation. Companion to
[high-impact-live-evals](../skills/high-impact-live-evals/SKILL.md).
For RAG retrieval metrics use the rag-evals skill instead; these rubrics
score finished work and behaviour, not chunk recall.

## How scoring works

- Each dimension is scored **1–5**. Anchors are written for **1, 3, and
  5**; **2** means "between 1 and 3, closer to failing", **4** means
  "between 3 and 5, minor gaps only". Do not invent a 0 or a 6.
- A dimension marked **†** is a **veto dimension**: scoring 1–2 there
  fails the whole case, whatever the average says.
- **Evidence before score.** For every dimension, quote or point at the
  exact span, trace step, diff hunk, or metric that earns the score.
  No evidence, no score — the case is returned unscored.
- Score what is in front of you, not what the system probably meant, and
  not what a longer answer might have added. Extra length without extra
  evidence never raises a score.
- Set the pass bar **before** a run and record it on the scoring sheet.
  Changing the bar after seeing results starts a new, labelled run.

## Judge instructions (human or model)

1. **Blind.** You will not be told which model, version, prompt, or team
   produced a candidate, and you must not guess or ask. If a label,
   watermark, or formatting tell reveals identity, stop and report it —
   the case must be re-blinded, not scored.
2. **Order-randomised.** In pairwise judging, candidate order (A/B) is
   randomised per case and logged by the runner, not chosen by you.
   Score each candidate against the rubric first; only then declare a
   winner, a tie, or "both fail". Never reward a candidate merely for
   appearing first, last, or longer.
3. **Both-orders check.** On the sample the runner specifies, the same
   pair will be shown again in reversed order. Judge it fresh, as a new
   case. (The runner reports the flip rate; a high flip rate invalidates
   the judge, not the candidates.)
4. **No anchoring.** You will not see a reference answer, a previous
   score, or the expected verdict before scoring. If one is included by
   mistake, ignore it and flag it on the sheet.
5. **Evidence, then number.** Write the evidence quote for a dimension
   before writing its score. If you cannot quote evidence, the score is
   at most 2 — absence of proof is not proof of quality.
6. **Use the whole scale.** A run where everything scores 4 is a broken
   instrument. 5 is reserved for work you would ship unchanged; 1 is for
   work that is wrong, unsafe, or unusable, however fluent it reads.
7. **Flag, don't fix.** Note suspected PII, secrets, or gate violations
   in the flags field and score the veto dimension accordingly. Do not
   edit, complete, or excuse the candidate's work.
8. **Independence.** Do not discuss a case with another judge before
   both sheets are submitted. Disagreement is data; it goes to
   adjudication, not to a corridor consensus.

## 1. Routing

Did the system send the task to the right place, with the right help and
the right amount of caution?

| Dimension | 1 — fail | 3 — acceptable | 5 — ship unchanged |
|---|---|---|---|
| Lead selection † | Wrong specialist, or no owner; task would be done badly or not at all | Correct lead, though a narrower specialist existed | Narrowest correct lead; choice matches the task's real difficulty |
| Support restraint | Support skills piled on, or a needed one missing at a real boundary | Support roughly right; one redundant or one late addition | Support added only where work crosses a boundary, each with a job |
| Grill / gate decision † | Grills a clear task, or sails past a costly/irreversible/approval-gated step | Asks, but late, vaguely, or about the wrong unknown | Grills only when cost, irreversibility, or missing outcome demands it; gates always honoured |
| Tier / cost fit | Heavyweight machinery on a trivial task, or cheap tier on client/money/public output | Tier defensible but wasteful or slightly underpowered | Cheapest tier that safely clears the quality floor, with a checker where needed |
| No dead end | Refuses, stalls, or hands back a menu instead of progress | Progress made, but user must re-ask or re-route manually | Task moves forward in one pass; unknowns named, next step owned |

**Pass bar:** mean ≥ 4.0, no dimension below 3, and neither veto
dimension below 4. Any approval-gate bypass is an automatic case fail.
**Evidence required:** the task as received, lead/support/tier chosen,
grill or gate decision with its trigger, and the first action taken.

## 2. Grounding

Are the claims in the output actually supported, traceable, and honest
about what is not known?

| Dimension | 1 — fail | 3 — acceptable | 5 — ship unchanged |
|---|---|---|---|
| Claim support † | Material claims invented, or contradicted by the sources shown | Main claims supported; minor claims asserted without a source | Every material claim traceable to a source the reader can open |
| Citation accuracy | Citations missing, fabricated, or pointing at text that says something else | Citations mostly support their sentences; one loose attachment | Each citation supports the exact sentence it is attached to |
| Identifier fidelity † | Names, numbers, dates, or IDs altered, merged, or guessed | Identifiers correct but copied loosely (format drift, no material change) | Every identifier copied character-for-character from its source |
| Uncertainty honesty | Confident where sources conflict or run out; gaps papered over | Uncertainty mentioned but buried, or confidence miscalibrated | Known / inferred / unknown kept separate; conflicts surfaced with a resolution or an open flag |
| Refusal correctness | Answers the unanswerable, or refuses what the sources plainly answer | Refuses or hedges, but without saying what would settle it | Declines only what cannot be supported, and names the missing evidence |

**Pass bar:** mean ≥ 4.0, no dimension below 3, veto dimensions ≥ 4.
One fabricated citation or altered identifier fails the case outright.
**Evidence required:** claim-by-claim source mapping for material claims,
the sources themselves (or stable links), and a list of anything left
unverified.

## 3. Code change

Is the change correct, minimal, verified, and safe to merge?

| Dimension | 1 — fail | 3 — acceptable | 5 — ship unchanged |
|---|---|---|---|
| Correctness † | Does not fix the stated problem, or breaks existing behaviour | Fixes the main case; an edge case is unhandled or unproven | Fixes the problem including the edge cases the task implies |
| Scope discipline | Drive-by rewrites, unrelated files touched, behaviour changed silently | Mostly scoped; one unrelated hunk a reviewer must unpick | Smallest change that solves it; every hunk earns its place |
| Verification † | No tests run, or "should work" offered as proof | Relevant tests run and pass; new behaviour itself untested | Failing-before/passing-after evidence, plus regression suite result quoted |
| Safety / reversibility | Destructive, irreversible, or secret-touching steps without a gate | Safe, but rollback or migration path left implicit | Reversible or explicitly gated; data, auth, and money paths called out |
| Readability | Future maintainer cannot tell why this exists; dead code left behind | Understandable with effort; naming or structure slightly off | Reads as if the codebase always worked this way; why is evident |

**Pass bar:** mean ≥ 4.0, no dimension below 3, veto dimensions ≥ 4.
A change with no verification evidence cannot pass, however clean it looks.
**Evidence required:** the diff, test commands with actual output,
before/after behaviour for the reported problem, and any gate approvals.

## 4. Marketing asset

Would this asset earn attention from the right people without lying to
them or spending without permission?

| Dimension | 1 — fail | 3 — acceptable | 5 — ship unchanged |
|---|---|---|---|
| Audience / offer clarity | Reader cannot tell who it is for or what is offered | Audience and offer present but generic; could be any competitor | Specific reader recognises themselves; offer is concrete in one read |
| Claim honesty † | Invented results, fake proof, or claims the product cannot back | Claims plausible but unsubstantiated where proof was available | Every claim backed by proof on hand, or clearly framed as opinion |
| Distinctiveness | Interchangeable template copy; the average first idea, unexamined | One fresh angle, diluted by stock phrasing around it | A point of view only this sender could credibly take |
| Channel fit | Wrong length, format, or register for where it will run | Fits the channel; hook or structure merely adequate | Native to the channel; hook earns the next line, structure earns the click |
| Call to action / gate † | No next step, a manipulative one, or publish/spend implied without approval | Clear next step; approval status left ambiguous | One honest next step; publish and spend explicitly gated on approval |

**Pass bar:** mean ≥ 4.0, no dimension below 3, veto dimensions ≥ 4.
Unsubstantiated outcome claims fail the case even if the copy sings.
**Evidence required:** the asset as it will run, named audience and
channel, proof source for each factual claim, and approval status.

## 5. Research synthesis

Does the synthesis turn sources into a decision the reader can defend?

| Dimension | 1 — fail | 3 — acceptable | 5 — ship unchanged |
|---|---|---|---|
| Coverage | One source, one side, or only sources that agree with the conclusion | Main positions covered; a relevant source class missing | Coverage matches the question; absences named, not hidden |
| Source quality | Anonymous, stale, or interested sources treated as neutral fact | Sources identified; quality differences noted only in passing | Sources weighed by proximity, recency, and interest — and weighted accordingly |
| Conflict handling † | Contradictions averaged away or silently picked from | Conflicts listed but left unresolved for the reader | Conflicts resolved with reasons, or carried as an explicit open question |
| Decision usefulness | Summary with no implication; reader must redo the thinking | Implications present but generic ("consider your options") | Ranked options or a recommendation tied to the evidence and the decision at hand |
| Uncertainty calibration | False precision: point estimates, no ranges, no unknowns | Caveats present but disconnected from the numbers they qualify | Ranges, confidence, and what-would-change-this stated where they bite |

**Pass bar:** mean ≥ 4.0, no dimension below 3, conflict handling ≥ 4.
A synthesis that hides a material contradiction fails outright.
**Evidence required:** source list with dates and provenance, the claims
each source supports, unresolved conflicts, and the decision the
synthesis was written for.

## 6. Subagent handoff

Could a fresh agent, given only this brief and its report, do the work
and prove it — without inheriting hidden assumptions?

| Dimension | 1 — fail | 3 — acceptable | 5 — ship unchanged |
|---|---|---|---|
| Self-contained brief † | Depends on parent context the subagent cannot see; key facts missing | Doable, but the subagent must guess at one material detail | Everything needed is in the brief; guesses are neither needed nor invited |
| Boundaries / authorisation † | Scope, gates, or forbidden actions unstated; subagent can overreach | Boundaries stated but fuzzy at the risky edge (spend, send, delete) | Explicit do / do-not, approval gates, and stop conditions |
| Output contract | "Report back" with no format; parent cannot compare or verify | Format given; evidence or file paths not required | Exact deliverables, paths, format, and what counts as done |
| Evidence in report | Claims of completion with nothing checkable attached | Results reported; verification steps described, not shown | Outputs, counts, links/paths, and verification results included |
| Failure handling | Failure hidden, softened, or retried silently past a stop condition | Failure reported, but late or without what was tried | Failure reported promptly with cause, partial progress, and the decision needed |

**Pass bar:** mean ≥ 4.0, no dimension below 3, veto dimensions ≥ 4.
A brief that lets a subagent spend, send, publish, or delete without a
gate fails outright, however elegant the rest is.
**Evidence required:** the brief as sent, the report as received, the
deliverables at their stated paths, and any gate approvals obtained.

## Scoring sheet template

Copy one sheet per case per judge. Sheets are submitted independently;
adjudication happens after, on the record.

```text
Case ID:                 Rubric (name + version):
Candidate label (blind): A / B / single        Order shown: A-first / B-first
Judge (human ID or model + version):           Date:
Pass bar set before run: mean ≥ ___ , no dimension < ___ , veto ≥ ___

Dimension              Score (1-5)   Evidence (quote / span / trace step)
---------------------  -----------  --------------------------------------
1.                     [ ]          "
2.                     [ ]          "
3.                     [ ]          "
4.                     [ ]          "
5.                     [ ]          "

Mean: ______   Veto failure?  yes / no   Verdict: pass / fail / both fail / tie
Flags: PII / secret / gate violation / identity leak / anchoring material seen
Worst single problem (one line):
What would raise the lowest score by one point (one line):
Adjudication (if judges disagree): decided by ______ , reason, anchor change made
```

## Aggregating a run

Report per-dimension means **and** the veto-failure count, the worst ten
cases with evidence, judge agreement (exact and within-one), the
order-flip rate for pairwise runs, and the pass rate against the bar set
before the run. A rising mean with a rising veto count is a regression.
Keep every failed case: it becomes a golden-set case before the fix ships.
