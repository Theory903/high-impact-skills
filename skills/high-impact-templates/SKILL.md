---
name: high-impact-templates
description: Template-first framing to avoid rework — before drafting a PRD, design doc, campaign, pitch, report, code module or landing page, choose or build the template: slots, defaults, constraints, worked example and anti-example, fill-check before build, versioning and retirement. Use when the same deliverable recurs, when rework came from missing sections/decisions, or when a team/agent keeps producing inconsistent shapes. Not for one-off creative work where shape is the discovery, use high-impact-antialgorithm or design-taste; not for finding current best patterns, use high-impact-reference first, then template the winner; not for filling a template whose decisions are unmade, use high-impact-grilling.
---

# High-Impact Templates

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) · [quality-floor](../../shared/quality-floor.md) ·
[anti-rework](../../shared/anti-rework.md) ·
[high-impact-lazy-smart](../high-impact-lazy-smart/SKILL.md) (code/UI reuse). Template = decision
made once; most rework is a missing slot found late.

## First decision

Name deliverable, consumer, last rework pain (missing section/unmade
decision/format/audience/unverifiable claim). Genuinely one-off/exploratory? Skip the template.

## Template-first workflow

1. **Library first.** Exists? Use + note version. Near-fit? Adapt, record deviation; repeated
   deviation = fix template, not instances.
2. **No template: frame before content** — sections, order, decision each forces; agree/grill frame
   before prose/code.
3. **Fill-check before build:** required slots filled or unknown/blocked with owner + date.
4. **Build inside the frame;** deviate only with stated reason, logged for next version.
5. **Review against anti-examples** (known failure shapes) pre-ship.
6. **Retro:** every rework incident → slot/constraint/default/anti-example in next version.

## Template anatomy



- **Purpose + consumer:** who, what decision it feeds.
- **Slots:** name, type, required/optional, question answered. Unfillable slot = grilling question;
  surface early.
- **Defaults:** pre-filled common case; defaults are decisions — record why.
- **Constraints:** length, format, evidence, approval gates,
  banned content, quality floor per section.
- **Worked example:** one real, good instance.
- **Anti-example:** one real failure shape, defect named.
- **Version + owner + review date.**

## Template library by deliverable

Minimum slots; extend per domain, never below the decision supported.

| Deliverable | Must-have slots |
|---|---|
| PRD | Customer + problem evidence, outcome metric, scope in/out, alternatives rejected, risks, launch/measure plan |
| Design doc | Forces, options compared, chosen design, failure modes, rollout/rollback, cost, revisit trigger |
| Campaign | ICP, offer, message, channel, budget + KILL rule, tracking, consent basis, approval gate |
| Pitch | Claim, evidence, market, why now, ask, use of funds, risks stated honestly |
| Report | Question, method, findings with evidence, uncertainty, decision/next action |
| Code module | Interface contract, invariants, error behaviour, tests, observability, ownership |
| Landing page | Audience, promise, proof, objection handling, single CTA, tracking, consent |
| Subagent brief | Outcome, context, constraints, evidence required, stop rules, output schema |
| Decision record | Problem, options, road not taken, chosen path, reversal triggers, owner, date |

## Versioning and retirement

- Version like code: changelog, breaking vs additive, instances cite version used.
- Additive slot = minor; removed/renamed slot or new gate = major (migrate or grandfather explicitly).
- Retire when deviations > conforming uses, consumer gone, or better pattern wins. Archive, never
  silently delete.

## When a template hurts

- Exploratory/creative work where form is the finding.
- Template longer than the deliverable it frames.
- Theatre-filled slots; a slot changing no decision gets deleted.
- One template forced across unlike audiences; split by consumer.
- Template as approval bypass: filled form ≠ evidence; grounding still applies.

## Gates — stop and get explicit approval

- Mandating a template across a team/client deliverables.
- Template changes that alter compliance, finance, legal or
  client-facing content requirements.
- Publishing a template library externally (licence/attribution
  check on any borrowed structure).

## Verification

- Frame agreed before content/build started.
- Fill-check passed: no empty required slots, unknowns owned/dated.
- Worked example and anti-example present and current.
- Deviations logged; recurring deviation folded into next version.
- Version, owner, review date on the template itself.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-reference | Choosing which pattern the template should encode |
| high-impact-grilling | Slots hide unmade/irreversible decisions |
| high-impact-grounding | Filled claims need evidence audit |
| high-impact-quality-floor / benchmark | Template output quality is in doubt |
| high-impact-roles | Template ownership/RACI across a team |

## Worked example (hypothetical)

Input: client reports keep returning for missing risks and next actions. Decision: frame before content — build the report template with required slots for question, method, findings, uncertainty, and decision, plus one worked example and one anti-example, then fill-check before drafting. Bad: remind everyone to "be thorough" each time. Output shape: deliverable and consumer, template name and version, slots in order, defaults and constraints, example pointers, fill-check result, build order.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Honest scope: no standard governs deliverable templates generally; slot sets here are pack practice, corrected by rework retros and pack evals, on these foundations. Practitioner frameworks first: Daniele Procida's Diátaxis (diataxis.fr) — split templates by consumer need (tutorial/how-to/reference/explanation) instead of forcing one shape; Michael Nygard, "Documenting Architecture Decisions" (2011), and the ADR/MADR templates (adr.github.io) — the decision-record slots and supersede-don't-edit versioning. Books: Christopher Alexander et al., *A Pattern Language* (1977) — named recurring solutions with forces and context; Erich Gamma, Richard Helm, Ralph Johnson & John Vlissides, *Design Patterns* (1994) — pattern anatomy (intent, forces, consequences) behind slot/constraint/example structure; Atul Gawande, *The Checklist Manifesto* (2009) — fill-checks for steps experts skip under load. Papers: Alex B. Haynes et al., "A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population" (*New England Journal of Medicine*, 2009) — measured proof a short fixed checklist changes outcomes, and the bar a template must clear to justify its friction.

## Output format

```text
Deliverable + consumer: what, for whom, decision it feeds
Template: name + version (existing / new / adapted, deviation noted)
Frame: sections/slots in order, required vs optional
Defaults + constraints: pre-filled decisions, gates, quality floor
Example / anti-example: pointers, defect named
Fill-check: slots filled, unknowns with owner + date
Build order: what fills first, what blocks
Next: version/retro trigger, review date
```
