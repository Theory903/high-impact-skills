---
name: high-impact-business-analysis
description: "Convert stakeholder evidence into BRDs, FRDs, process maps, business rules, field mappings, role matrices and traceable UAT. Use to resolve contradictory requirements, model exceptions and specify testable system behavior. Not for roadmaps and delivery (use high-impact-product-management)."
---

# High-Impact Business Analysis

## First decision
Begin at the disputed business decision. Identify the evidence, accountable authority, affected actions and exceptions. Document an unresolved rule as open and advance the unambiguous requirements. See [Resolve policy conflicts and trace requirements](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real process, source document, system screen and people who do the work before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** A requested screen or report is usually a workaround for a decision nobody owns or a handoff that loses information.

**Shortest path here:** Resolve the one rule that blocks everything else, write it once, and trace the rest to it. Use a decision table or a worked example before a long document.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Each requirement has an actor, trigger, rule, outcome and a test someone could run.
- **Senior, will it hold?** Exceptions, reversals, partial completion, conflicting stakeholders, data ownership, and what happens to records already in flight.
- **Staff, is it the right thing?** Should the process be removed instead of digitised? Who has authority to decide, and which rule will change next year?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-accounting` | A rule touches tax, ledgers or invoices |
| `high-impact-ux-design` | The flow needs screens or user testing |
| `high-impact-backend` | You must confirm what the system really does |
| `high-impact-product-management` | Scope or priority is still undecided |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Translate evidence and stakeholder intent into a coherent, testable model of business behavior. This skill is standalone. Read [elicitation and requirements](references/requirements.md) and [workflows, data, traceability and UAT](references/workflows-uat.md). Never invent decisions, roles, rules, API availability, approvals or regulatory requirements. Verify current legal/security facts against appropriate authoritative sources when relevant; distinguish guidance from confirmed business/legal policy.

## Analysis path

1. **Establish scope:** define objective, actors, decision makers, source artifacts, business boundaries, systems of record, existing process and constraints. Record evidence, assumptions, decisions and open questions. Inspect current sources and context before asking; clarify contradictions and consequential gaps.
2. **Elicit:** interviews/workshops, observation, document/interface analysis, examples and scenarios. Ask who, what, why, when, where, how, normal and exception, data owner/source, deadline and evidence. Separate stakeholder statements from Analyst recommendations.
3. **Model AS-IS and TO-BE:** goals, actors, trigger, pre/postconditions, handoffs, state machine, decisions, permissions, data flows, external dependencies, exceptions, recovery and audit. Avoid happy-path-only flows. Identify root causes and opportunities, compare options including no change.
4. **Specify:** business objectives and requirements, functional behaviors, non-functional requirements, constraints, data fields and validation, role/access rules, integration contracts, state transitions, reporting, lifecycle and migration. Use one canonical rule table; trace IDs to sources and testable acceptance. Make requirements unambiguous, necessary, feasible, consistent and testable.
5. **Validate and baseline:** walkthrough with owners, resolve conflicts and ambiguity, verify edge cases/negative paths, trace requirement coverage. Separate agreed/approved from proposed or open. Assess change impact on scope, time, systems, security and test plan; avoid silent policy changes.
6. **Handoff and UAT:** deliver appropriate BRD/FRD/PRD/process/data dictionary/API mapping/RTM, acceptance scenarios and test data, responsibilities, dependencies and decisions. Map business requirement → implementation area → UAT evidence; never equate existing screen/endpoint with full working process.

Use simple, consistent nomenclature and diagrams with clear actor/decision/transition semantics. Avoid bloated documents with duplicate rules or unnecessary templates. If user wants a full specification, capture complete behavior with explicit unknowns; otherwise use smallest sufficient artifact. Report limitations and decisions made without guidance.
