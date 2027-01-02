---
name: high-impact-research
description: Deep research method — question framing tied to a decision, source hierarchy with primary sources first, triangulation across independent sources, dated claim extraction, contradiction handling, citation discipline, and synthesis that labels inference. Use when a decision needs evidence gathered from documents, data, or the web before committing. Not for verifying a finished draft's claims, use high-impact-grounding (a vendor/market claim to investigate is research); not for lead-magnet gates — find the public source behind a comment-to-get-it post here instead of commenting; not for market campaign work, use high-impact-marketing; not for statistical analysis of datasets, use high-impact-data-science-hardcore.
---

# High-Impact Research

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[source-of-truth](../../shared/source-of-truth.md) (canonical hierarchy + enforcement gate).

## First decision

Name the decision and what answer would change it; no finding could change the plan = stop. Question
must be answerable wrong: "Is X true, for whom, as of when?"

## Working rules

1. **Frame first:** question, decision, deadline, stopping rule (10). Split compound questions; own
   evidence each.
2. **Source hierarchy** ([source-of-truth](../../shared/source-of-truth.md)): primary/official
   docs & standards (dataset/filing/transcript/product) > peer-reviewed/academic > canonical
   books/catalogues > reputable practitioner > blogs/social (leads only). Official docs first
   for APIs/laws/prices. Cite the highest tier actually read; drop a tier only when the higher
   is silent, and say so.
3. **Go primary:** original behind every summary; retelling mutates claims.
4. **Triangulate independently:** different authors/data/methods, not citing each other. Two copies
   of one release = one source.
5. **Extract claims:** who, what exactly, when, on what evidence. No owner/date = opinion.
6. **Date everything;** newest primary for fast topics, flag old best-evidence. "Currently" needs an
   accessed date.
7. **Contradictions open:** report both, weigh tier/recency/method, say which you trust. Never
   average incompatible numbers.
8. **Exact links** + accessed date per load-bearing claim; search pages/homepages aren't citations.
   Never invent citations, DOIs, quotes, page numbers, or editions — unverifiable detail is
   omitted and the claim marked unverified.
9. **Three layers:** sources say / inference (labelled) / unknown. Never fill gaps plausibly.
10. **Stopping rule:** saturation or deadline, first reached; state which, and what longer might change.
11. **Search against your hypothesis:** strongest counter-evidence and dissenters.
12. **Record dead ends** (checked, paywalled, nonexistent) — bounds the conclusion, saves re-search.
13. **Enforcement:** label every load-bearing claim verified / plausible / unproven; thin or
    contested evidence stated plainly, with what would change the conclusion. High stakes
    (irreversible/public/client/money/legal/safety) + a load-bearing claim resting on
    blogs/social, a single weak source, or no source = stop: grill the decision owner or bring
    in high-impact-grounding as independent citation checker; ship only downgraded
    (plausible/unproven) or removed claims until sourced.

## Gates — stop and get explicit approval

- Paying for reports, datasets, or database access.
- Contacting people (interviews, outreach, surveys) in the user's
  or a client's name.
- Using confidential, client, or personal material as research
  input to external tools.
- Publishing research findings publicly or sending them to a client
  as final.

## Verification

