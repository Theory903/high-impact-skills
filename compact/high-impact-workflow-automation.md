---
name: high-impact-workflow-automation
source: ../skills/high-impact-workflow-automation/SKILL.md
---
# high-impact-workflow-automation (compact; full wins)
PURPOSE: design/import/run workflow automations (n8n-style node graphs, webhooks, schedules, API glue): deterministic-vs-judgement boundary, idempotency, scoped credentials, approval nodes, observability. USE: connecting systems, importing template|community workflow library (strip keys, verify targets, never bulk-run unvetted), automating repeated process.
NOT-FOR: multi-agent decomposition->high-impact-agent-orchestration; deep third-party security vetting->high-impact-security; one-off manual task->direct.
SHARED: ../shared/reasoning-protocol.md, output-formats.md; gates fast-cheap-routing.md.
LIM: automate ONLY IF repeats+inputs validatable+failure detectable; retries bounded max+backoff+time-budget; spend ceiling pauses workflow; approval timeout=>NO.
PF: [ ] boundary drawn before build EXPECT deterministic nodes vs judgement steps listed
    [ ] manual baseline cost stated EXPECT volume+cost/outcome comparable
NORMAL boundary: deterministic glue (fetch/transform/route/write)=fixed nodes+fixed logic; agent judgement (classify ambiguity/draft/summarise/exceptions)=bounded step, output schema-checked BEFORE downstream real-world act. Judgement-every-run != glue; never hide LLM in transform node. Never spend tokens on arithmetic/format/dedupe/lookup nodes do exactly.
1 trigger precise: webhook|schedule|poll|manual; validate payload at entry, malformed=>reject loud, !=silent default. Action node=1 thing, inputs/outputs/side-effects written; decide+send same node=>untestable/unretryable.
2 idempotency first: stable key (source event ID|hash canonical inputs); writes check-before-act|upsert on key; replay/double-click/retry=>same end state, !=duplicate invoice/email/record. Target cannot dedupe=>local processed-key ledger.
3 retry ONLY transient (timeout/5xx/rate-limit), backoff+jitter, max attempts+time budget; permanent (4xx/auth/missing)=>fail fast. Exhausted|permanent=>dead-letter queue/table + original payload+error+run ID; never dropped, never retry-forever. Replay=gated deliberate act AFTER cause fixed.
4 !CAUT credentials: 1 per workflow per system, least-privilege (read-only if reads suffice, single-scope tokens), !=personal admin keys. Store=platform credential store|secret manager, NEVER node fields/code nodes/exported JSON. Revoke 1 workflow != break rest.
5 !WARN import third-party workflow = import code; library template untrusted until read node-by-node. BEFORE activate: strip/replace embedded credentials/tokens/webhook URLs; verify every endpoint/email/sheet/channel ID is yours; read code/function nodes line-by-line; hunt exfiltration shapes (unknown HTTP targets, base64 blobs, dynamic URLs from input); first run sandbox/test data, sending nodes disabled. Popularity != safety.
6 approval nodes: send|publish|spend|delete|client-facing write => G/APPR unless gate explicitly earned away with evidence. Approver sees actual payload (recipient/amount/full text); expiry window stated; timeout=>NO, silence != consent. Log who approved what+when.
7 observability: log every run (run ID/trigger/idempotency key/per-node outcome/duration/cost). Alert: dead-letter arrival, error-rate spike, AND absence (heartbeat/expected-run check; stopped schedule fails silent). Alert=>named human who can act; unread dashboard != observability.
8 cost: executions+API calls+tokens per run; report cost per successful outcome !=per attempt. Polling+per-item loops=usual blow-up: webhook>poll, batch API, spend ceiling pauses. Vs manual baseline; cost>labour saved=>hobby, label it.
9 NOT automate WHEN: low volume+high judgement; process changing weekly (freezes wrong version); inputs unvalidatable; failure undetectable|irreversible w/o review; honest answer=checklist+reminder. Fragile automation worse than manual: fails at scale, 3 a.m., silent.
10 template library small+owned: owner, purpose line, credentials by name !=value, test data, last-verified date. Version like code; promote via test run !=edit live. Unrun quarter=>delete/archive. Thousands unowned=attack surface+maintenance debt !=asset.
11 !CAUT fair-code licence: source-available !=open source; internal self-host typically OK, offering tool/hosted-similar to clients|embedding in product|reselling workflows may need commercial licence. Read actual licence BEFORE client deliverable/business on top; record verdict. "Free to self-host" != "free to sell."
GATES !WARN G/APPR explicit: activate send|publish|spend|delete|client/prod-write workflow (names workflow+targets+spend ceiling); run imported workflow on real credentials/data before rule-5 review DONE; remove/bypass approval node, raise retry/spend ceilings, widen credential scope; client-facing/resold offering on fair-code tool before licence checked.
CHK: [ ] replay same trigger x2 EXPECT identical end state, 0 duplicate side effects
     [ ] failure: transient=>retry OK; permanent=>dead-letter payload intact; malformed=>rejected entry
     [ ] approval timeout=>no act; approver saw real payload; decision logged
     [ ] silence: trigger disabled EXPECT absence alert fires
     [ ] cost/successful outcome vs manual baseline reported either way
SUP: high-impact-security (credential scope, import vetting depth); high-impact-agent-orchestration (judgement step=>multi-agent); high-impact-quality (replay/failure/approval test design).
OUT: Process+volume+manual baseline | Boundary deterministic vs judgement (schema-checked) | Trigger+validation, Actions node->side-effect | Idempotency key+dedupe | Failure retries->dead-letter->replay owner | Credentials scope/storage/rotation | Approval nodes+approver+timeout default | Observability log+alerts incl absence | Cost/outcome vs manual+ceiling | Not automated+why.
REEL-REFINED: 4,343-workflow library=catalogue !=assets; value=few read/stripped/tested/owned, rest=unreviewed code+others' endpoints. | Agent department=workflow+judgement steps+approval nodes+logbook+named human owner; without=demo. | Master plan=sequence !=sprawl: 1 process end-to-end with proof (replay-safe/alerting/costed) before next. | Hands-free income claims need run logs+failure counts+approval records+cost/outcome, !=canvas screenshots.
