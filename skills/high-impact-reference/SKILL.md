---
name: high-impact-reference
description: Reference-first pattern finding for every role and skill — before building or deciding, search the web for current best patterns in official docs, research papers, standards, pattern catalogues and reputable engineering/practice sources; extract each pattern as problem, forces, solution, consequences and known uses; compare 2–3 candidates; adapt, never copy; check licence and attribution; cite every borrowed claim; flag stale or conflicting guidance; then harden the idea with anti-pattern and failure-case checks and a decision record. Use when starting anything non-trivial, choosing an architecture, design, process or playbook — including confirming the proven standard default (e.g. auth) instead of diverging — or when an idea needs real-world hardening. Not for open-ended evidence research on a question, use high-impact-research; not for auditing a finished draft's claims, use high-impact-grounding; not for copying a competitor's implementation, adapt patterns only.
---

# High-Impact Reference

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[reference-sources](../../shared/reference-sources.md) ·
[source-of-truth](../../shared/source-of-truth.md) (canonical hierarchy + enforcement gate).
Research = "what is true?"; reference =
"what pattern fits my forces?" Borrow the shape, never text/code/assets without licence.

## First decision

Name what is being built/decided and its forces (scale, latency, budget, team, compliance, deadline,
reversibility) — a pattern without forces is fashion. Small, reversible, well-understood? Skip the
search.

## Reference-first workflow

1. **Frame it.** "How do teams like mine handle X under forces F?" Forces first; they filter every
   candidate.
2. **Source hierarchy** ([source-of-truth](../../shared/source-of-truth.md)): primary/official
   docs & standards; peer-reviewed/academic (preprints labelled, not peer-reviewed); canonical
   books/pattern catalogues/reference architectures; reputable practitioner writing with
   production detail (vendor material labelled, incentive shown); blogs/forums/social only as
   leads. Official docs first for APIs/laws/prices. Per-domain starts:
   [reference-sources](../../shared/reference-sources.md).
3. **Recency/version.** Record date, version, current-tooling fit. Fast areas (AI frameworks, APIs,
   tax/company law) expire in months; flag undatable guidance.
4. **Canonical form per candidate:** problem, forces/context, solution shape,
   consequences/trade-offs, known uses, admitted failure modes. Can't state it = slogan.
5. **Compare 2–3 minimum** on force-fit, ops cost, team skill, reversibility, evidence; include
   "simple thing / do nothing" when honest.
6. **Adapt, don't copy.** Restate in your architecture/naming/constraints. Licence/attribution check
   on reused code/diagrams/text/data; unknown licence = idea only, say so.
7. **Cite borrowed claims** (source, date/version, link); separate "source says" / "I infer" /
   "untested here".
8. **Flag stale/conflicting guidance:** show both, weigh tier/recency/production evidence, state
   which you follow and what would change it.
9. **Stop at saturation or deadline** (step-1 budget); state which.
10. **Enforcement:** label borrowed claims verified / plausible / unproven; never invent
    citations, DOIs, quotes, page numbers, or editions; volatile facts (API/law/price/version)
    re-verified live and dated; thin/contested guidance and counter-evidence (documented
    failures) shown, with what would change the choice. High stakes + pattern resting on
    blogs/social, vendor-only, or no source = stop: grill the forces/owner or bring in
    high-impact-grounding to audit citations; adopt only as plausible/unproven + spike, never
    as proven.

## Per-role reference map

First look per role; full list: [reference-sources](../../shared/reference-sources.md).

| Role | Pattern sources first | Typical pattern questions |
|---|---|---|
| CEO | Strategy/management journals, founder post-mortems, board governance codes | Org design, capital allocation, market entry |
| CTO | Reference architectures, standards, engineering blogs at scale, papers | Architecture, platform, build-vs-buy, tech radar |
| CMO | Platform official docs, measurement standards, growth case studies with numbers | Channel playbooks, attribution, creative testing |
| COO | Operations standards, process pattern catalogues, reliability literature | Workflow design, capacity, quality systems |
| CFO | Accounting standards, regulator guidance, treasury/risk frameworks | Controls, forecasting, working capital |
| CPO | Product practice literature, UX research repositories, platform HIGs | Discovery, roadmapping, onboarding patterns |
| CHRO | Employment law sources, org-design research, compensation surveys | Hiring, levelling, performance systems |
| Engineering | Official docs, RFCs/standards, pattern catalogues, papers, post-mortems | APIs, data, queues, caching, security |
| Product | Research repositories, analytics references, experiment literature | Funnels, pricing pages, retention loops |
| Design | Platform design guidelines, accessibility standards, pattern libraries | Navigation, forms, empty/error states |
| Data / ML | Papers, benchmark suites, dataset cards, reproducibility checklists | Modelling, evals, feature pipelines |
| Marketing | Ad/search platform docs, SEO references, consent/privacy guidance | Campaigns, landing pages, lifecycle email |
| Sales | CRM/vendor playbooks labelled as such, negotiation research | Pipeline stages, qualification, pricing calls |
| Finance (CFA/CA/CS) | CFA Institute material, ICAI/Ind AS, Companies Act and MCA sources | Valuation, audit, compliance calendars |

