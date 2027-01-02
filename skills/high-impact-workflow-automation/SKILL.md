---
name: high-impact-workflow-automation
description: Design, import, and run workflow automations (n8n-style graphs, webhooks, schedules, API glue) with a deterministic-vs-judgement boundary, idempotency, scoped credentials, approval nodes, and observability. Use when connecting systems, importing a template or community workflow library (strip keys, verify targets, never bulk-run unvetted), or automating a repeated process. Not for multi-agent decomposition, use high-impact-agent-orchestration; not for deep security vetting of a single tool, use high-impact-security; not for one-offs, do them directly.
---

# High-Impact Workflow Automation

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Automate only when all three hold: the process repeats, inputs are structured enough to validate, and failure is detectable. Draw the boundary before building: deterministic glue (fetch, transform, route, write) is fixed nodes with fixed logic; agent judgement (classify ambiguity, draft, summarise, decide exceptions) is a bounded step whose output is schema-checked before any downstream action touches the real world. A step needing judgement every run is not glue — do not hide an LLM call in a transform node and call it deterministic. Conversely, never spend tokens on arithmetic, formatting, deduplication, or lookups a node does exactly.

## Working rules

1. **Trigger/action design.** Name the trigger: webhook, schedule, poll, or manual. Validate payload shape at entry; reject malformed input loudly, never with a silent default. Each action node does one thing, inputs/outputs/side effects written down; a node that both decides and sends cannot be tested or retried safely.
2. **Idempotency first.** Every run carries a stable key (source event ID, or hash of canonical inputs). Writes check-before-act or upsert on it, so replays/retries yield the same end state, not duplicate invoices or emails. If the target cannot deduplicate, keep a processed-key ledger.
3. **Retries with a ceiling, then dead-letter.** Retry only transient failures (timeouts, 5xx, rate limits) with backoff/jitter, stated max attempts, total time budget. Permanent failures (4xx, auth, missing record) fail fast. Exhausted/permanent failures go to a dead-letter queue with original payload, error, and run ID — never dropped or retried forever. Replay is a deliberate gated action after the cause is fixed.
4. **Credential scoping.** One credential per workflow per system, least privilege: read-only where reads suffice, single-scope tokens where allowed, no personal admin keys. Store in the credential store/secret manager, never node fields, code nodes, or exported JSON. Revoking one workflow must not break the rest.
5. **Importing third-party workflows is importing code.** A library template is untrusted until read node by node. Before activating: strip/replace every embedded credential, token, and webhook URL; verify every endpoint, email, sheet, and channel ID is yours; read code nodes line by line; check for exfiltration shapes (unknown HTTP targets, base64 blobs, dynamic URLs from input); first run on sandbox data with sending nodes disabled. Popularity is not a safety signal.
6. **Human approval nodes.** Sending, publishing, spending, deleting, and client-facing writes pass approval unless that gate was explicitly earned away with evidence. Show the actual payload (recipient, amount, full text), expire after a stated window, default to no on timeout — silence is never consent. Log who approved what, when.
7. **Observability and alerting.** Log every run: run ID, trigger, idempotency key, per-node outcome, duration, cost. Alert on dead-letter arrivals, error spikes, and absence — a scheduled workflow that stops firing fails silently without a heartbeat/expected-run check. Alerts must reach a named human who can act; unread dashboards are not observability.
8. **Cost accounting.** Count executions, API calls, and tokens per run; state cost per successful outcome, not per attempt. Polling and per-item loops are the usual blow-ups: prefer webhooks, batch where possible, set a spend ceiling that pauses rather than billing through a bug. Automation costing more than the labour saved is a hobby — label it.
9. **When NOT to automate.** Skip low-volume/high-judgement work, processes still changing weekly (automation freezes the wrong version), unvalidatable inputs, and undetectable or irreversible failure. Sometimes the honest answer is a checklist and a reminder. Fragile automation fails at scale, at 3 a.m., silently.
10. **Template library discipline.** Keep your library small and owned: owner, purpose line, credentials by name (never value), test data, last-verified date. Version like code; promote via test run, not by editing live. Archive anything unrun for a quarter — thousands of unowned workflows are attack surface and maintenance debt, not an asset.
11. **Licence caution for fair-code tools.** Popular platforms are often fair-code/source-available, not open source: internal self-hosting is typically allowed, but offering it (or a similar hosted service) to clients, embedding it in a product, or reselling workflows may need a commercial licence. Read the actual licence before building a deliverable on it; "free to self-host" is not "free to sell."

