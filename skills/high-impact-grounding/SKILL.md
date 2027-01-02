---
name: high-impact-grounding
description: Grounding and verification of outputs — every load-bearing claim tied to retrieved evidence, quote vs paraphrase rules, date/source/author checks, numeric recomputation, identifier exactness, uncertainty labels, and a claim-to-source audit trail. Use when checking a draft, report, email, or AI-generated text before it is published or sent. Not for doing the research itself, use high-impact-research; not for final client-email craft or the send decision, use high-impact-writing (grounding checks its claims); not for final client-email craft or the send decision, use high-impact-writing (grounding checks its claims); not for RAG retrieval metrics, use high-impact-rag-evals; not for code correctness, use high-impact-quality.
---

# High-Impact Grounding

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [source-of-truth](../../shared/source-of-truth.md) (hierarchy, strength labels, enforcement gate) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Decide what this text will cost if it is wrong: a private note, a client deliverable, a public claim, a sent email. Stakes set the depth. Then extract the load-bearing claims — the ones a reader will act on or repeat — and verify those first. Verifying every adjective while a wrong number ships is theatre.

## Working rules

1. **Tie every load-bearing claim to retrieved evidence.** A claim is grounded only when a specific source in hand supports it — a document, record, measurement, or page actually opened. Memory, plausibility, and "common knowledge" are not evidence.
2. **Quotes are verbatim or they are not quotes.** Quoted text must match the source character for character, with omissions marked. Paraphrase must not strengthen, soften, or sharpen what the source said; if the source hedged, the paraphrase hedges.
3. **Check date, source, and author.** Who said it, when, and in what capacity? A statistic from an old period, a vendor's own marketing, or an anonymous post each carry different weight — and the text must not present them as more than they are.
4. **Recompute every number.** Redo the arithmetic, check units, denominators, base rates, and percentage points vs percent. Confirm the number in the text is the number the source gives, for the period and population the text claims.
5. **Identifiers are copied, never recalled.** Names, URLs, email addresses, account/order numbers, dates, and titles are copied character for character from the source. A plausible-looking identifier written from memory is a defect, not a detail.
6. **Label uncertainty honestly.** Mark claims verified (evidence in hand), observed (sampled or anecdotal), assumed (belief or analogy), or unknown; external claims also carry source-of-truth strength — verified / plausible / unproven — by tier. Never let an assumption ride in the same confident voice as a verified fact.
7. **Refuse to fill gaps.** When evidence is missing, the output says so in place — "not verified", "no source found" — rather than smoothing over with invented detail.
8. **Check the citation exists and supports the sentence.** The checker — not the author — opens every cited source: it resolves, is the work named (author, date, edition, DOI, page, quote all real, none invented), sits at the tier claimed, and contains the supporting passage. A real link to a real page that does not contain the claim is still ungrounded. Any failure: downgrade or cut the claim.
9. **Hunt the AI tells.** Generated text invents citations, blends two sources into one, upgrades correlation to causation, and states precise numbers with no provenance.
10. **Keep the audit trail.** Record claim → source → verdict for every load-bearing claim, so another person can re-check the work without redoing it. Verdicts: supported, unsupported, contradicted, or unverifiable.
11. **Fix by downgrading, not decorating.** An unsupported claim is removed, hedged to match its evidence, or sent back for research. Adding "reportedly" or a vague attribution to a claim nobody made is laundering, not grounding.
12. **Enforcement:** volatile facts (prices, APIs, law, policy, versions) re-verified live and dated, or marked unproven; thin/contested evidence and counter-evidence shown, with what would change the verdict. High stakes + unsupported load-bearing claim = verdict *not safe*: grill the owner or bring in high-impact-research support; approval to ship anyway must name those claims (Gates).

## Gates — stop and get explicit approval

- Publishing or sending text that still contains unsupported load-bearing claims — approval must name those claims.
- Quoting private messages, client material, or personal data in anything leaving the workspace.
- Overriding a contradicted verdict because the claim is convenient, expected, or already promised to someone.

## Verification

- Produce the audit table and confirm every load-bearing claim has a row; count supported vs unsupported vs contradicted.
- Spot-check identifiers against sources character for character, including URLs actually resolving to the cited page.
- Confirm every citation exists as cited (no invented DOI/quote/page/edition) and its passage supports its sentence; record tier + strength per claim.
- Recompute numbers independently from source inputs, not from the draft's own intermediate figures.
- Confirm uncertainty labels survive into the final text, not just the audit — the reader sees the same honesty the checker saw.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-research | Evidence is missing and must be gathered, not just checked |
| high-impact-rag-evals | The question is retrieval quality, not this text's claims |
| high-impact-quality | The artefact under check is code and its correctness |
| high-impact-marketing-hardcore | Marketing claims need their economics verified too |
| high-impact-grilling | The draft's premise itself may not survive questioning |

## Worked example (hypothetical)

Input: pitch draft claiming "cuts costs 40%" and "10,000 users." Decision: audit each load-bearing claim against retrieved evidence; the 40% traces to one pilot without denominator, and users are signups, not actives — relabel both with source, date, and strength, or cut them before sending. Bad: keep confident wording because arithmetic checks out. Output shape: verdict, claim-by-claim audit table, recomputed numbers, identifiers checked, uncertainty labels, gaps, next action.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md) is the primary
source for this skill, together with the claim-to-source audit it produces;
no external standard certifies a draft as grounded. Official/standards:
Crossref metadata (crossref.org) — existence and identity of DOI-registered
works before a citation is trusted; W3C *PROV-O: The PROV Ontology*,
Recommendation (2013, w3.org) — entity/activity/agent provenance vocabulary
for the audit trail. Books: Wayne C. Booth, Gregory G. Colomb, Joseph M.
Williams, Joseph Bizup & William T. FitzGerald, *The Craft of Research*
(2016) — claims, evidence, and engaging sources honestly; Carl T. Bergstrom
& Jevin D. West, *Calling Bullshit* (2020) — checking quantitative claims in
the wild; Darrell Huff, *How to Lie with Statistics* (1954) — denominator,
sample, and average traps behind recomputation. Papers: William H. Walters &
Esther Isabelle Wilder, "Fabrication and errors in the bibliographic
citations generated by ChatGPT" (*Scientific Reports*, 2023) — invented
citations as a measured failure mode, hence existence checks; Ziwei Ji et
al., "Survey of Hallucination in Natural Language Generation" (*ACM
Computing Surveys*, 2023) — taxonomy of fluent but unsupported generated
text.

## Output format

```text
Verdict: safe to publish/send, safe after fixes, or not safe — why
Audit table: claim | source (tier) | strength | verdict | fix applied or needed
Numbers: recomputed values, units/denominators checked
Identifiers: names/URLs/numbers confirmed character for character
Uncertainty: claims labelled observed / assumed / unknown
Gaps: what could not be verified and what would verify it
Next: publish, fix listed items, or send back for research
```

## Reel-refined rules: claim hygiene

- Separate verified facts, attributed claims and invented numbers in every deliverable; arithmetic being correct does not evidence a business. Re-verify stars/licences/programme terms at use time; they drift.
- **Whose number is it? (reel 43).** Entity total vs partner share, gross vs net, signups vs actives, period and denominator stated for every published figure. Mixing scopes across a comparison (JV total loss vs one partner's share) fabricates the trend even when each number is real.
