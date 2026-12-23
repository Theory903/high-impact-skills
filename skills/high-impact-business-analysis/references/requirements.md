# Elicitation and requirements decision dictionary

## Choose the right artifact

| Need | Artifact | Focus |
|---|---|---|
| Business purpose and scope | BRD | Goals, benefits, actors, scope/non-goals, constraints |
| Desired product outcomes | PRD / product requirements | User problems, metrics, feature scope, requirements, acceptance |
| Detailed behavior | FRD / functional specification | Actors, flows, rules, data, validations, errors, states |
| Technical constraints or implementation | TRD / technical requirements | Existing architecture/contracts, interfaces, NFRs; verify feasibility with engineering |
| Quality/operational requirements | NFR matrix | Measurable performance, availability, access, audit, accessibility, privacy, support, DR |
| Stakeholder uncertainty | Interview/workshop, observation, document analysis | Neutral prompts, findings, source, unresolved questions |
| Alternatives | Fit-gap, impact or cost-benefit analysis | Existing vs required, gap, options, effort/risk/owner, evidence |
| Roles and responsibility | RACI, persona/role, RBAC matrix | Separate workflow responsibility from authorization |
| User behavior | Story/use case/task flow | Actor, purpose, actual steps, branches, acceptance |
| Rules and exceptions | Decision table, transition matrix | Condition(s), outcome/error, permission, owner/source |
| Vocabulary | Glossary/domain model | Canonical terms, synonyms, IDs and relationships |
| Data | Data dictionary, mapping, ER conceptual model | Source, type/unit, null/default, validation, lifecycle, sensitivity |
| Scope and coverage | RTM | Source requirement → business rule/flow → implementation → test → evidence |

## Requirements quality

Use unique stable IDs appropriate to existing conventions, e.g. BR-001, FR-001, NFR-001, RULE-001, UAT-001. Write observable statements: actor/system, trigger, required result, constraints and failure behavior. Avoid vague “robust”, “fast”, “user-friendly” without acceptance metric or test. Distinguish required, optional, conditional, excluded, assumption, constraint, policy and implementation proposal. No invented priorities or approvals.

| ID | Source/owner | Requirement and rationale | Priority/status | Acceptance and dependency |
|---|---|---|---|---|

Elicitation checklist: users/personas and actual role codes, scope, countries/timezones, entry/exit, owner/direct/reporting relationships, permissions, delegation, conflict resolution, state and transition, mandatory fields, duplicate/invalid data, business clocks/SLAs, asynchronous effects and failures, notifications, retry/idempotency, audit history, reporting, data retention/deletion, system of record, tenant isolation, external dependencies, migration and approval. Apply only relevant dimensions.

NFRs: define workload/measurement window, p95 latency/throughput if provided, capacity, uptime/recovery objective, RPO/RTO, security/identity/least privilege, privacy/retention, accessibility, observability and audit, browser/device, localization, maintainability/compatibility. If target unknown mark TBD with owner and decision; don't manufacture hard thresholds.
