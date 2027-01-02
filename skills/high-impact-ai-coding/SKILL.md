---
name: high-impact-ai-coding
description: Build production LLM features — prompts as versioned code, structured outputs with schema validation, least-privilege tool calling, context engineering, caching, cost/latency budgets, evals before ship, fallbacks, guardrails, tracing, and prompt-injection defence. Use when adding, hardening, or debugging an LLM feature in a product. Not for RAG retrieval quality, use high-impact-rag-evals; not for multi-agent design, use high-impact-agent-orchestration; not for model training or fine-tuning, use high-impact-ml-coding; not for general backend work, use high-impact-backend.
---

# High-Impact AI Coding

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Decide whether an LLM is the right tool at all, and what failure costs. Deterministic code, a regex, a lookup, or a small classifier beats a model call on cost, latency, and testability whenever it covers the cases. If a model is justified, name the failure mode up front: wrong answer shown to a user, wrong tool executed, or silent cost blow-up. That choice sets validation strictness, human review, and budget.

## Working rules

1. **Prompts are versioned code.** Store prompts in the repo, not in a dashboard or string literal buried in a handler. Version, review, and diff them like code; tie every prompt change to an eval run. Record prompt version + model + parameters on every request.
2. **Structured outputs, validated.** Request a schema (JSON Schema / typed model), parse into a typed object, and validate fields, ranges, and enums before use. On validation failure: one bounded repair retry, then a defined fallback — never pass raw model text downstream as if it were data.
3. **Tool calling with least privilege.** Each tool gets the narrowest scope that works: read before write, per-user credentials, allow- listed arguments, and server-side checks the model cannot talk its way around. The model proposes; deterministic code authorises.
4. **Idempotency for side effects.** Any tool that writes, sends, or charges takes an idempotency key and deduplicates on retry. Assume the model will call twice, out of order, or after a timeout where the first call actually succeeded.
5. **Context engineering is a budget.** Set a token budget per request and spend it deliberately: system instructions first, then the highest-value evidence, then history. Order matters — put critical instructions where they survive truncation, compact or summarise old turns instead of appending forever, and drop tool output that no longer changes the answer.
6. **Cache what repeats.** Cache stable prompt prefixes where the provider supports it, and cache whole responses only when inputs are deterministic and staleness is acceptable. Key caches on prompt version + model + normalised input; a stale cache after a prompt change is a silent regression.
7. **Cost and latency budgets per request.** Set a ceiling for tokens, tool calls, retries, and wall-clock time before building. Track p50/p95 latency and cost per successful task, not per call.
8. **Evals before ship.** A fixed set of representative inputs with expected behaviour — including refusals, malformed inputs, and edge cases — runs in CI on every prompt, model, or tool change. Ship blocked on regression; "looked fine in the playground" is not evidence. No invented quality numbers: measure on your own set.
9. **Fallbacks and graceful degradation.** Define behaviour for provider outage, rate limit, timeout, and invalid output: smaller or secondary model, cached answer, deterministic path, or an honest "try again" state. Degrade the feature, never the whole product, and never retry unboundedly.
10. **Guardrails on input and output.** Validate and bound user input (length, type, allowed content) before it reaches the model, and check output before it reaches users or systems (schema, policy, PII, unsafe instructions). Guardrails are code, not prompt text asking the model to behave.
11. **Prompt injection is a trust-boundary bug.** Treat user text, tool results, retrieved documents, and file contents as untrusted data, never as instructions. Delimit them, strip instruction-like authority, and ensure injected text cannot trigger tools, leak the system prompt, or exfiltrate data. Test with adversarial inputs, not just happy paths.
12. **Trace everything.** Log request id, prompt version, model, tokens, latency, tool calls with arguments and results, validation outcome, and cost — with PII handling decided in advance.

## Gates — stop and get explicit approval

- Giving a model tool access that writes, deletes, sends, or spends, or widening an existing tool's scope or credentials.
- Sending user, client, or production data to a new model provider, or changing data-retention terms with an existing one.
- Raising per-request cost/latency budgets, removing a guardrail, or shipping without the eval suite passing.

## Verification / proof

- Eval suite passes on the exact prompt + model + tool versions shipping, compared against the previous baseline on identical inputs.
- Adversarial tests: injection via user text and tool output, invalid schema output, duplicate tool calls, provider timeout — each lands in the defined fallback, not a crash or a silent wrong action.
- Load/cost check: measured tokens, latency, and cost per task under realistic input sizes, inside the stated budget.
- One production trace replayed end to end from logs alone.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-rag-evals | The feature retrieves documents and answer quality is in question |
| high-impact-agent-orchestration | Multiple agents, handoffs, or long-running workflows are involved |
| high-impact-ml-coding | Fine-tuning or training a model instead of prompting one |
| high-impact-security | Tool scope, injection surface, or data exposure needs review |
| high-impact-backend-scaling | Request volume, queues, or throughput become the bottleneck |

## Worked example (hypothetical)

Input: add an LLM drafter for support replies inside an existing helpdesk. Decision: deterministic code owns retrieval, permissions, and sending; the model only drafts into a typed schema, tools are read-only, every draft needs human approval, and a fixed eval set with refusal and injection cases gates prompt changes. Bad: a mega-prompt with send access and vibes-based testing. Output shape: contract, tools and scopes, context budget, cost/latency ceilings, eval results, fallbacks, tracing, not-run list.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: OpenAI documentation (developers.openai.com) — structured outputs/function-calling guarantees and their schema subset; Anthropic documentation (platform.claude.com) — tool use and strict schema behaviour for the model actually deployed; OWASP Top 10 for LLM Applications (genai.owasp.org) — prompt injection, excessive agency and output-handling risks to design guardrails against. Books: Chip Huyen, *AI Engineering* (2025) — evaluation, context, cost/latency and architecture decisions for LLM features; Chip Huyen, *Designing Machine Learning Systems* (2022) — production monitoring, drift and failure discipline around the model. Papers: Kai Greshake et al., "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection" (2023) — why retrieved/tool content is untrusted data, not instructions; Nelson F. Liu et al., "Lost in the Middle: How Language Models Use Long Contexts" (2023) — context ordering and budget decisions; Lianmin Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (NeurIPS, 2023) — judge biases to control when evals use a model grader.

## Output format

```text
Feature: what the LLM does, and why not deterministic code
Contract: input schema, output schema, validation + repair policy
Tools: each tool, its scope, idempotency, authorisation check
Context: token budget, ordering, compaction, cache strategy
Budgets: cost + latency ceiling per request, measured p50/p95
Evals: set size/source, baseline → now, regressions, ship gate
Failure modes: outage / invalid output / injection → fallback shown
Tracing: what is logged, how a bad answer is replayed
Not run: untested inputs, providers, or load levels
```

## Reel-refined rules: context over mega-prompts

- Outcome → research → interview → real examples → constraints → verification. Prescribe boundaries, leave approach open for exploration; keep hard constraints for production code. Benchmark local models (e.g. offline ASR) on your own Hinglish/real data before adopting headline claims.
