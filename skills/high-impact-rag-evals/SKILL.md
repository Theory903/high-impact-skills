---
name: high-impact-rag-evals
description: Measure and improve retrieval-augmented generation quality — gold Q&A sets, Recall@1/k, chunking and structure-aware retrieval, faithfulness/groundedness, and promptfoo/ragas-style CI evals. Use when building, tuning, or regression-testing a RAG pipeline or claiming it improved. Not for general agent workflow design, use high-impact-agent-orchestration; not for backend throughput scaling, use high-impact-backend-scaling; not for writing the product copy around a chatbot.
---

# High-Impact RAG Evals

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Name the failure first: retrieval (right chunk never surfaced), generation (right chunk,
wrong/ungrounded answer), corpus (answer absent). Different fixes. Never tune chunking + embeddings
+ prompts together.

## Working rules

1. **Gold set first.** Real questions (users/logs) + answering chunk(s) + reference answer; easy,
   hard, multi-hop, unanswerable. Version it; grow from production failures.
2. **Retrieval ≠ generation.** Recall@1, Recall@k, MRR when ordering matters. Fluent answer over
   wrong chunks = retrieval bug.
3. **Chunk with structure.** Respect headings/sections/tables/code; keep titles/context per chunk;
   test overlap/size as variables.
4. **One upgrade at a time:** hybrid keyword+vector, metadata filtering, query rewriting, reranking,
   parent/section expansion. Keep only if gold metrics move.
5. **Faithfulness.** Every claim supported by retrieved context (unsupported = failure, even if
   true); citations must support their sentence.
6. **"I don't know" behaviour.** Unanswerable/out-of-scope in gold set; measure refusal correctness.
7. **promptfoo/ragas-style CI** on every chunking/embedding/prompt/model change; thresholds fail the
   build. Spot-checks supplement, never replace.
8. **Distrust single judge scores** (variance, fluency/length bias): fixed rubrics, low temperature,
   multiple runs/agreement, human sample. Report variance.
9. **No invented benchmarks:** only numbers measured on this corpus/gold set; vendor/blog figures
   are hypotheses.

## Gates — stop and get explicit approval

- Sending client/production documents or questions to external eval
  tools, judges, or embedding APIs.
- Publishing benchmark claims, or using eval results in client-facing
  material, before human review of the gold set and method.
- Spending on large eval runs (judge calls, re-embedding a corpus)
  beyond the agreed budget.

## Verification

- Full gold set after each change vs baseline, identical questions/settings.
- Failures by category (retrieval/generation/corpus/refusal) with traces, not just aggregates.
- Eval sound: gold correct, no test leakage into prompts/tuning, rubric stable.

## Bring in support

Router approval gates apply (merge, publish, spend, client contact, access, data).

| Support skill | Call it when |
|---|---|
| high-impact-ai-coding | Feature integration |
| high-impact-data-science-hardcore | Eval statistics |

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Question: what change/failure was being tested
Gold set: size, source, coverage (incl. unanswerable), version
Retrieval: Recall@1, Recall@k, MRR — before → after
Generation: faithfulness, citation accuracy, refusal correctness
Judge method: rubric, runs, variance, human sample checked
Failures: counts by category + representative examples
Decision: keep / revert / next single variable to test
```
