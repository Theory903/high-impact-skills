---
name: high-impact-research
description: Deep research method — question framing tied to a decision, source hierarchy with primary sources first, triangulation across independent sources, dated claim extraction, contradiction handling, citation discipline, and synthesis that labels inference. Use when a decision needs evidence gathered from documents, data, or the web before committing. Not for verifying a finished draft's claims, use high-impact-grounding; not for market campaign work, use high-impact-marketing; not for statistical analysis of datasets, use high-impact-data-science-hardcore.
---

# High-Impact Research

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Name the decision and what answer would change it; no finding could change the plan = stop. Question
must be answerable wrong: "Is X true, for whom, as of when?"

## Working rules

1. **Frame first:** question, decision, deadline, stopping rule (10). Split compound questions; own
   evidence each.
2. **Source hierarchy:** primary (dataset/filing/paper/transcript/product) > official statements >
   reputable secondary > aggregators > social. Cite the highest tier actually read.
3. **Go primary:** original behind every summary; retelling mutates claims.
4. **Triangulate independently:** different authors/data/methods, not citing each other. Two copies
   of one release = one source.
5. **Extract claims:** who, what exactly, when, on what evidence. No owner/date = opinion.
6. **Date everything;** newest primary for fast topics, flag old best-evidence. "Currently" needs an
   accessed date.
7. **Contradictions open:** report both, weigh tier/recency/method, say which you trust. Never
   average incompatible numbers.
8. **Exact links** + accessed date per load-bearing claim; search pages/homepages aren't citations.
9. **Three layers:** sources say / inference (labelled) / unknown. Never fill gaps plausibly.
10. **Stopping rule:** saturation or deadline, first reached; state which, and what longer might change.
11. **Search against your hypothesis:** strongest counter-evidence and dissenters.
12. **Record dead ends** (checked, paywalled, nonexistent) — bounds the conclusion, saves re-search.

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

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Answer: the finding, in one or two sentences, with confidence
Question + decision: what was asked and what it feeds
Evidence table: claim | source (tier, date) | link | accessed
Contradictions: where sources disagree and how they were weighed
Inference: conclusions drawn beyond the sources, labelled
Unknowns: gaps, dead ends, single-source claims
Stopping rule: saturation or deadline — and what more time could change
Next: decision this enables, or the one search still worth doing
```