## Gates — stop and get explicit approval

- Activating a workflow that sends, publishes, spends, deletes, or writes to client/production — naming workflow, targets, spend ceiling.
- Running an imported workflow on real credentials/data before rule-5 review completes.
- Removing an approval node, raising retry/spend ceilings, widening credential scope.
- Client-facing/resold offering on a fair-code tool before licence check.

## Verification

- Replay: same trigger twice → identical end state, no duplicates.
- Failure: transient retries OK; permanent lands in dead-letter intact; malformed rejected at entry.
- Approval: timeout → no action; real payload shown; decision logged.
- Silence: trigger disabled → absence alert fires.
- Cost per successful outcome vs manual baseline, reported either way.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-security | Credential scoping, imported-workflow vetting depth |
| high-impact-agent-orchestration | A judgement step grows into multi-agent work |
| high-impact-quality | Test design for replay/failure/approval cases |

## Worked example (hypothetical)

Input: automate lead form to CRM entry plus a welcome email. Decision: deterministic nodes validate, deduplicate with an idempotency key, and write the CRM record; judgement steps stay schema-checked, sending needs an approval node, failures dead-letter to a named owner, credentials are scoped. Bad: import a community workflow with broad keys and no dedupe. Output shape: process and manual baseline, deterministic/judgement boundary, trigger and actions, idempotency, failure path, credentials, approvals, observability, not-automated list.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: the documentation of the platform actually used — n8n documentation for triggers/webhooks, credentials and error workflows, plus its Sustainable Use License (fair-code, not open source) before any client or resale use; the target API's own docs, e.g. Stripe idempotent requests (docs.stripe.com) — key semantics and retention of the system being written to; OMG *Business Process Model and Notation* 2.0.2 (2014; also ISO/IEC 19510:2013) — portable process notation when the diagram must outlive one tool; JSON Schema (draft 2020-12, json-schema.org) — schema-checking judgement-step output before downstream actions; CloudEvents v1.0 (cloudevents.io) — event envelope whose source+id pair identifies duplicates. Books: Gregor Hohpe & Bobby Woolf, *Enterprise Integration Patterns* (2003) — Idempotent Receiver, Dead Letter Channel and Invalid Message Channel vocabulary; Michael T. Nygard, *Release It!* (2nd ed., 2018) — timeouts, fail-fast and circuit breakers at integration points, bounded retries.

## Output format

```text
Process: <name>, volume, manual baseline
Boundary: deterministic vs judgement steps (schema-checked)
Trigger + validation; Actions: node -> side effect
Idempotency: key + dedupe | Failure: retries -> dead-letter -> replay owner
Credentials: scope/storage/rotation | Approvals: actions, approver, timeout
Observability: log fields, alerts incl. absence | Cost/outcome vs manual, ceiling
Not automated: left manual, why
```

## Reel-refined rules: libraries, departments, master plans

- A library of 4,343 workflows is a catalogue, not 4,343 assets: value is the few you have read, stripped, tested, and own.
- "Agent departments" need plumbing: workflow + judgement steps + approval nodes + logbook + named owner, or it is a demo.
- A master plan is a sequence, not sprawl: one process end-to-end with proof (replay-safe, alerting, costed) before the next.
- Hands-free income claims need run logs, failure counts, approval records, cost per outcome — not canvas screenshots.
