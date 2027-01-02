---
name: high-impact-business-analysis
description: Turn stakeholder evidence into testable requirements — BRD/FRD, process and workflow mapping (AS-IS/TO-BE), business rules, field/role matrices, exception handling, and traceable UAT. Use for contradictory stakeholder requirements, "map how approvals actually work", FRD/spec writing, and resolving which rule governs. Not for roadmap, PRD prioritisation, milestones, or delivery, use high-impact-product-management; not for whether a feature should exist, use high-impact-feature-strategy; not for embedded client adoption delivery, use high-impact-forward-deployed.
---

# High-Impact Business Analysis

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[anti-rework](../../shared/anti-rework.md) (standing gate) · approval gates:
[fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours:
[product-management](../high-impact-product-management/SKILL.md) ·
[feature-strategy](../high-impact-feature-strategy/SKILL.md) ·
[forward-deployed](../high-impact-forward-deployed/SKILL.md) ·
[writing](../high-impact-writing/SKILL.md).

## First decision

Begin at the disputed business decision, not the requested screen or report.
Identify the evidence, the accountable authority, affected actions, and
exceptions. A requested report is usually a workaround for a decision nobody
owns or a handoff that loses information. Document an unresolved rule as open
and advance the unambiguous requirements around it — never silently pick a
side and write it as policy.

## Working rules

### 1. Establish scope and evidence

- Objective, actors, decision makers, source artifacts, business boundaries,
  systems of record, existing process, constraints. Record evidence,
  assumptions, decisions, and open questions separately.
- Inspect current sources, screens, and documents before asking. Clarify
  contradictions and consequential gaps; do not invent decisions, roles,
  rules, API availability, approvals, or regulatory requirements.

### 2. Elicit from the work, not just the workshop

- Interviews/workshops, observation of people doing the work, document and
  interface analysis, worked examples and scenarios.
- Ask who, what, why, when, where, how — normal path *and* exception: data
  owner/source, deadline, evidence produced. Separate stakeholder statements
  from analyst recommendations in the artifact itself.

### 3. Model AS-IS and TO-BE

- Goals, actors, trigger, pre/postconditions, handoffs, state machine,
  decisions, permissions, data flows, external dependencies, exceptions,
  recovery, audit. Happy-path-only flows are a failure mode, not a draft.
- Find root causes; compare options including no change and removing the
  process entirely. Digitising a broken process preserves the breakage at
  higher speed — ask whether it should exist before specifying it.

### 4. Specify testably, once

- Business objectives and requirements, functional behaviour, non-functional
  requirements, constraints, data fields and validation, role/access rules,
  integration contracts, state transitions, reporting, lifecycle, migration.
- One canonical rule table: each requirement has an actor, trigger, rule,
  outcome, and a test someone could run. Trace IDs to sources and to
  acceptance. Requirements unambiguous, necessary, feasible, consistent,
  testable — if two readers would build different behaviour, it is not done.
- Resolve the one rule that blocks everything else first; write it once and
  trace the rest to it. A decision table or worked example beats a long
  document for contested rules.

### 5. Validate and baseline

- Walk through with owners; resolve conflicts and ambiguity explicitly;
  verify edge cases, negative paths, reversals, partial completion, and what
  happens to records already in flight.
- Separate agreed/approved from proposed or open. Assess change impact on
  scope, time, systems, security, and test plan. No silent policy changes:
  a changed rule is a decision with an owner and a date.

### 6. Handoff and UAT

- Deliver the smallest sufficient artifact: BRD/FRD, process map, data
  dictionary, API mapping, RTM (requirements traceability matrix), acceptance
  scenarios and test data, responsibilities, dependencies, open decisions.
  Full specification only when asked or when risk demands it.
- Map business requirement → implementation area → UAT evidence. Never equate
  an existing screen or endpoint with a working end-to-end process.
- Consistent nomenclature and diagrams with clear actor/decision/transition
  semantics. Avoid bloated documents with duplicate rules; report limitations
  and decisions made without guidance.

### Failure modes

- Requirements transcribed from the loudest stakeholder; contradictions
  averaged into mush instead of resolved by the accountable authority.
- Exceptions, reversals, and in-flight records unspecified — discovered in
  production, where they cost most.
- Screen-first specification: fields defined, underlying decision and rule
  ownership never named.
- Traceability faked: UAT cases that test the happy path only, mapped to
  requirements they do not actually prove.

## Worked example

Input: "Finance and sales disagree on discount approval; write the FRD."
Decision path: disputed decision named (who may approve what discount, on
which margin basis); evidence gathered (current spreadsheet, last 50 deals,
policy doc); accountable authority identified (finance head). Output shape:
AS-IS map showing the losing handoff, decision table (role × discount band ×
margin floor → approve/escalate/reject, thresholds labelled as proposed
starting points until signed), exception rules (partial orders, reversals,
in-flight quotes grandfathered), field/role matrix, requirement IDs traced to
UAT scenarios incl. negative paths, open-items list with owners. Bad version:
FRD describing an approval screen with "manager approves" and no bands,
exceptions, or authority. Good version: the governing rule decided once,
testable, with disagreements visible until resolved.

## Gates

- Approval before: baselining requirements, changing an approved rule, or
  treating a proposed threshold/policy as confirmed.
- No requirement without actor/trigger/rule/outcome/test; no baseline with
  unresolved contradictions hidden inside it.
- Verify current legal/security facts against authoritative sources when
  relevant; distinguish guidance from confirmed business/legal policy. A rule
  touching tax, ledgers, or invoices needs finance review, not analyst fiat.

## Verification

- Each requirement testable as written; exceptions, reversals, partial
  completion, conflicting stakeholders, data ownership, in-flight records
  checked. Coverage traced requirement → implementation → UAT evidence.
- Walkthrough sign-off recorded (who, when, what version); open items carry
  owners and dates, not just question marks.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-product-management](../high-impact-product-management/SKILL.md) | Scope, priority, or sequencing is still undecided |
