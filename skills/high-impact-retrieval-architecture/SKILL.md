---
name: high-impact-retrieval-architecture
description: Design RAG retrieval — corpus audit, heading-aware chunking, hybrid BM25+vector, reranking, structure-aware section prediction, metadata/ACL filtering, index freshness, cost/latency. Use when building/redesigning indexing and search. Not for measuring quality, use high-impact-rag-evals; not agent workflows, use high-impact-agent-orchestration; not backend scaling, use high-impact-backend-scaling.
---

# High-Impact Retrieval Architecture

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Design for the corpus you have, not the demo. Architecture follows document structure,
query shape, permissions, and update rate — in that order. Short notes and a 400-page
manual are different problems. Audit first, pick the simplest fit, let
[high-impact-rag-evals](../high-impact-rag-evals/SKILL.md) prove it.

## Working rules

1. **Corpus audit before any index.** Formats, lengths, heading/bookmark quality, tables/code,
   duplicates/stale versions, languages, update rate, who sees what. Eyeball parsed samples:
   flattened tables or dropped headings are unrecoverable downstream.
2. **Chunk along declared structure.** Heading-aware hierarchy: split at sections, heading
   path (book > chapter > section) as metadata + prepended context per chunk, parents
   addressable for expansion. Fixed windows/overlap only where structure is absent; size and
   overlap are measured variables. Don't split tables, code, or procedures mid-unit.
3. **Hybrid, weighted by evidence.** BM25 wins exact terms (IDs, codes, jargon); vector wins
   paraphrase. Fuse ranks (e.g. RRF); balance from gold slices, not vendor ratios. A side
   winning no slice gets dropped.
4. **Rerank a shortlist; don't widen the net.** Retrieve generously, rerank top candidates
   (cross-encoder/model), pass few ordered chunks onward. Bigger k hides ranking failure and
   taxes faithfulness/cost. Measure reranker latency.