- Every cited link supports its sentence, not just the topic.
- Key claims: primary or two independent secondary; flag single-source.
- Source/data/accessed dates present, not conflated.
- Every synthesis sentence marked source/inference/unknown; unmarkable = cut or research.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-grounding | A finished draft needs its claims audited against evidence |
| high-impact-data-science-hardcore | The evidence is a dataset needing statistical analysis |
| high-impact-grilling | The research question itself may be the wrong question |
| high-impact-marketing | Findings must become positioning or campaign decisions |
| high-impact-rag-evals | Research is over a private corpus via a retrieval pipeline |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Honest scope: this is a meta skill — primary sources are the documents/data for the question at hand, plus this pack's own evals for whether framing, triangulation and labelling hold; the external works below are method foundations, not evidence for any finding. Official/guideline first: PRISMA 2020 statement (Page et al., *BMJ*, 2021) — transparent reporting of search, selection and synthesis, adapted from systematic reviews rather than forced as a clinical protocol; *Cochrane Handbook for Systematic Reviews of Interventions* (Higgins et al., eds.) — pre-specified eligibility, bias appraisal and synthesis discipline. Books: Wayne C. Booth et al., *The Craft of Research* (2016) — topic to question to problem, engaging sources; Daniel Kahneman, *Thinking, Fast and Slow* (2011) — confirmation and availability bias the counter-search exists to catch; Nate Silver, *The Signal and the Noise* (2012) — base rates and updating instead of single-study certainty. Papers: John P. A. Ioannidis, "Why Most Published Research Findings Are False" (*PLOS Medicine*, 2005) — why one significant result is weak evidence; Srinivasan Keshav, "How to Read a Paper" (*ACM SIGCOMM Computer Communication Review*, 2007) — three-pass triage before deep reading.

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Answer: the finding, in one or two sentences, with confidence
Question + decision: what was asked and what it feeds
Evidence table: claim | source (tier, date) | link | accessed | strength (verified/plausible/unproven)
Contradictions: where sources disagree, counter-evidence, how weighed; what would change the answer
Inference: conclusions drawn beyond the sources, labelled
Unknowns: gaps, dead ends, single-source claims
Stopping rule: saturation or deadline — and what more time could change
Next: decision this enables, or the one search still worth doing
```

## Failure modes

| Failure | How it happens | Counter-move |
|---|---|---|
| Echo triangulation | Five articles rewrite one press release; counted as five sources | Trace each claim to origin; same origin = one source |
| Survivorship sampling | Only successful cases publish; failures invisible | Search for failures, shutdowns, post-mortems explicitly |
| Recency theatre | Newest blog beats older primary data on a slow-moving topic | Weight tier + method, not date alone; date matters most for fast topics |
| Denominator loss | "Growth doubled" with no base, population, or period | Extract claim with denominator or mark it unusable |
| Quote drift | Paraphrase hardens into a stronger claim each retelling | Quote primary wording for load-bearing claims |
| Confirmation search | Queries phrased to find support ("benefits of X") | Paired counter-query ("X failures", "X criticism", dissenting experts) |
| Paywall ghost | Abstract cited as if full paper read | Cite only what was read; record paywalled as dead end |
| Synthesis creep | Inference sentences lose their label in summary | Three-layer labelling survives into the final answer, not just notes |
| Stale "currently" | Pricing/features/law changed since source date | Accessed date + re-check load-bearing fast-moving claims before delivery |

## Worked mini-example

Decision: adopt Tool X for client onboarding, deadline Friday. Question split: (1) does X
support required integration Y, (2) what does it cost at our volume, (3) is vendor viable
for a multi-year commitment? Evidence: (1) primary docs + a hands-on trial beats three
comparison blogs — docs say Y is beta, trial confirms limits; (2) pricing page (accessed
date recorded) plus one independent review quoting different tiers — contradiction reported,
pricing page trusted for current tiers, review flagged stale; (3) only aggregator/social
signal found — marked single-source/unknown, not filled with plausible narrative.
Counter-search: "X migration away", "X outage" surfaced a relevant limitation the vendor
pages omit. Answer shape: adopt for a bounded pilot (decision the evidence supports),
full commitment blocked on (3), stopping rule = deadline, with the one search still worth
doing named. Confidence stated per sub-question, not one blended confidence.

## Checklist with pass/fail criteria

- [ ] Decision + what would change it stated before searching. FAIL: research with no
  decision it feeds, or no answer could change the plan.
- [ ] Each load-bearing claim: owner, exact wording/number, date, evidence, exact link,
  accessed date. FAIL: homepage/search-page citation.
- [ ] Independence checked. PASS: triangulating sources have different authors/data/methods.
  FAIL: citation chain traced to a single origin counted multiple times.
- [ ] Counter-evidence searched and reported, including when none found. FAIL: only
  supporting queries in the log.
- [ ] Contradictions weighed openly (tier/recency/method), never averaged. FAIL: two
  incompatible numbers blended into one.
- [ ] Layers labelled in final output: sources say / inference / unknown. FAIL: inference
  presented in source voice.
- [ ] Dead ends recorded (paywalled, nonexistent, unanswered). FAIL: gaps silently absent,
  implying coverage that does not exist.
- [ ] Stopping rule named (saturation or deadline) + what more time could change.
- [ ] Strength labelled per claim; high-stakes + missing/weak source triggered grill or
  grounding support, not a confident ship. FAIL: unproven claim in verified voice.

## Thresholds — starting points, not benchmarks

Starting points to adapt to stakes, not quality guarantees: low-stakes reversible decision —
one primary or two independent secondary sources per load-bearing claim; high-stakes or
irreversible — primary evidence plus explicit counter-search plus a second checker on
citations. Saturation starting point: two consecutive search rounds yielding no new
load-bearing claims or contradictions. Confidence language = source-of-truth strength: "verified" only for
primary + independent corroboration; "plausible" for single-source; "unproven"/unknown stays
unknown however plausible the fill-in feels.

## Anti-patterns

- **Citation stuffing:** many links, none supporting the specific sentence.
- **Summary-of-summaries:** researching the research instead of the primary material.
- **Expertise by engagement:** follower counts, comment gates, or production quality as
  evidence (see reel-refined rules).
- **False balance:** equal weight to primary data and an opinion post because both exist.
- **Question drift:** answering an easier adjacent question and delivering it as the asked one.
- **Unbounded research:** no deadline/stopping rule; thoroughness as procrastination.

## Reel-refined rules: lead magnets and claims

- **Comment-gate = marketing signal.** Go straight to the public source (repo/guide/paper); never comment/DM for access when the source is public, and never treat gate engagement as quality evidence.
- Label creator claims unproven (reply rates, agent counts, run rates, benchmarks) until primary evidence; verify repo identity — reels misspell owners and contradict star counts.
