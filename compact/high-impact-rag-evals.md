---
name: high-impact-rag-evals
source: ../skills/high-impact-rag-evals/SKILL.md
---
# high-impact-rag-evals (compact)
>NOTE full prose wins: [source](../skills/high-impact-rag-evals/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md)
PURPOSE: measure|improve RAG: gold Q&A|Recall@1/k|chunking|faithfulness|promptfoo/ragas CI.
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
