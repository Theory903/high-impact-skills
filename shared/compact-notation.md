# Compact Notation: pseudo-code for skills

A small, original notation for writing skill rules in fewer tokens
without losing the gate, the evidence, or the exit. Inspired by
flight-manual conventions (see [flight-manual-style](flight-manual-style.md));
no manual text is copied. Compact is a compression layer, not a
second source of truth: **the full prose version wins every dispute.**

Use it for: router rules, gate lists, checklists, handoffs, and
repeated instructions loaded often. Do not use it for: first
explanations, client-facing text, legal/security wording, or any
rule a new reader must understand without this file open.

## Grammar

One rule per line. Verb first, condition before action, result last.

```text
line     := [tag] subject verb [object] [cond] [gate] [-> result]
tag      := !WARN | !CAUT | >NOTE | PF | LIM | OUT | CHK
cond     := IF <cond> | UNLESS <cond> | WHEN <event>
gate     := G/APPR | G/EVID | G/AR | G/CHK | G/LIM   (+ who/what)
flow     := A -> B        sequence / route to
            A || B        parallel, independent
            A => B        therefore / produces
            A ? B : C     if A then B else C
state    := OK | FAIL | UNK | BLK | HOLD | DONE
check    := [ ] item ... EXPECT <observable result>
```

Rules of form:

- ASCII only; no decorative symbols. `->`, `=>`, `!=`, `>=`, `||`.
- One condition, one action, one result per line. Split, don't nest.
- Names are copied exactly: skill, file, metric, owner. Never
  abbreviate an identifier.
- Numbers keep units: `LIM: fanout<=4`, `timeout=30m`, `cost<=T2`.
- Unknown is written `UNK`, never left blank. Blank means forgotten.

## Gates

A gate is a stop that needs a named release. No release, no pass.

| Code | Gate | Release |
|---|---|---|
| `G/APPR:<who>` | Approval before irreversible/external act | Named human says GO |
| `G/EVID:<proof>` | Evidence before claim/ship | Test, eval, source, metric named in advance |
| `G/AR` | Anti-rework preflight ([anti-rework](anti-rework.md)) | Customer/outcome/proof stated, or skip reason logged |
| `G/CHK:<who>` | Checker != builder | Independent check recorded OK/FAIL |
| `G/LIM:<limit>` | Limit would be exceeded | Owner raises limit in writing, or scope shrinks |

```text
merge -> G/APPR:owner + G/EVID:CI-green + G/CHK:reviewer
claim(price|date|stat) -> G/EVID:source+date ELSE mark UNK
```

## Routing, checks, outputs

```text
LEAD:<skill>  SUP:<skill>(<bounded slice>)   exactly one LEAD
T0..T4        routing tier ([fast-cheap-routing](fast-cheap-routing.md))
route(task) ? clear-lane : LEAD:router
scan(cheap) || scan(cheap) -> synth(strong) -> G/CHK
CHK: [ ] <item> ... EXPECT <result>   FAIL -> <abnormal proc>
OUT:<format>  e.g. OUT:table(claim|evidence|verdict)  ([output-formats](output-formats.md))
```

## WARNING / CAUTION / NOTE

Severity is about consequence, not emphasis. One per block, placed
**before** the step it guards, never after.

- `!WARN` — harm, loss, or irreversibility if ignored. Stop-and-read.
- `!CAUT` — damage, rework, or degraded result likely. Proceed aware.
- `>NOTE` — context that prevents confusion. Safe to skim.

```text
!WARN send/email|publish|spend|delete = irreversible -> G/APPR:owner
!CAUT cheap-scan output = input, not verdict -> G/CHK before client use
>NOTE T0/T1 tasks need no ceremony; state tier only at T2+
```

Inflation kills the system: if everything is `!WARN`, nothing is.
Expect roughly many notes, fewer cautions, rare warnings.

## Checklist challenge–response

Challenge states the item; response states the observed state.
"Done" is not a response — the value is.

```text
C: tests        R: 42 pass / 0 fail        OK
C: rollback     R: revert cmd tested       OK
C: approver     R: UNK                     HOLD -> G/APPR:owner
```

Solo agent: write both sides. Delegated: builder challenges,
checker responds. Any `FAIL|UNK|BLK` halts the sequence at that
line; fix, escalate, or abort — do not read past it.

## Brevity codes and standard phraseology

Fixed words, fixed meanings. Do not improvise synonyms in gates.

| Code | Means | Code | Means |
|---|---|---|---|
| `GO` | Approved, proceed | `NO-GO` | Not approved / not ready |
| `HOLD` | Pause, state kept, awaiting release | `ABORT` | Stop, run rollback/exit |
| `ESC:<who>` | Escalate with evidence | `BLK:<why>` | Blocked, named cause |
| `CLR` | Checked, no issue found | `UNK` | Not checked / not known |
| `RTN:<x>` | Return x to caller, then stop | `ACK` | Received and understood |

Standard phrases (use verbatim in reports):

```text
"Gate held: G/APPR:owner — awaiting GO."
"Evidence: <source, date>. Verdict: OK|FAIL|UNK."
"Blocked: <cause>. Need: <one thing>. Owner: <who>."
"Aborted at <step>. Rolled back: <what>. State: <now>."
```

## Limits and preflight

Every skill that can spend, fan out, retry, or loop declares limits
up front; hitting one is a gate, not a suggestion.

```text
LIM: fanout<=4  retries<=2  tier<=T3  scope=<in>  non-goals=<out>
PF:  [ ] goal+customer stated   EXPECT one line each
     [ ] proof named            EXPECT test|eval|metric
     [ ] gates listed           EXPECT G/* with owners
     [ ] rollback known         EXPECT cmd/steps, tested if cheap
PF FAIL -> grill|discovery, do not start build
```

## Examples: prose → compact

Prose: "Before merging, get the owner's approval, make sure CI is
green, and have someone other than the author review it. If CI
fails, fix it rather than merging anyway."

```text
merge: G/APPR:owner + G/EVID:CI-green + G/CHK:reviewer!=author
CI=FAIL -> fix -> re-CHK ; never merge-on-red
```

Prose: "Research in parallel with cheap models, synthesise with a
strong one, and don't show the client anything unchecked."

```text
scan(cheap)||scan(cheap)||scan(cheap) -> synth(strong) -> G/CHK -> OUT:client
!CAUT scan output != verdict
```

Prose: "If requirements are unclear, ask before building; small
reversible tasks may skip the full checklist if you say why."

```text
req=UNK -> grill BEFORE build
task=T0|T1 + reversible -> PF skip ALLOWED, log reason (G/AR)
```

## Readability guardrails

1. **Human-auditable:** a reader with this file can expand any line
   to plain English without guessing. If they must guess, rewrite.
2. **Expand on demand:** any `!WARN`, gate, or disputed line is
   expanded to full prose immediately on request — no arguing that
   the compact form "was clear enough."
3. **Full version wins:** where compact and prose disagree, prose
   governs and the compact line is fixed in the same change.
4. **Define locally:** a skill may add codes only in a `DEFS:` block
   at its top; undefined codes are errors, not shorthand.
5. **Compression test:** compact form should save real tokens
   (roughly a third or more) or it is just cryptic prose — revert.
6. **No hiding:** never compress away an owner, a limit, a kill
   criterion, or the reason for a gate. Those words are the point.
