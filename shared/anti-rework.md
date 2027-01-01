# Anti-Rework: cut all rework, always

Standing rule for the whole pack. Rework — work redone because it
was wrong, misshaped, mistargeted, or unproven — is the tax every
other skill exists to cut. The router applies this as a gate before
work starts, not as a post-mortem after it fails. Prevention is
almost always cheaper than correction, and correction is cheaper
than defending wrong work.

## Rework taxonomy: name the cause

Every rework incident gets classified. Unnamed rework repeats;
named rework becomes a checklist item, template slot, eval case,
or rule.

| Cause | Shape | Prevention |
|---|---|---|
| Unclear requirements | Built the wrong thing, or right thing for wrong customer/outcome | Grill: customer, outcome, evidence, kill criteria before building |
| Wrong template/frame | Missing sections/decisions discovered late, inconsistent shape | Template-first framing, fill-check before build (high-impact-templates) |
| Missing reference | Reinvented a solved pattern, or copied a stale/anti-pattern | Reference-first: current best patterns, adapt not copy (high-impact-reference) |
| No eval/proof | Shipped on demo/vibes, failed in real use, redone under pressure | Evidence gate: tests, evals, metrics named before work starts |
| Style mismatch | Technically right, wrong voice/stack/shape for this user/client | User-memory style profile + soul; confirm load-bearing preferences |
| Unreviewed assumptions | Load-bearing assumption never stated, broke late | Assumptions labelled with check + blast radius; breaker/hard-truth pass |
| Wrong skill/lead | Specialist solved their slice, outcome still missed | Router sorting: one lead, bounded support, collision rules |
| Copy-paste divergence | Same code/text forked, fix applied to one copy only | Lazy-smart ladder: reuse/configure/extract, catalogue, no forks |
| Late feedback | Giant reveal, stakeholder/agent corrects everything at once | Small slices, draft PR/output early, checker ≠ builder |
| Stale memory/context | Acted on superseded preference, old price, dead decision | Provenance, supersession, review dates, graph-memory freshness |
| Gate skipped | Published/spent/merged/sent, then undone at higher cost | Approval gates on irreversibles, always |
| Scope creep | Work expanded silently until original outcome drowned | Non-goals written, lead owns scope, escalate on surprise |

## Prevention checklist — before starting

The router (or lead skill) runs this before consequential work.
Small, reversible, evidenced tasks skip it explicitly, with the
reason noted — the checklist prevents rework, it must not become
rework itself.

1. **Customer + outcome + evidence** stated in one line each.
   Cannot state them → grill or discovery first.
2. **Template/frame chosen** for recurring deliverables;
   fill-check passed, unknowns owned and dated.
3. **Reference checked** where a known pattern exists; adapted,
   licence-checked, failure cases read.
4. **Style/profile loaded:** user's stack, voice, format, soul
   constraints applied from memory, not re-asked.
5. **Assumptions listed** with how each is checked and what
   breaks if wrong; irreversible ones grilled.
6. **Proof defined:** test/eval/metric/sign-off that will close
   the loop, named now, not invented after.
7. **Reuse searched:** existing component/template/module/skill
   checked before building new (lazy-smart ladder).
8. **Gates identified:** merge/publish/spend/client/data moments
   and who approves them.
9. **Smallest slice first:** earliest feedback point planned —
   draft, spike, prototype, draft PR — before full build.
10. **Kill/rollback criteria** named: what stops this work, how
    it is undone, what the road not taken was.

## During work

- Build inside the frame; deviations logged with reasons.
- Checker ≠ builder at every proof point; cheap scans never
  become client/money/public output without strong check.
- Surface surprise early: blocked, contradictory evidence, scope
  creep → stop and report, do not improvise around it.
- Keep slices reviewable; commit/draft early and often
  ([git-workflow](git-workflow.md)).

## Rework log and retro

When rework happens anyway — it will — log it while it is fresh:

```text
Date / task:
What was redone:
Cause (taxonomy above):
Cost: time / money / trust
Prevention now added: checklist item / template slot / eval case / rule / memory correction
Owner + review date:
```

Retro rules:

- Every incident produces exactly one prevention artefact, or an
  explicit decision that the cause was genuinely unforeseeable.
- Prevention lands where it will fire next time: template slot,
  router checklist, routing eval case, style-profile correction,
  CI check, short-command default. A lesson in a chat log is not
  prevention.
- Edits become rules; failures become evals; rework becomes
  template. Review the log on cadence: repeat causes mean the
  prevention is not firing — fix the firing, not the people.
- No blame, full honesty: the log names causes and systems, not
  culprits. Hidden rework is the only unforgivable kind.

## Standing gate

The router treats anti-rework as a gate alongside evidence and
approval: consequential work does not start until the prevention
checklist passes or its skips are explicit and reasoned. Brevity,
short commands, fast/cheap routing, and auto dispatch never waive
it — they choose the smallest checklist that holds the floor.
