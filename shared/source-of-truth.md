# Source of Truth

Canonical hierarchy and proof rules for every load-bearing external
claim in this pack. [reference-sources.md](reference-sources.md) maps
*where* to look per domain; this file decides *how much a source
proves*. Reasoning: [reasoning-protocol.md](reasoning-protocol.md).
Presentation: [output-formats.md](output-formats.md).

## Hierarchy — highest tier that can answer wins

| Tier | Source | Proves / limits |
|---|---|---|
| 1 | **Primary / official docs & standards** — original data, filings, transcripts, product behaviour, official documentation, statute/regulator text, standards/RFCs | What is so, for its date/version/jurisdiction. First stop for APIs, laws, prices, policy, limits, availability. |
| 2 | **Peer-reviewed / academic** — systematic reviews and meta-analyses first, then peer-reviewed studies with method shown | Effects and mechanisms, within the studied population. Preprints are *not* peer-reviewed: label them, weigh as tier 3–4. |
| 3 | **Canonical books & pattern catalogues** — durable, named, editioned works | Principles and patterns that outlast tooling. Never proof of a current price, API, law, or statistic; check edition and date. |
| 4 | **Reputable practitioner** — named author, production detail, numbers, method, admitted failures | That it worked somewhere, under stated forces. Vendor material sits here with its incentive labelled: capability claims only, never neutral evidence. |
| 5 | **Blogs, social, forums, aggregators, AI summaries** | Leads back to tiers 1–4 only. Never sole support for a load-bearing claim; engagement is not evidence. |

Drop a tier only when the higher tier is silent, and say so.
Two pages copying one origin are one source.

## Rules

1. **Primary over summary.** Follow every summary, quote, and
   statistic back to its origin; cite the highest tier actually
   read. A claim known only through retellings is downgraded, not
   repeated in the origin's voice.
2. **Volatile facts are re-verified live and dated.** Prices, API
   behaviour, law, policy, versions, availability, and current
   statistics are checked at use time from tier 1, with source
   date/version and accessed date recorded. A stale volatile fact
   is unproven, however good its original source.
3. **Cite in the output, not just in notes.** Each load-bearing
   claim traces to an exact source — link, document + section, or
   dataset — with author/organisation and date. Homepages, search
   pages, and AI answers are not citations. A citation must
   support its sentence, not merely its topic.
4. **Label claim strength.** *Verified* — tier 1–2 support, or
   independent triangulation, actually read. *Plausible* — credible
   but indirect, single-source, practitioner-only, or contested.
   *Unproven* — tier 5, memory, creator/vendor assertion, or no
   source found. Inference is labelled separately from all three.
5. **Never invent bibliographic detail.** No fabricated citations,
   DOIs, quotes, page numbers, editions, authors, dates, or links.
   A detail that cannot be verified is omitted and the claim marked
   unverified — never reconstructed into a plausible-looking one.
6. **Thin or contested evidence is stated, not smoothed.** Show the
   counter-evidence, weigh tier / recency / method / independence,
   and say which side the output trusts and why. Never average
   incompatible numbers; never give tier 5 equal weight with tier 1
   for balance.
7. **Search against the conclusion.** Proportionate to stakes, look
   for the strongest counter-evidence and dissent before finalising;
   report it, including "searched, none found".
8. **State what would change my mind.** Every research-backed
   conclusion names the evidence that would flip it, so the reader
   can tell a finding from a preference.

## Enforcement gate

High stakes (irreversible, public, client-facing, money, legal, or
safety) plus a load-bearing claim resting on tier 5, a single weak
source, or no source: **stop**. Grill the decision owner
(high-impact-grilling) or bring in support — high-impact-research
to gather evidence, high-impact-grounding to audit citations —
before shipping. Until then the claim is removed or downgraded to
plausible/unproven in the output itself. Low stakes and reversible:
label the strength honestly and proceed; do not manufacture
certainty to fill the format.

## Checklist

- [ ] Highest answering tier used; any tier-drop stated. FAIL: blog
  cited where official docs exist.
- [ ] Primary read, not a summary of it. FAIL: citation chain ends
  at a retelling.
- [ ] Volatile facts re-verified live, dated, accessed date shown.
- [ ] Every load-bearing claim cited exactly and labelled
  verified / plausible / unproven.
- [ ] No invented citation, DOI, quote, page, or edition.
- [ ] Counter-evidence searched and shown; thin/contested said
  plainly; what-would-change-my-mind named.
