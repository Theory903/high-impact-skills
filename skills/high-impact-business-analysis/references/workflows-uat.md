# Workflow, data, contracts, traceability and acceptance

## Process modeling

Model actors and boundaries, start/end event, main task, gateway conditions, parallel/async paths, timers, handoffs, failure and escalation. Use swimlane/process flow when role responsibility matters, sequence diagram when system interactions/order matters, state diagram/transition table for lifecycle, decision table for multi-condition rules, ER model/data dictionary for cardinality and data contracts. If using BPMN/UML, follow appropriate notation; don't mislabel informal flowcharts as formal models.

| State | Actor/event | Preconditions/permission | Next state | Side effect | Failure/recovery |
|---|---|---|---|---|---|

| Role | Object/operation | Scope (own/team/org/etc.) | Allow/deny and conditions | Source |
|---|---|---|---|---|

Never infer that a display role grants actual access; require explicit role authorization, object ownership and tenant boundary. Consider multiple roles, hierarchy, delegation, transfer of ownership, revocation, cross-tenant access, audit and historical behavior. Model decision precedence for conflicting rules.

## Data and integrations

| Field | Business meaning | Source of truth | Type/unit | Required/nullable/default | Validation/allowed values | Sensitivity/access | Output/mapping |
|---|---|---|---|---|---|---|---|

For each integration capture endpoint/event identity, producer/consumer, authentication, input/output, status/error, rate/timeouts, retry and idempotency, correlation, pagination, versioning, provenance, data mapping, failure recovery and external dependency. Do not invent actual API endpoints or claim available unless supplied/verified; use proposed contract labels. Preserve timezone/units/currency, ID uniqueness, null versus omission, source/derived distinction, PII and deletion.

## UAT and traceability

Acceptance criteria in testable Given/When/Then or equivalent. Cover valid, invalid, boundary, missing/no access, concurrency/duplicate or retry, timeout/partial failure, state transition, role/scope, empty data, reports, audit and persistence when relevant. Use representative safe fixtures. Include expected outcome, data/role setup, evidence, owner and status.

| Requirement ID | Rule / behavior | Acceptance test ID | Implementation area | Verification evidence | Status/decision |
|---|---|---|---|---|---|

Track coverage and contradictions, missing requirements and orphan features, priority, version/approval and changes. UAT plan: scope, participants, entry/exit criteria, environment/test data setup, scenario steps, expected result, issue severity/owner, retest and sign-off. Don't mark passed without execution. A spec can propose behavior and a prototype can illustrate it, but neither establishes production operation.
