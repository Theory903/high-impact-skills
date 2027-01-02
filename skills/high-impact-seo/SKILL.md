---
name: high-impact-seo
description: Harvest existing search demand and improve visibility in classic and AI answers using Search Console evidence. Use when auditing queries, CTR, titles, question content, or AI-answer presence. Not for paid ads (high-impact-marketing-hardcore), link schemes, inventing keyword volumes, or GTM/channel strategy (high-impact-gtm).
---

# High-Impact SEO

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Classify the job before touching a page:

1. **Harvest** — demand already reaches the site; convert more of it.
2. **Repair** — indexing, intent mismatch, or technical faults block demand.
3. **Expand** — proven adjacent demand justifies a new page or section.
4. **Do nothing** — no evidence of demand, or a better channel owns the outcome.

Default harvest: impressions prove a search engine connected the page to a real query; improving
CTR/answer quality beats chasing new topics on unproven assumptions.

## Working rules

### Start from Search Console, not a keyword tool

- Export queries/pages/clicks/impressions/CTR/position, fixed window; record window + filters.
- Never invent volumes/difficulty/forecasts; unsourced numbers = labelled assumption or omitted.
- Segment by page type/intent before averaging; blended CTR hides winners and broken pages.

### Find long question queries

Surface long question-shaped demand:

```regex
^(\S+\s+){7,}\S+$
```

- Matches queries of 8+ words.
- Read literally — a user stating a problem in full.
- Group by job, not wording: ten phrasings = one strong answer section, not ten thin pages.
- Landing page answers it in the first screen? Buried = move up; absent = add.
- Prefer impressions + weak CTR or position 4–20: proven demand, closable gap.

### Judge CTR against position-expected CTR

- Compare CTR against position-expected CTR for that result type; raw CTR alone means little.
- Expectation from own data: position bands, median CTR per band.
- Flag: high impressions, CTR ≪ band median (title/snippet/intent); strong CTR, weak position
  (authority/depth constraint).
- SERP features (snippets/ads/maps/AI answers) suppress CTR even at position 1 — note before blaming
  the title.
- One lever at a time (title/meta/opening answer); record change date.

### Optimise for AI answers without gaming them

- Direct answer first, plain language, then support; extractable structure.
- Use descriptive headings phrased as the questions users ask.
- Add specifics only the source can claim: first-hand data, named methods, dated observations, clear
  entity names.
- Keep facts consistent across pages; contradictions reduce trust.
- Cite primary sources for external claims and date-stamp updates.
- No entity stuffing, fake citations, manufactured consensus.
- Track AI-answer presence manually, small fixed query set; sampled observation, not a ranking metric.

### Content decisions

- Merge cannibalising pages when two URLs split one intent.
- Refresh before creating: update facts, examples, and internal links on pages with proven impressions.
- Internal-link strong pages → harvest targets; anchor = destination's answer, not "click here".
- Kill/noindex no-demand/no-role/no-links pages after checking the export window.

## Gates

- No recommendation without the export, window, and segment stated.
- No volume, forecast, or competitor claim without a named source.
- No title rewrite that promises what the page does not deliver.
- No new page until harvest and repair options are ruled out in writing.
- Technical faults (indexing/canonicals/rendering) before content work.

## Verification

- Re-pull same window length; CTR within position band, not raw clicks.
- Changed pages indexed, rendering new title/answer.
- Re-run question filter: targeted queries gained clicks/position/AI presence?
- Report what didn't move; flat after title change = intent/SERP-feature cause, not more titles.
- Sampling limits stated; minimum impression threshold before calling a win.

## Bring in support

Router approval gates apply (merge, publish, spend, client contact, access, data).

| Support skill | Call it when |
|---|---|
| high-impact-writing | Answer pages |
| high-impact-distribution | First visits and links |

## Worked example (hypothetical)

Input: traffic flat; founder wants fifty new blog posts. Decision: start from Search Console evidence — harvest long question queries already earning impressions at weak CTR, fix titles and intent match on proven pages, and refresh before expanding. Bad: publish volume against invented keyword demand. Output shape: harvest opportunity, query/page table with impressions, position and CTR versus expected, diagnosis, next action, measured versus assumed, verification date.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: Google Search Central documentation (developers.google.com/search) — Search Essentials, helpful/people-first content, title links, and AI-features guidance decide what is eligible and citable, not creator folklore; Google Search Console Help (support.google.com/webmasters) — Performance report definitions of clicks/impressions/CTR/average position behind every harvest claim; RFC 9309, Robots Exclusion Protocol (IETF, 2022) — what robots.txt can and cannot control; Schema.org vocabulary (schema.org) — structured-data types, used only where they match visible page content. Books: Eric Enge, Stephan Spencer & Jessie Stricchiola, *The Art of SEO* (4th ed., 2023) — technical/audit depth, dated on AI search; Eli Schwartz, *Product-Led SEO* (2021) — whether SEO investment beats other channels at all. Papers: Pranjal Aggarwal et al., "GEO: Generative Engine Optimization" (*KDD '24*, 2024) — measured visibility levers in generative answers (citations/statistics/quotations helped in its benchmark; keyword stuffing did not), treated as benchmark evidence, not a ranking guarantee.

## Output format

Audit/report ([output-formats](../../shared/output-formats.md)): harvest opportunity; table
query/page | impressions | position | CTR vs expected | diagnosis | next action.
Measured/sampled/assumption separated; risks, not-run, verification date.

## Reel-refined rules: citation and question harvest

- **Being cited is position one.** Be crawlable, publish clear structured facts, original data worth citing, and earn mentions from trusted sources; acronyms (AEO/GEO/AIO) collapse to that job.
- **Question-query harvest:** in Search Console, filter long question queries (e.g. 8+ words via regex), sort by impressions, prioritise high impressions + CTR under ~1% at positions 8–15; add the question verbatim as a heading on the ranking page and answer in the first two sentences. Useless without Search Console data; claimed click gains are unproven until measured.
- Analyst before writer: evidence first, approval gate between analysis, strategy, writing, technical and outreach steps.
