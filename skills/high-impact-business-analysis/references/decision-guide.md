# Resolve policy conflicts and trace requirements

## BA-A · Evidence hierarchy
Record source, date, scope, authority and supersession for each statement. A screen proves what was depicted, an API proves the exposed contract and a test demonstrates the exercised behavior. None by itself resolves intended policy. Ask the smallest question that resolves conflicting outcomes. Preserve the current access boundary while awaiting a decision.

## BA-B · Worked decision table
Illustrative onboarding rule: federated users enter the workspace without a password prompt during onboarding. A settings change has separate requirements.

| Case | Trigger | Expected behavior | Proof |
|---|---|---|---|
| R1 | Successful federated login during onboarding | Enter the workspace with no password interruption | UI test checks no blocking step and no optional prompt |
| R2 | User opens security settings later | Offer only capabilities allowed by verified account policy | Permission and account-state fixtures |
| R3 | Account status lookup fails | Avoid guessing password state, show recoverable status | Timeout and retry test |
| R4 | User changes organization | Reload applicable rights and clear old context | Isolated-session test |

Ask whether an optional reminder is allowed after onboarding only if the requested scope reaches that point. Do not extrapolate a rule for existing password users.

## BA-C · Trace in both directions
Map source → decision ID → workflow transition → actor and object scope → UI control and API field → validation/error → acceptance test → actual evidence. Check backwards for orphan controls, undocumented fields, uncovered exceptions and tests with no requirement. Include null/omitted, allowed transitions, duplicates, concurrency, timezone and audit events where applicable. When the policy changes, report affected rows and test IDs together.
