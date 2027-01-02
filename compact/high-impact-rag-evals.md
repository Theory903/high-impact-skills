---
name: high-impact-rag-evals
source: ../skills/high-impact-rag-evals/SKILL.md
---
# high-impact-rag-evals (compact)
>NOTE full prose wins: [source](../skills/high-impact-rag-evals/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md)
PURPOSE: measure RAG: gold Q&A|Recall@1/k|faithfulness|promptfoo/ragas CI. NOT chunking/retrieval design->high-impact-retrieval-architecture.
USE: building|tuning|regression-testing RAG; claiming improved.
NOT-FOR: agent workflow design->high-impact-agent-orchestration; backend throughput->high-impact-backend-scaling; chatbot product copy.
LIM: never tune chunking+embeddings+prompts together; vendor|blog figures=hypotheses; only corpus|gold measured counts.
PF: [ ] failure named EXPECT retrieval (right chunk never surfaced) | generation (right chunk, wrong|ungrounded) | corpus (answer absent); fixes differ.
## NORMAL
1. gold set first: real questions users|logs + answering chunk(s) + reference answer; easy|hard|multi-hop|unanswerable; versioned; grow from prod failures.
2. retrieval != generation: Recall@1|Recall@k|MRR ordering matters; fluent over wrong chunks=retrieval bug.
3. chunk structure: respect headings|sections|tables|code; titles|context per chunk; overlap|size tested variables.
4. one upgrade at a time: hybrid keyword+vector|metadata filtering|query rewriting|reranking|parent/section expansion; keep ONLY IF gold metrics move.
5. faithfulness: every claim supported retrieved context; unsupported=FAIL even if true; citations support their sentence.
6. "I don't know": unanswerable|out-of-scope in gold; measure refusal correctness.
7. promptfoo/ragas-style CI every chunking|embedding|prompt|model change; thresholds fail build; spot-checks supplement, never replace.
8. !CAUT single judge score distrust (variance|fluency/length bias): fixed rubrics, low temperature, multiple runs|agreement, human sample; report variance.
9. no invented benchmarks.
## GATES
client|prod docs|questions to external eval|judges|embedding APIs -> G/APPR:owner. Publish benchmarks|client-facing use pre-human-review gold+method -> G/APPR:owner. Eval spend beyond budget -> G/APPR:owner. Router gates apply merge|publish|spend|client contact|access|data.
## CHK
CHK: [ ] full gold post-change vs baseline EXPECT identical questions|settings; [ ] failures EXPECT by retrieval|generation|corpus|refusal + traces, not aggregates only; [ ] eval sound EXPECT gold correct, no test leakage prompts|tuning, rubric stable.
SUP: high-impact-ai-coding=feature integration; high-impact-data-science-hardcore=eval statistics.
OUT: Question(change|failure tested); Gold set(size|source|coverage incl unanswerable|version); Retrieval(Recall@1|Recall@k|MRR before->after); Generation(faithfulness|citation accuracy|refusal correctness); Judge(rubric|runs|variance|human sample); Failures(counts by category+examples); Decision keep|revert|next single variable.
SRC: SKILL.md Source map (Ragas/promptfoo docs > Manning et al./Huyen > Es/Zheng/Saad-Falcon/Thakur); hierarchy shared/source-of-truth.md — verify live, cite in output.
## FAIL-MODES
chunk absent top-k -> corpus? search corpus manually : retrieval ranking; right chunk+unsupported claim -> generation; stale near-duplicates rank high -> corpus hygiene/metadata BEFORE embeddings; exact-term OK paraphrase FAIL (or reverse) -> compare keyword-only vs vector-only Recall@k/slice, hybrid ONLY IF each wins somewhere; multi-hop half-answered -> both evidence chunks in set? parent expansion|larger k measured; refusal errors -> score answerable vs unanswerable slices separately, aggregate hides both; score jump humans dispute -> re-judge frozen outputs old vs new rubric = judge drift test; table/code returns prose -> inspect parsed chunk, flattened structure unrecoverable by retriever.
!CAUT cannot classify failures -> no traces: log chunk IDs|scores|prompt|model version FIRST, that is the change.
EX(illustrative, not benchmark): gold v3 120q (80 single|20 multi|20 unanswerable); baseline Recall@5=0.78 faithfulness=0.91 refusal=0.70; 22 misses=14 retrieval(rank6-20)|3 corpus|5 generation -> single var reranker top-20 -> Recall@5=0.86, others flat, latency reported -> KEEP; next var metadata filter; corpus gaps=docs tickets, not tuning.
CHK+: [ ] gold versioned+real-sourced EXPECT chunk IDs|unanswerable label each; FAIL same author/prompt as system, unreviewed
     [ ] slices separate EXPECT no slice regresses under rising aggregate unnamed; FAIL aggregate-only
     [ ] baseline frozen EXPECT same gold|settings|rubric; FAIL gold edited mid-comparison, baseline not re-run
     [ ] leakage EXPECT gold absent prompts|few-shot|fine-tune; [ ] judge validated EXPECT human-sample agreement pre-agreed + variance; FAIL single run 2-decimal score
     [ ] citations audited EXPECT support sentence, not keywords; [ ] cost|latency reported with quality
LIM-START(starting points, not benchmarks): real change = target metric moves full gold AND no named slice regresses; gold<~50 -> small deltas INCONCLUSIVE, grow set; unanswerable ~1in6 from day1; human-check 20-30/change oversample disagreements; CI fails on regression delta vs baseline, never copied absolute score.
ANTI: demo-question tuning; chunk-size astrology (no slice Recall@k); bigger-k hiding ranking failure (report Recall@1 vs @k); judge laundering (generator=sole judge); aggregate worship; silent corpus drift (re-index w/o gold re-run).
REEL-REFINED: **Declared structure beats guessing.** For book/manual corpora with clean heading hierarchy, evaluate structure-aware retrieval (model predicts leaf section from table of contents) against chunking baselines on a gold Q&A set; report Recall@1 and invalid-section rate. | Cheap approximation first: heading-aware hierarchical chunking, heading path stored per chunk, hybrid search, model reranks candidate sections. | Per-corpus fine-tuning needs GPU, clean bookmarks and data-egress review; never send client documents to an endpoint without permission.
