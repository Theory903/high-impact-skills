# Browser traces and controlled comparisons

## PERF-A · Diagnose before editing
| Trace evidence | Candidate change | Countercheck |
|---|---|---|
| Independent requests issued serially | Start together inside the same authorization boundary | Confirm no dependency, quota or partial-failure regression |
| Critical image is discovered late | Make the correct size discoverable earlier | Verify network priority and bytes on mobile |
| Slow input with long main-thread tasks | Bound synchronous work or split expensive calculation | Measure keypress to next paint and stale result behavior |
| Growing memory after repeated navigation | Release listeners, workers, maps or retained data | Compare retained objects after repeating the same route sequence |
| Content moves when data arrives | Reserve accurate space | Inspect loading, empty and error states |

## PERF-B · Repeatable run
Record route, build mode, device/browser, network profile, dataset, cache state, metric, repeats and variation. Compare like for like. Example: 200 ms and 350 ms independent calls take about 550 ms in sequence versus an idealized 350 ms concurrent wait, ignoring overhead. This is an estimate of waiting time only. Verify with a real trace. Treat a single score or tiny sample as exploratory. Report field distributions by device class when available.

## PERF-C · Release drill
Run a critical journey against a production-like build with deterministic fixtures or authorized test data. Assert visible result and persistence, then retry with a failed request, narrow layout and keyboard. Prefer interaction-based waits. Inspect unexpected network and console errors. Redact sensitive traces. For React-specific hypotheses consult [Vercel's public skills](https://github.com/vercel-labs/agent-skills) and confirm against the installed version. A [Cloudflare incident report](https://blog.cloudflare.com/cloudflare-outage) links a deployment to a CPU spike. Apply that lesson by comparing resource metrics on a limited rollout and defining a rollback trigger.