Decision owner owns the search; support checks forces/failure modes, not taste.

## Hardening an idea with patterns

1. **Pattern match.** Instance of which known pattern? None = novelty, higher evidence bar.
2. **Anti-pattern check.** Test against domain anti-patterns: known failure shape, new name?
3. **Documented failures** (post-mortems, limitations, "when not to use"): do your forces trigger them?
4. **Spike:** smallest kill-test (load/data shape, behaviour, unit cost), time-boxed; must be able
   to fail.
5. **Decision record** (one page): problem, forces, candidates, chosen + adaptation, consequences,
   sources, revisit trigger.

## Search query recipes

Adapt, with current year and version where relevant:

- Architecture: `"<problem>" reference architecture`, `"<pattern>
  vs <pattern>" trade-offs`, `site:<vendor docs> <feature> limits`
- Papers: `"<technique>" benchmark`, `"<method>" limitations`,
  arXiv/ACM/IEEE title search, then follow citations forward.
- Practice: `"<company> engineering" <system> postmortem`,
  `"<pattern>" "when not to use"`, `"<tool>" migration guide`
- Design: `"<component>" pattern accessibility`,
  platform guideline name + component.
- Business: `"<playbook>" case study numbers`, `"<metric>"
  definition standard`, regulator/standard body + topic.
- Failure-first: `"<pattern>" failed`, `"<approach>" anti-pattern`,
  `"<tool>" outage postmortem`.

Always one failure-first query; success-only results = marketing.

## Gates — stop and get explicit approval

- Paying for papers, reports, datasets or database access.
- Reusing code, text, diagrams or data whose licence is unknown
  or restrictive.
- Adopting a pattern that changes spend, architecture, compliance
  posture or client-facing behaviour beyond the agreed scope.
- Sending reference findings to a client as final advice,
  especially finance, tax, legal or medical domains.

## Verification

- Every candidate pattern stated in canonical form with forces.
- At least 2–3 candidates compared, or a stated reason why not.
- Dates/versions recorded; stale guidance flagged, not silently used.
- Licence/attribution checked for anything reused.
- One failure-first search run and its findings addressed.
- Borrowed claims cited; inference and untested parts labelled.
- Citations verified to exist and support their claims (checker ≠ author where stakes are high); strength labelled per claim.
- Decision record written with a revisit trigger.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-research | The question is evidence about the world, not pattern choice |
| high-impact-grounding | Borrowed claims in a draft need auditing |
| high-impact-breaker | The chosen pattern needs pre-mortem / kill criteria |
| high-impact-system-design-hardcore | Pattern choice becomes capacity/consistency design |
| high-impact-grilling | Forces or outcome are contested or unmeasurable |
| high-impact-unique-algorithm | Deliberately diverging from the standard pattern |

## Worked example (hypothetical)

Input: design idempotent payment retries from scratch. Decision: search official docs and standards first, compare two or three proven patterns on forces — duplicate delivery, ordering, audit — adapt the winner to local constraints, and spike the smallest kill-test before committing. Bad: invent a retry scheme, or copy a blog recipe unchecked. Output shape: pattern chosen and adaptation, problem and forces, candidates compared with dated sources, anti-pattern check, spike result, citations, next step.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Honest scope: this is a meta skill — primary sources for any given decision are that domain's official docs/standards and papers (per [reference-sources](../../shared/reference-sources.md)), plus this pack's own evals for whether the workflow routes and hardens correctly; the external works below are foundations for pattern form, not evidence a pattern fits your forces. Official first: SPDX License List (spdx.org/licenses) — identifying a licence before reusing code/text/diagrams. Books: Christopher Alexander, Sara Ishikawa & Murray Silverstein, *A Pattern Language* (1977) — problem/context/forces/solution canonical form; Erich Gamma, Richard Helm, Ralph Johnson & John Vlissides, *Design Patterns* (1994) — consequences and applicability stated per pattern; Frank Buschmann et al., *Pattern-Oriented Software Architecture, Volume 1: A System of Patterns* (1996) — architectural patterns and pattern systems; Martin Fowler, *Patterns of Enterprise Application Architecture* (2002) — catalogue vocabulary for enterprise decisions. Practitioner: Michael Nygard, "Documenting Architecture Decisions" (2011) — the short decision-record format and revisit logic. No paper tier is claimed for the meta method itself; papers enter per domain question.

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Decision: pattern chosen (adapted how), in one or two sentences
Problem + forces: what must hold, constraints that filter patterns
Candidates compared: pattern | source (tier, date) | strength | fit to forces | cost/risk
Anti-pattern + failure check: known failure shapes tested, result
Adaptation: what changes for our context; licence/attribution notes
Stale/conflicting guidance: flagged, and how weighed
Spike: smallest kill-test, time-box, pass/fail signal
Sources: cited links with accessed dates
Next: decision record location, revisit trigger
```
