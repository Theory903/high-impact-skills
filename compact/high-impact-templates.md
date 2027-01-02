---
name: high-impact-templates
source: ../skills/high-impact-templates/SKILL.md
---
# high-impact-templates (compact)
>NOTE Full prose wins. Shared: reasoning-protocol, output-formats, quality-floor, anti-rework; high-impact-lazy-smart=code/UI reuse. Template=decision made once; most rework=missing slot found late.
USE: template-first before PRD/design doc/campaign/pitch/report/code module/landing page: slots/defaults/constraints/worked example/anti-example, fill-check, versioning/retirement. Recurring deliverable, rework from missing sections/decisions, inconsistent shapes.
NOT: one-off creative, shape=discovery -> high-impact-antialgorithm|design-taste; finding best patterns -> high-impact-reference first, then template winner; filling template, decisions unmade -> high-impact-grilling.
LIM: scope=recurring deliverables; mandating team/client-wide, compliance/finance/legal/client-facing changes, external publish -> G/APPR.
PF: [ ] deliverable+consumer named EXPECT what, for whom
    [ ] last rework pain EXPECT missing section|unmade decision|format|audience|unverifiable claim
    [ ] IF genuinely one-off/exploratory EXPECT skip template
NORMAL:
1. Library first: exists -> use+note version; near-fit -> adapt, record deviation; repeated deviation -> fix template not instances.
2. No template: frame before content (sections/order/decision each forces); agree|grill frame BEFORE prose/code.
3. Fill-check before build: required slots filled|unknown/blocked+owner+date. G/AR.
4. Build inside frame; deviate only stated reason, logged next version.
5. Review vs anti-examples (known failure shapes) pre-ship.
6. Retro: every rework incident -> slot|constraint|default|anti-example next version.
ANATOMY: Purpose+consumer (who, decision fed); Slots (name/type/required-optional/question answered; unfillable=grilling question, surface early); Defaults (common case pre-filled; defaults=decisions, record why); Constraints (length/format/evidence/approval gates/banned content/quality floor/section); Worked example (1 real good); Anti-example (1 real failure, defect named); Version+owner+review date.
LIBRARY min slots (extend/domain, never below decision supported):
PRD: customer+problem evidence, outcome metric, scope in/out, alternatives rejected, risks, launch/measure plan.
Design doc: forces, options compared, chosen design, failure modes, rollout/rollback, cost, revisit trigger.
Campaign: ICP, offer, message, channel, budget+KILL rule, tracking, consent basis, approval gate.
Pitch: claim, evidence, market, why now, ask, use of funds, risks honest.
Report: question, method, findings+evidence, uncertainty, decision/next action.
Code module: interface contract, invariants, error behaviour, tests, observability, ownership.
Landing page: audience, promise, proof, objection handling, single CTA, tracking, consent.
Subagent brief: outcome, context, constraints, evidence required, stop rules, output schema.
Decision record: problem, options, road not taken, chosen path, reversal triggers, owner, date.
VERSION: like code, changelog, breaking vs additive, instances cite version. Additive slot=minor; removed/renamed slot|new gate=major (migrate|grandfather explicit). Retire IF deviations>conforming|consumer gone|better pattern wins; archive, never silently delete.
!CAUT Hurts IF: exploratory/creative (form=finding); template>deliverable; theatre-filled slots (slot changing no decision -> delete); 1 template across unlike audiences (split/consumer); template as approval bypass (filled form != evidence; grounding applies).
GATES G/APPR: mandating across team/client; changes altering compliance/finance/legal/client-facing requirements; publishing library externally (licence/attribution check borrowed structure).
CHK: [ ] frame agreed BEFORE content/build; [ ] fill-check passed, unknowns owned/dated; [ ] worked+anti-example present/current; [ ] deviations logged, recurring folded next version; [ ] version/owner/review date on template.
SUP: high-impact-reference=pattern to encode; high-impact-grilling=slots hide unmade/irreversible decisions; high-impact-grounding=filled claims evidence audit; high-impact-quality-floor/benchmark=output quality doubt; high-impact-roles=ownership/RACI.
OUT: Deliverable+consumer what/for whom/decision; Template name+version existing|new|adapted, deviation; Frame sections/slots order required vs optional; Defaults+constraints pre-filled/gates/quality floor; Example/anti-example pointers, defect; Fill-check filled, unknowns owner+date; Build order first/blockers; Next version/retro trigger, review date.
EX: client reports returned missing risks/next-actions -> frame first: template slots question/method/findings/uncertainty/decision + worked example + anti-example, fill-check pre-draft; BAD remind "be thorough". OUT deliverable/consumer|template+version|slots|defaults/constraints|examples|fill-check|build-order.
SRC: SKILL.md Source map (pack retros/evals for slot sets; Diataxis/Nygard ADR > Alexander/Gamma et al./Gawande > Haynes et al. NEJM 2009); hierarchy shared/source-of-truth.md — verify live, cite in output.