| [high-impact-feature-strategy](../high-impact-feature-strategy/SKILL.md) | The underlying feature may not deserve to exist |
| [high-impact-forward-deployed](../high-impact-forward-deployed/SKILL.md) | Requirements must be proven inside one client's live workflow |
| [high-impact-writing](../high-impact-writing/SKILL.md) | The artifact's clarity/structure is the deliverable problem |
| [high-impact-finance-ca](../high-impact-finance-ca/SKILL.md) | A rule touches tax, GST/TDS, ledgers, or invoices |
| high-impact-backend † | Must confirm what the system really does (indexed, no v2 folder) |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): observed process/records + governing rule-owner > standards > templates; naming a standard is not conforming to it — check current version live before any compliance claim. Official: IIBA, *A Guide to the Business Analysis Body of Knowledge (BABOK Guide)* v3 (2015) — elicitation, requirements life cycle/traceability, stakeholder/change structure; ISO/IEC/IEEE 29148:2018, *Requirements engineering* — well-formed/verifiable individual requirements and spec contents; OMG, *Business Process Model and Notation (BPMN)* 2.0.2 (2014) — unambiguous AS-IS/TO-BE process notation across teams. Books: Karl Wiegers & Joy Beatty, *Software Requirements* (3rd ed., 2013) — elicitation, business rules, testable requirements; Alistair Cockburn, *Writing Effective Use Cases* (2001) — actor/goal/exception-path structure when flows carry the risk. Cite the source actually used.

## Top 1% vs average

Average transcribes stakeholder asks into a BRD, contradictions buried; top 1% surfaces rule conflicts with a named governing owner and traces every requirement source -> test -> decision. Average happy-path flows, exceptions "handled by system"; top 1% exception/role/field matrices ARE the spec, UAT can fail each rule. Average AS-IS = org chart as told; top 1% AS-IS verified against records/observation, workarounds treated as requirements evidence.


## Output format

Disputed decision and accountable authority first. Then AS-IS/TO-BE (or rule
table) with actors, triggers, exceptions; requirement IDs with source and
UAT trace; agreed vs proposed vs open separated; change impact; open items
with owner/date; next step. Smallest sufficient artifact, named explicitly.
