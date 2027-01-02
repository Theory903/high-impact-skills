---
name: high-impact-rag-evals
description: Measure retrieval-augmented generation quality — gold Q&A sets, Recall@1/k, faithfulness/groundedness, and promptfoo/ragas-style CI evals. Use when regression-testing a RAG pipeline or claiming it improved. Not for designing chunking/retrieval, use high-impact-retrieval-architecture; Not for general agent workflow design, use high-impact-agent-orchestration; not for backend throughput scaling, use high-impact-backend-scaling; not for writing the product copy around a chatbot.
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

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official/tool docs first: Ragas documentation — current metric definitions (faithfulness, context precision/recall) before implementing them; promptfoo documentation — assertion/CI wiring for regression gates; vendor/tool claims prove capability only, never quality on your corpus. Books: Christopher D. Manning, Prabhakar Raghavan & Hinrich Schütze, *Introduction to Information Retrieval* (2008) — Recall@k/MRR and test-collection discipline; Chip Huyen, *AI Engineering* (2025) — evaluation loops for foundation-model applications. Papers: Es et al., "RAGAS: Automated Evaluation of Retrieval Augmented Generation" (2023) — reference-free faithfulness/relevance decomposition; Lianmin Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (2023) — judge agreement plus position/verbosity/self-enhancement bias, so human samples and variance; Saad-Falcon et al., "ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems" (2023) — human-labelled validation of automated judges; Nandan Thakur et al., "BEIR: A Heterogenous Benchmark for Zero-shot Evaluation of Information Retrieval Models" (2021) — public benchmarks do not transfer automatically, gold set on your corpus decides.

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

## Failure-mode taxonomy (diagnose before tuning)

| Symptom in trace | Likely layer | First test, not first fix |
|---|---|---|
| Answering chunk absent from top-k | Retrieval / chunking / corpus | Search corpus manually for the answer text; absent = corpus, present-but-unranked = retrieval |
| Right chunk present, answer adds facts not in it | Generation | Re-run with extractive-only prompt; if additions persist, prompt/model, not retriever |
| Right chunk ranked below near-duplicate stale chunks | Corpus hygiene / metadata | Check versions/dates; add metadata filter or dedupe before touching embeddings |
| Correct for exact terms, fails paraphrases (or reverse) | Retrieval mismatch | Compare keyword-only vs vector-only Recall@k on the same slice; hybrid only if each wins somewhere |
| Multi-hop question answers half | Chunking / context assembly | Check whether both evidence chunks fit retrieved set; parent expansion or larger k, measured |
| Refuses answerable, or answers unanswerable | Refusal calibration | Score refusal separately on answerable vs unanswerable slices; one aggregate hides both errors |
| Score jumps after prompt tweak, humans disagree | Judge artefact | Re-judge frozen outputs with old vs new rubric; movement there is judge drift, not quality |
| Table/code question returns surrounding prose | Parsing | Inspect parsed chunk text; if table structure was flattened away, no retriever setting recovers it |

Rule: classify at least a sample of failures into retrieval / generation / corpus / refusal
before any change. If you cannot classify, you lack traces — add logging of retrieved chunk
IDs, scores, prompt, and model version first; that is the change.

## Worked mini-example (illustrative arithmetic, not a benchmark)

Support-docs bot, gold set v3: 120 questions (80 answerable single-hop, 20 multi-hop,
20 unanswerable). Baseline: Recall@5 = 0.78, faithfulness (human-checked sample) = 0.91,
refusal correctness = 0.70. Failure sample of 22 misses: 14 retrieval (right chunk ranked
6–20), 3 corpus (answer absent), 5 generation (chunk present, claim unsupported).
Diagnosis: retrieval ranking, not generation. Single variable tested: reranker on top-20.
Result: Recall@5 = 0.86, faithfulness unchanged, refusal unchanged, added latency measured
and reported. Decision: keep reranker; next single variable: metadata filter for the stale-
duplicate slice. Note what did *not* happen: chunk size, embedding model, and prompt were
not changed in the same run, so the gain is attributable. The 3 corpus gaps became docs
tickets, not tuning targets — no retriever finds text that does not exist.

## Checklist with pass/fail criteria

- [ ] Gold set versioned, sourced from real questions/logs. PASS: every item has answering
  chunk ID(s) or an explicit "unanswerable" label. FAIL: questions written by the same
  person/prompt that wrote the system prompt, unreviewed.
- [ ] Slices reported separately (easy/hard/multi-hop/unanswerable, plus any product-critical
  slice). PASS: no slice regresses while aggregate rises, or regression is named and accepted.
  FAIL: aggregate-only reporting.
- [ ] Baseline frozen. PASS: same gold version, settings, and judge rubric for before/after.
  FAIL: gold set edited mid-comparison without re-running baseline.
- [ ] Leakage checked. PASS: gold questions/answers absent from prompts, few-shot examples,
  and fine-tuning data. FAIL: tuning on the test set, then reporting it as generalisation.
- [ ] Judge validated. PASS: judge agrees with a human-labelled sample at a pre-agreed rate
  and variance across runs is reported. FAIL: single run, no human sample, score quoted to
  two decimals.
- [ ] Citations audited. PASS: sampled citations actually support their sentence. FAIL:
  citation present but pointing at a chunk that merely shares keywords.
- [ ] Cost/latency of the change reported alongside quality. FAIL: quality gain bought with
  unmeasured latency or per-query cost.

## Metrics and thresholds — starting points, not benchmarks

These are initial tripwires to replace with your own measured baselines; they assert nothing
about what any other system achieves.

- Starting point: treat a change as real only if it moves the target metric on the full gold
  set *and* does not regress any named slice; small gold sets (under ~50 items) cannot
  resolve small deltas — say "inconclusive", grow the set.
- Starting point: include unanswerable items from day one (e.g. roughly 1 in 6) so refusal
  behaviour is measured before users find it.
- Starting point: human-check a fixed sample (e.g. 20–30 answers) per significant change,
  oversampling judge/human disagreements.
- Starting point: CI fails on regression beyond a pre-set delta from baseline, not on an
  absolute score copied from a blog.

## Anti-patterns

- **Demo-question tuning:** optimising for five hand-picked questions; the gold set exists
  precisely to prevent this.
- **Chunk-size astrology:** changing size/overlap by vibes without slice-level Recall@k.
- **Bigger k as a fix:** stuffing more chunks hides ranking failure and taxes faithfulness
  and cost; measure Recall@1 and Recall@k separately.
- **Judge laundering:** using the generating model, same prompt family, as sole judge of its
  own output.
- **Aggregate worship:** one blended score where retrieval gains mask refusal collapse.
- **Silent corpus drift:** re-indexing new docs without re-running gold; yesterday's numbers
  describe a corpus that no longer exists.

## Reel-refined rules: structure-aware retrieval

- **Declared structure beats guessing.** For book/manual corpora with clean heading hierarchy, evaluate structure-aware retrieval (model predicts leaf section from table of contents) against chunking baselines on a gold Q&A set; report Recall@1 and invalid-section rate.
- Cheap approximation first: heading-aware hierarchical chunking, heading path stored per chunk, hybrid search, model reranks candidate sections.
- Per-corpus fine-tuning needs GPU, clean bookmarks and data-egress review; never send client documents to an endpoint without permission.
