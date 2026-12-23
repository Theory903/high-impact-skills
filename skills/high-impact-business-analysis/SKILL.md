---
name: high-impact-business-analysis
description: "Convert stakeholder evidence into BRDs, FRDs, process maps, business rules, field mappings, role matrices and traceable UAT. Use to resolve contradictory requirements, model exceptions and specify testable system behavior. Not for roadmaps and delivery (use high-impact-product-management)."
---

# High-Impact Business Analysis

## First decision
Begin at the disputed business decision. Identify the evidence, accountable authority, affected actions and exceptions. Document an unresolved rule as open and advance the unambiguous requirements. See [Resolve policy conflicts and trace requirements](references/decision-guide.md) for edge cases and worked examples.

Translate evidence and stakeholder intent into a coherent, testable model of business behavior. This skill is standalone. Read [elicitation and requirements](references/requirements.md) and [workflows, data, traceability and UAT](references/workflows-uat.md). Never invent decisions, roles, rules, API availability, approvals or regulatory requirements. Verify current legal/security facts against appropriate authoritative sources when relevant; distinguish guidance from confirmed business/legal policy.

## Analysis path

1. **Establish scope:** define objective, actors, decision makers, source artifacts, business boundaries, systems of record, existing process and constraints. Record evidence, assumptions, decisions and open questions. Inspect current sources and context before asking; clarify contradictions and consequential gaps.
2. **Elicit:** interviews/workshops, observation, document/interface analysis, examples and scenarios. Ask who, what, why, when, where, how, normal and exception, data owner/source, deadline and evidence. Separate stakeholder statements from Analyst recommendations.
3. **Model AS-IS and TO-BE:** goals, actors, trigger, pre/postconditions, handoffs, state machine, decisions, permissions, data flows, external dependencies, exceptions, recovery and audit. Avoid happy-path-only flows. Identify root causes and opportunities, compare options including no change.
4. **Specify:** business objectives and requirements, functional behaviors, non-functional requirements, constraints, data fields and validation, role/access rules, integration contracts, state transitions, reporting, lifecycle and migration. Use one canonical rule table; trace IDs to sources and testable acceptance. Make requirements unambiguous, necessary, feasible, consistent and testable.
5. **Validate and baseline:** walkthrough with owners, resolve conflicts and ambiguity, verify edge cases/negative paths, trace requirement coverage. Separate agreed/approved from proposed or open. Assess change impact on scope, time, systems, security and test plan; avoid silent policy changes.
6. **Handoff and UAT:** deliver appropriate BRD/FRD/PRD/process/data dictionary/API mapping/RTM, acceptance scenarios and test data, responsibilities, dependencies and decisions. Map business requirement → implementation area → UAT evidence; never equate existing screen/endpoint with full working process.

Use simple, consistent nomenclature and diagrams with clear actor/decision/transition semantics. Avoid bloated documents with duplicate rules or unnecessary templates. If user wants a full specification, capture complete behavior with explicit unknowns; otherwise use smallest sufficient artifact. Report limitations and decisions made without guidance.
