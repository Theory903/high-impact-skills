# Evidence for a release decision

## QA-A · Triage the first meaningful failure
Record revision, tool/runtime versions and failed step. Inspect the first causal error before downstream cancellations. Reproduce the exact command with matching configuration. Compare a known baseline in an isolated environment if available. Distinguish a product regression, nondeterminism, missing infrastructure, test bug and stale fixture. Rerunning until green hides flaky behavior. For intermittent failures capture order, seed, clock, concurrent resource and attempt count.

## QA-B · Choose a test that can fail for the right reason
| Change | Exercise | Evidence |
|---|---|---|
| Permission filter | Wrong tenant, no membership, mixed roles | Rows, count, pagination, detail and export agree with policy |
| Database transition | Real constraint violation and rollback | No partial row or event escapes |
| API client | Omitted vs null, unknown enum, non-JSON error | Useful error and recovery without corrupting cache |
| Worker | Duplicate delivery after commit | One durable effect, safe repeat acknowledgement |
| Browser | Failed request and retry | Visible recovery and persistent state after reload |

For a regression, show the new test failing on the old behavior when feasible. If an assertion could pass with the relevant code deleted, tighten it. Do not mutate a live environment to demonstrate a failure.

## QA-C · Example verdict
An earlier revision passed 911 tests. After edits, 31 selected tests passed and lint excluded E501. Report exactly those three facts. Full final suite and unrestricted lint remain unverified. Run them when feasible. Separate skipped, deselected, expected failures and unavailable dependencies. Never add exclusions to improve counts.

Use a compact record per consequential check with revision, command, scope, observed result and residual gap. Keep secrets out of logs and screenshots.
