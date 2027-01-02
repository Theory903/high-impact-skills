---
name: high-impact-retrieval-architecture
source: ../skills/high-impact-retrieval-architecture/SKILL.md
---
# high-impact-retrieval-architecture (compact)
>NOTE full prose wins: [source](../skills/high-impact-retrieval-architecture/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md)
PURPOSE: design RAG retrieval layer: corpus audit|chunking+hierarchy|hybrid BM25+vector|reranking|structure-aware section prediction|metadata+ACL|freshness|cost/latency.
USE: building|redesigning indexing+finding, before|alongside tuning.
NOT-FOR: measuring quality->high-impact-rag-evals; agent workflow->high-impact-agent-orchestration; backend throughput->high-impact-backend-scaling.
LIM: architecture chosen by structure|query shape|permissions|update rate, in that order; simplest fit wins; no borrowed benchmarks.
PF: [ ] corpus audited EXPECT formats|length|heading quality|tables/code|duplicates/stale|languages|update rate|who-sees-what; parsed samples eyeballed.
## NORMAL
1. audit first: parsing flattened table|dropped headings => unrecoverable downstream, fix parsing before retriever.
2. chunk structure-first: heading-aware hierarchy, split at sections, heading path (book>chapter>section) as metadata + prepended context, parent addressable for expansion; fixed window+overlap ONLY IF no structure; size|overlap=measured vars; never split tables|code|procedures mid-unit.
3. hybrid evidence-weighted: BM25 wins exact IDs|codes|names|jargon; vector wins paraphrase; fuse ranks (RRF); balance from gold slices, not vendor ratio; side wins no slice -> drop it.
4. rerank shortlist: cheap generous candidates -> cross-encoder|model rerank -> few ordered chunks to generation; bigger k into prompt hides ranking failure, taxes faithfulness|cost; measure reranker latency.
5. structure-aware IF hierarchy clean: model predicts leaf section from question+contents tree, fetch section whole. STAIR (reel 28) = one such approach; reported results = authors' benchmark claims on their corpora, NOT evidence for yours -> evaluate vs chunking baseline on own gold: Recall@1 + invalid-section rate.
6. cheap approx BEFORE fine-tune: heading-path metadata + hybrid chunk search + model reranks candidate sections; captures much structure benefit, no training, tolerates partial hierarchy; escalate ONLY IF misses measured structural. Fine-tune needs GPU|clean bookmarks|egress review.
7. !WARN metadata+ACL = architecture: chunk carries source|version/date|type|permission labels; ACL filter BEFORE ranking|in index query, never retrieve-then-hide (leaks via counts|citations, wastes top-k); test as restricted user EXPECT zero leakage.
8. freshness designed: full vs incremental upsert/delete, change detection, tombstones, stated max staleness; deleted|superseded still retrievable = correctness|legal FAIL; log index version in every trace.
9. budget per stage: embed|store|search|rerank|context tokens = price+delay each; state per-query budget up front; extra model call must earn measured recall; cache embeddings by content hash.
10. handoff: this skill designs, high-impact-rag-evals measures; every choice ships with gold slice it improves + metric that proves it wrong; "better" ONLY IF Recall@1/@k|MRR|failure categories move, identical questions.
## GATES
client|prod docs to external embedding|rerank|fine-tune endpoints -> G/APPR:owner. ACL model change|new source new access rules -> G/APPR:owner. Corpus re-embed|GPU fine-tune|new vector store beyond budget -> G/APPR:owner. Publish benchmark claims (incl STAIR) as measured-on-this-corpus -> G/APPR:owner. Router gates apply merge|publish|spend|client contact|access|data.
## CHK
CHK: [ ] gold vs previous architecture EXPECT identical questions|settings via high-impact-rag-evals, slices separate (exact|paraphrase|multi-hop|structural|unanswerable); [ ] ACL EXPECT restricted user: zero restricted chunks|citations|counts; [ ] freshness EXPECT edit retrievable + delete gone within staleness bound; [ ] cost|latency per stage vs budget.
SUP: high-impact-rag-evals=measure improvement; high-impact-backend-scaling=index/query throughput; high-impact-prompt-injection=hostile retrieved docs.
OUT: Corpus(sources|structure|update|permissions); Architecture(chunking|lexical+vector balance|reranker|filters); Structure-aware(used|cheap approx|rejected+why); Freshness(update|deletion|max staleness|versioning); Budget(per-query cost+latency/stage vs limit); Eval handoff(gold slices+falsifying metrics); Risks(top failure modes+first test).
SRC: SKILL.md Source map (Lucene docs > Manning et al./Turnbull-Berryman/Huyen > Robertson-Zaragoza/Cormack et al./Karpukhin et al./Nogueira-Cho/Thakur et al.); hierarchy shared/source-of-truth.md — verify live, cite in output.
## FAIL-MODES
exact IDs missed paraphrase OK -> BM25-only Recall@k exact slice; paraphrase missed exact OK -> vector-only Recall@k paraphrase slice; right doc wrong section -> heading paths? section rerank BEFORE fine-tune; predicted section nonexistent -> invalid-section rate, constrain to real contents; stale outranks current -> version filter|dedupe BEFORE embeddings; deleted still answers -> tombstone|delete propagation, not retriever; restricted surfaces -> reproduce restricted, filter pre-ranking; good recall slow|pricey -> time stages, cut no-gain stage; table/code returns prose -> parsed chunk inspection.
EX(illustrative, not benchmark): 600pp manuals, clean bookmarks, exact part numbers, quarterly revisions, 2 permission tiers -> heading-aware hierarchical chunks+path, BM25+vector, section rerank (cheap approx), ACL pre-filter, incremental upsert+tombstones; STAIR-style prediction candidate ONLY IF structural misses remain; handoff gold slices exact|paraphrase|section-location, decide Recall@1+invalid-section rate+latency.
CHK+: [ ] corpus audited EXPECT written from samples; FAIL demo|blog recipe
     [ ] structure chunking EXPECT heading path/chunk, tables|code intact; FAIL blind windows where headings exist
     [ ] hybrid justified EXPECT each side wins a slice; [ ] ACL pre-ranking + restricted-user tested; FAIL retrieve-then-hide
     [ ] freshness bounded EXPECT edit/delete test in bound; FAIL re-index when remembered
     [ ] cost|latency/stage vs budget; [ ] eval handoff EXPECT slices+falsifying metric; FAIL "feels better"
ANTI: chunk-size astrology (512/50 everywhere); embedding shopping before parsing|structure|stale fixes; fine-tune first; benchmark borrowing (STAIR|vendor numbers as yours); ACL as UI filter; index amnesia (no version in traces).
REEL-REFINED(28 STAIR): declared structure beats guessing where clean contents exists, section prediction = candidate evaluated not assumed; STAIR results = authors' benchmark claims, reproduce Recall@1+invalid-section rate on own gold before adopting|quoting; cheap approx first, fine-tune after plateau + GPU/egress approval.
