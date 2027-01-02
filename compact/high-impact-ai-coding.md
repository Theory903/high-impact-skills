---
name: high-impact-ai-coding
source: ../skills/high-impact-ai-coding/SKILL.md
---
# high-impact-ai-coding (compact; full wins)
PURPOSE: production LLM features: versioned prompts, structured validated outputs, least-priv tools, context/caching, cost-latency budgets, evals pre-ship, fallbacks, guardrails, tracing, injection defence. USE: add|harden|debug LLM feature.
NOT-FOR: RAG retrieval->high-impact-rag-evals; multi-agent->high-impact-agent-orchestration; training/fine-tune->high-impact-ml-coding; general backend->high-impact-backend.
SHARED: reasoning-protocol, output-formats, fast-cheap-routing gates (../shared/).
LIM: per-req ceilings tokens/tool-calls/retries/wall-clock set BEFORE build; repair retries<=1 then fallback; never unbounded retry.
PF: [ ] LLM right tool? deterministic/regex/lookup/small-classifier covers? EXPECT prefer deterministic (cost/latency/testability)
    [ ] failure mode named: wrong-answer-user|wrong-tool|silent cost blow-up EXPECT sets validation/review/budget
1 prompts=versioned code in repo, !=dashboard|buried string; version/review/diff like code; prompt change=>eval run; log prompt-version+model+params every req.
2 structured out: schema(JSON Schema|typed), parse typed, validate fields/ranges/enums pre-use; FAIL->1 bounded repair->defined fallback; never raw model text downstream as data.
3 tools least-priv: narrowest scope, read>write, per-user creds, allow-listed args, server-side checks model cannot talk around. Model proposes; deterministic code authorises.
4 side-effect tools (write/send/charge): idempotency key+dedupe retry; assume model calls twice|out-of-order|post-timeout-success.
5 context=budget: token budget/req deliberate: system>highest-value evidence>history; critical instructions survive truncation; compact/summarise old turns, !=append forever; drop tool out no longer changing answer.
6 cache repeats: stable prompt prefixes if provider supports; whole-response ONLY deterministic inputs+staleness OK; key=prompt-version+model+normalised input. !CAUT stale cache post-prompt-change=silent regression.
7 budgets: track p50/p95 latency + cost/successful-task, !=per-call.
8 G/EVID evals before ship: fixed representative set incl refusals/malformed/edge, CI every prompt/model/tool change; regression=>ship BLK; playground != evidence; no invented quality numbers, measure own set.
9 fallbacks: provider outage/rate-limit/timeout/invalid-out -> smaller|secondary model|cached|deterministic|honest try-again; degrade feature != product.
10 guardrails code, !=prompt pleading: input validate/bound length/type/content pre-model; output check pre-user/system schema/policy/PII/unsafe.
11 !WARN injection=trust-boundary bug: user text/tool results/retrieved docs/files=untrusted data, !=instructions; delimit, strip instruction authority; injected text must not trigger tools|leak system prompt|exfiltrate; test adversarial, !=happy-path only.
12 trace all: req-id/prompt-version/model/tokens/latency/tool-calls args+results/validation/cost; PII handling decided in advance.
GATES !WARN G/APPR explicit: model tool access write/delete/send/spend or widen scope/creds; send user/client/prod data to new provider or change retention; raise cost/latency budgets, remove guardrail, ship w/o eval PASS.
CHK: [ ] eval PASS exact shipping prompt+model+tools vs prev baseline identical inputs
     [ ] adversarial: injection user+tool-out, invalid schema, duplicate tool, provider timeout EXPECT defined fallback, !=crash|silent wrong act
     [ ] load/cost measured tokens/latency/cost-per-task realistic sizes, inside budget
     [ ] 1 prod trace replayed end-to-end from logs alone
SUP: high-impact-rag-evals (retrieves docs, answer quality); high-impact-agent-orchestration (multi-agent/handoffs/long workflows); high-impact-ml-coding (fine-tune/train vs prompt); high-impact-security (tool scope/injection/data exposure); high-impact-backend-scaling (volume/queues/throughput bottleneck).
OUT: Feature+why-not-deterministic | Contract in/out schema, validation+repair | Tools scope/idempotency/auth-check | Context token-budget/order/compaction/cache | Budgets cost+latency ceiling, measured p50/p95 | Evals set size/source, baseline->now, regressions, ship gate | Failure modes outage/invalid/injection->fallback shown | Tracing logged, bad-answer replay | Not run untested inputs/providers/load.
EX: support-reply drafter -> code owns retrieval/permissions/send, model drafts to typed schema, read-only tools, human approval, eval set incl refusal/injection gates prompts; BAD mega-prompt+send access. OUT contract|tools|budgets|evals|fallbacks|tracing|not-run.
REEL-REFINED: Outcome → research → interview → real examples → constraints → verification. Prescribe boundaries, leave approach open for exploration; keep hard constraints for production code. Benchmark local models (e.g. offline ASR) on your own Hinglish/real data before adopting headline claims.
SRC: SKILL.md Source map (OpenAI/Anthropic docs/OWASP LLM Top 10 > Huyen x2 > Greshake/Liu/Zheng); hierarchy shared/source-of-truth.md — verify live, cite in output.
