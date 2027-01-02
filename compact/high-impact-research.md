---
name: high-impact-research
source: ../skills/high-impact-research/SKILL.md
---
# high-impact-research (compact)
>NOTE full prose wins: [source](../skills/high-impact-research/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md) [source-of-truth](../shared/source-of-truth.md)
PURPOSE: deep research: decision-tied framing, primary-first hierarchy, independent triangulation, dated claims, contradictions, citation discipline, labelled inference synthesis.
USE: decision needs evidence documents|data|web pre-commit.
NOT-FOR: finished draft verification->high-impact-grounding (vendor claim investigation=research); lead-magnet gate->find public source here, do not comment; market campaign->high-impact-marketing; dataset statistics->high-impact-data-science-hardcore.
LIM: no finding could change plan -> stop; question answerable wrong: "Is X true, for whom, as of when?"
PF: [ ] decision+answer-that-changes-it EXPECT named; [ ] frame EXPECT question|decision|deadline|stopping rule; compound split, own evidence each.
## NORMAL
1. frame first (above).
2. hierarchy (source-of-truth): primary/official docs&standards dataset|filing|transcript|product > peer-reviewed/academic > canonical books/catalogues > reputable practitioner > blogs/social leads-only; official first APIs|laws|prices; cite highest tier actually read, tier-drop stated.
3. go primary: original behind summary; retelling mutates.
4. triangulate independent: different authors|data|methods, not citing each other; 2 copies 1 release=1 source.
5. extract claims who|what exactly|when|evidence; no owner|date=opinion.
6. date everything; newest primary fast topics; flag old best-evidence; "currently" needs accessed date.
7. contradictions open: both reported, weigh tier|recency|method, state trusted; never average incompatible numbers.
8. exact links+accessed date per load-bearing claim; search pages|homepages != citations; NEVER invent citations|DOIs|quotes|page numbers|editions, unverifiable=omit+mark unverified.
9. three layers sources-say|inference labelled|unknown; never fill gaps plausibly.
10. stopping saturation|deadline first; state which + longer might change what.
11. search against hypothesis: strongest counter-evidence|dissenters.
12. record dead ends checked|paywalled|nonexistent; bounds conclusion, saves re-search.
13. ENFORCE: strength label verified|plausible|unproven per load-bearing claim; thin|contested stated + what-would-change-conclusion; high-stakes irreversible|public|client|money|legal|safety + claim blogs/social|single-weak|no-source -> STOP grill owner OR SUP high-impact-grounding citation checker; ship only downgraded|removed.
## GATES
pay reports|datasets|database access -> G/APPR:owner. Contact people interviews|outreach|surveys in user|client name -> G/APPR:owner.
!CAUT confidential|client|personal material input external tools -> G/APPR:owner.
publish findings OR send client final -> G/APPR:owner.
## CHK
CHK: [ ] links EXPECT support sentence, not topic only; [ ] key claims EXPECT primary OR 2 independent secondary, single-source flagged; [ ] dates EXPECT source|data|accessed present, not conflated; [ ] synthesis EXPECT source|inference|unknown marked; unmarkable=cut|research.
SUP: high-impact-grounding=draft claims audit; high-impact-data-science-hardcore=dataset statistics; high-impact-grilling=question may be wrong; high-impact-marketing=findings->positioning|campaign; high-impact-rag-evals=private corpus retrieval.
OUT: Answer(finding 1-2 sentences+confidence); Question+decision; Evidence table(claim|source tier,date|link|accessed|strength verified/plausible/unproven); Contradictions(disagreement+counter-evidence+weighing+what-changes-answer); Inference(labelled beyond sources); Unknowns(gaps|dead ends|single-source); Stopping rule(saturation|deadline, more-time change); Next(decision enabled OR one search worth doing).
SRC: SKILL.md Source map (question primary sources and pack evals primary; PRISMA 2020/Cochrane Handbook > Booth et al./Kahneman/Silver > Ioannidis/Keshav); hierarchy shared/source-of-truth.md — verify live, cite in output.
## FAIL-MODES
echo triangulation (5 rewrites 1 release=1 source) -> trace origin; survivorship sampling -> search failures|shutdowns|post-mortems; recency theatre -> weight tier+method, date key only fast topics; denominator loss ("doubled" no base|population|period) -> extract w/ denominator or UNUSABLE; quote drift -> quote primary wording load-bearing; confirmation search -> paired counter-query failures|criticism|dissenters; paywall ghost -> cite only read, record dead end; synthesis creep -> 3-layer labels survive into final; stale "currently" -> accessed date + re-check fast claims pre-delivery.
EX: adopt Tool X? split (1) integration Y (2) cost at volume (3) vendor viability. (1) docs+trial > comparison blogs: Y=beta, limits confirmed; (2) pricing page accessed-date vs stale review -> contradiction reported, page trusted; (3) aggregator/social only -> UNKNOWN, no plausible fill. Counter-search "X migration away|outage" finds omitted limitation. OUT: bounded pilot supported, full commit BLK on (3), stopping=deadline, next search named, confidence per sub-question.
CHK+: [ ] decision+what-changes-it BEFORE search; FAIL no decision|no answer changes plan
     [ ] load-bearing claim EXPECT owner|exact wording|date|evidence|exact link|accessed; FAIL homepage|search-page cite
     [ ] independence EXPECT diff authors|data|methods; FAIL 1 origin counted many
     [ ] counter-evidence searched+reported incl none-found; [ ] contradictions weighed tier|recency|method, never averaged
     [ ] layers labelled final: sources|inference|unknown; [ ] dead ends recorded; [ ] stopping rule + more-time change
     [ ] strength labelled/claim; high-stakes+missing/weak source -> grill|grounding, FAIL unproven in verified voice
LIM-START(starting points, not benchmarks): low-stakes reversible=1 primary OR 2 independent secondary/load-bearing claim; high-stakes|irreversible=primary+counter-search+G/CHK citations; saturation=2 rounds no new load-bearing claims|contradictions; "verified"=primary+independent corroboration, "plausible"=single-source, "unproven"/unknown stays unknown.
ANTI: citation stuffing (links support topic not sentence); summary-of-summaries; expertise-by-engagement; false balance primary vs opinion; question drift (easier adjacent answered as asked); unbounded research (thoroughness=procrastination).
REEL-REFINED: **Comment-gate = marketing signal.** Go straight to the public source (repo/guide/paper); never comment/DM for access when the source is public, and never treat gate engagement as quality evidence. | Label creator claims unproven (reply rates, agent counts, run rates, benchmarks) until primary evidence; verify repo identity — reels misspell owners and contradict star counts.