5. **Structure-aware retrieval when hierarchy is clean.** A model reads question + table of
   contents, predicts the answering leaf section, fetched whole. STAIR (reel item 28) is one
   such approach; its results are the authors' benchmark claims on their corpora, not evidence
   for yours. Evaluate vs your chunking baseline on your gold set: Recall@1, invalid-section
   rate (predicted sections that don't exist).
6. **Cheap approximations before fine-tuning.** Before a per-corpus section predictor (GPU,
   clean bookmarks, egress review): heading-path metadata + hybrid search + model reranking
   candidate *sections*. Much of the benefit, no training, tolerates partial hierarchy.
   Escalate only on measured structural misses.
7. **Metadata/ACL filtering is architecture.** Chunks carry source, version/date, type,
   permission labels. ACL-filter before ranking/in the index query — never retrieve-then-hide
   (leaks via counts/citations, wastes top-k). Test as restricted user: zero leakage.
8. **Freshness is a designed pipeline.** Full vs incremental upsert/delete, change detection,
   tombstones, stated max staleness. Deleted text still retrievable is a correctness/legal
   failure. Log index version in every trace.
9. **Budget cost/latency per stage** (embed, store, search, rerank, context tokens). State
   per-query budget up front; extra model calls must earn measured recall. Cache embeddings
   by content hash.
10. **Hand off to evals; don't self-certify.** This skill designs, high-impact-rag-evals
    measures. Each choice ships with its gold slice and falsifying metric; "better" only when
    Recall@1/@k and MRR move on identical questions.

## Gates — stop and get explicit approval

- Sending client/production documents to external embedding, reranking, or fine-tuning endpoints.
- Changing the ACL model, or indexing a new source with different access rules.
- Corpus-scale re-embedding, GPU fine-tuning, or a new vector store beyond agreed budget.
- Publishing benchmark claims (including STAIR-style) as if measured on this corpus.

## Verification

- Gold-set comparison vs previous architecture, identical questions/settings, via
  high-impact-rag-evals; slices separate (exact-term, paraphrase, multi-hop, structural,
  unanswerable).
- ACL test: restricted user gets no restricted chunks, citations, or counts.
- Freshness test: edit/delete a document; new text retrievable, old gone, within staleness bound.
- Per-stage cost/latency measured against budget.

## Bring in support

Router approval gates apply (merge, publish, spend, client contact, access, data).

| Support skill | Call it when |
|---|---|
| high-impact-rag-evals | Measuring whether the design improved retrieval |
| high-impact-backend-scaling | Index/query throughput beyond one service |
| high-impact-prompt-injection | Retrieved documents may carry hostile instructions |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official/tool docs first: Apache Lucene documentation (BM25Similarity) — what the lexical scorer you actually ship computes and its parameters, before tuning hybrid weights. Books: Christopher D. Manning, Prabhakar Raghavan & Hinrich Schütze, *Introduction to Information Retrieval* (2008) — indexing, term weighting and ranking foundations; Doug Turnbull & John Berryman, *Relevant Search* (2016) — relevance tuning with judgement lists in production search; Chip Huyen, *AI Engineering* (2025) — RAG as an engineered pipeline with cost/latency budgets. Papers: Stephen Robertson & Hugo Zaragoza, "The Probabilistic Relevance Framework: BM25 and Beyond" (2009) — why BM25 wins exact terms; Gordon V. Cormack, Charles L. A. Clarke & Stefan Büttcher, "Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods" (SIGIR, 2009) — rank fusion for hybrid lists; Vladimir Karpukhin et al., "Dense Passage Retrieval for Open-Domain Question Answering" (EMNLP, 2020) — dense retrieval for paraphrase; Rodrigo Nogueira & Kyunghyun Cho, "Passage Re-ranking with BERT" (2019) — cross-encoder reranking of a shortlist; Nandan Thakur et al., "BEIR…" (2021) — BM25 as a robust zero-shot baseline dense models must beat on your slices, not on a leaderboard.

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Corpus: sources, structure quality, update rate, permission model
Architecture: chunking, lexical+vector balance, reranker, filters
Structure-aware: used / cheap approximation / rejected — why
Freshness: update path, deletions, max staleness, index versioning
Budget: per-query cost/latency by stage vs limit
Eval handoff: gold slices + metrics that would prove this wrong
Risks: top failure modes for this corpus + first test each
```

## Failure-mode taxonomy (diagnose before redesigning)

| Symptom | Likely layer | First test |
|---|---|---|
| Exact IDs missed, paraphrases fine | Lexical weak/absent | BM25-only Recall@k, exact slice |
| Paraphrases missed, exact fine | Vector weak/absent | Vector-only Recall@k, paraphrase slice |
| Right document, wrong section | Chunking/structure | Inspect heading paths; section rerank before fine-tuning |
| Predicted section doesn't exist | Section prediction | Invalid-section rate; constrain to real contents |
| Stale version outranks current | Freshness/metadata | Version filter/dedupe before embeddings |
| Deleted document still answers | Index pipeline | Tombstone/delete-propagation test |
| Restricted content surfaces | ACL filtering | Reproduce as restricted user; filter pre-ranking |
| Good recall, slow/expensive | Stage budget | Time each stage; cut no-gain stages |
| Table/code returns prose | Parsing | Inspect parsed chunks; flattened = unrecoverable |

## Worked mini-example (illustrative, not a benchmark)

600-page manuals, clean bookmarks, part numbers, quarterly revisions, two permission tiers:
heading-aware chunks, BM25+vector, section reranking, ACL pre-filter, incremental upsert with
tombstones. STAIR-style prediction only if structural misses remain — its results are its
authors' claims. Decide on Recall@1, invalid-section rate, latency.

## Checklist with pass/fail criteria

- [ ] Corpus audited from samples. FAIL: architecture from a demo/blog recipe.
- [ ] Heading path on every chunk; tables/code intact. FAIL: blind windows where headings exist.
- [ ] Hybrid justified: each side wins some gold slice.
- [ ] ACL pre-ranking, tested as restricted user. FAIL: retrieve-then-hide.
- [ ] Freshness bounded; edit/delete test passes. FAIL: re-index "when remembered."
- [ ] Cost/latency per stage vs stated budget. FAIL: quality quoted alone.
- [ ] Eval handoff named: slices + falsifying metric. FAIL: "feels better."

## Anti-patterns

- **Chunk-size astrology:** 512/50 copied to every corpus.
- **Embedding shopping** before fixing parsing, structure, stale duplicates.
- **Fine-tune first,** before heading metadata + section reranking.
- **Benchmark borrowing:** STAIR/vendor numbers quoted as your expected results.
- **ACL as UI filter; index amnesia** (no index version in traces).

## Reel-refined rules: STAIR structure-aware retrieval (item 28)

- Declared structure beats guessing: with a clean table of contents, predicting the answering
  leaf section is a legitimate candidate — evaluated, not assumed.
- STAIR's results are its authors' benchmark claims; reproduce Recall@1 and invalid-section
  rate on your gold set before adopting or quoting them.
- Cheap approximation first; per-corpus fine-tuning only after it plateaus, with GPU cost and
  data-egress approval.
