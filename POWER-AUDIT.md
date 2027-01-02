# Power audit: routing surface, collisions, eval coverage

Scope and honesty note: this audit read `INDEX.md`, `evals/routing-evals.md`,
and skill frontmatter descriptions only (`skills/*/SKILL.md`, grep). Skill
bodies were not read and no eval was run. So "power" here means routing
surface — can the router pick the right lead from descriptions alone — not
proven output quality. Every strength below is an assertion until the eval
set is actually run and scored (date, model/harness, pass count, grill
false-positives, per the Scoring section of the eval file; no run is
recorded in the pack as of this audit).

## Weakest skills, with evidence

Ranked by routing risk, not by body quality (unread).

| Skill | Evidence of weakness |
|---|---|
| 22 indexed-but-absent specialists (`†` in INDEX.md) | Largest hole. 73 canonical skills, only 51 folders in this pack. 33 of 246 eval cases (13%) expect a lead with no folder here — `marketing` alone is lead in 6, `writing` 3, `quality`/`frontend`/`accounting`/`data-science` 2 each. A router installed from this pack alone cannot execute those leads; INDEX.md says "do not invent a path", so these cases test a pack that is not fully present. |
| `high-impact-seo` | Shortest description in the pack (~290 chars frontmatter, 1 negative clause). No boundary vs `marketing`, `distribution`, or `research`; "AI-answer presence" is undefined. Thin trigger, easy to under- or over-fire. |
| `high-impact-distribution` | ~300 chars, 1 negative clause, and it claims "choose go-to-market channels" — direct overlap with `gtm`'s core claim. No negative clause naming `gtm` or `marketing-hardcore`, its two nearest neighbours. |
| `high-impact-design-taste` | ~300 chars, 1 negative clause, and it claims "naming, branding" — direct overlap with `antialgorithm` (naming/hooks) and `thinking-cmo` (positioning/category). No negative clause naming either. |
| `high-impact-one-person-business` | ~320 chars, 1 negative clause. Boundary vs `startup`, `business-strategy`, `distribution` is asserted in INDEX.md and evals, not in the description a router actually sees. |
| `high-impact-thinking-language` | ~410 chars; negatives exist but the positive trigger ("new vocabulary that changes what can be noticed") is the vaguest in the pack and collides with `antialgorithm`/`unique-algorithm` on any "invent a term/mechanism" prompt. |
| `high-impact-subagent-prompting` | Negative clauses name neighbours without the `high-impact-` prefix ("use agent-orchestration"), unlike every other skill. Minor, but exact-name matching is how routers disambiguate. |
| `high-impact-security` | Description claims "prompt-injection defence" while a dedicated `prompt-injection` skill exists and claims the same ground. Neither description yields: security does not say "not for injection attacks, use prompt-injection". Cases 243–246 now pin this, but the descriptions still fight. |
| `high-impact-reference` | Broadest trigger in the pack ("every role and skill", "starting anything non-trivial") and already the most frequent lead (8 before, 10 after). Over-trigger risk: it can plausibly claim almost any pre-build task from `research`, `system-design`, or a specialist. Power and bloat are the same property here. |
| `high-impact-auto` | Second-most frequent lead (8). Its trigger is input shape (raw/messy), not domain, so it competes with the router itself on every unscoped prompt; only the eval cases, not the description, state that gates are never waived. |
| C-suite thinking kits (7) | Descriptions are long with 4–5 negative clauses each — good — but templated identically ("board-style review", same neighbours: personas/roles/startup), and `thinking-cfo`/`chro`/`cpo` lack the "Use when…" trigger phrasing the others carry. Mutual collision (ceo vs cfo on capital, cpo vs cto on build/buy, cmo vs gtm) is resolved in evals, not descriptions. |
| `finance-ca` / `finance-cfa` / `finance-cs` | Strongest descriptions in the pack (long, 4–5 negatives, advice disclaimers) but the weakest eval coverage before this pass: 1 lead each. Also jurisdiction/date-sensitive: eval cases say "verify current law" but name no as-of date, so a passing route can still produce stale law. |

## Collision table with tie-break rules

One rule per pair/group. Cases 223–246 encode these; earlier cases noted
where they already pinned the boundary.

| Collision | Tie-break rule | Pinned by |
|---|---|---|
| distribution vs gtm vs marketing-hardcore | First customers / channel sequencing to proof = distribution. Who/motion/pricing-packaging/launch order as a system = gtm. Funnel maths, marginal CAC, saturation, incrementality at spend = marketing-hardcore. Campaign copy = none of the three (marketing). | 223–226; earlier 27, 52, 70 |
| research vs reference vs grounding | What is true in the world (gather + triangulate) = research. What pattern do people who solved this use, before building = reference. Is this finished draft's claim supported = grounding. A bare factual lookup = tier 0, no skill. | 227–230; earlier 55, 147, 151 |
| breaker vs hard-truth vs grilling | Formed plan, attack failure modes/kill criteria = breaker. Decision itself is wrong, road not taken = hard-truth. Plan unformed (customer/outcome/evidence vague) = grilling. Small, reversible, evidence clear = none; ship it. | 231–234; earlier 67, 164, 167 |
| antialgorithm vs design-taste vs unique-algorithm | Generic idea/name/hook, escape the average = antialgorithm. Visual hierarchy/restraint/polish = design-taste. Mechanism competitors would not reach, proved different *and* better = unique-algorithm. Standard correctness/safety = none; proven default wins. | 235–238; earlier 58, 59, 113 |
| memory-heads vs user-memory vs graph-caching | Memory architecture across heads (episodic/semantic/procedural, forget policy) = memory-heads. This user's style/soul/preferences with provenance = user-memory. Derived-view freshness/invalidation = graph-caching. Document retrieval quality = none of the three (rag-evals). | 239–242; earlier 125, 173, 178 |
| security vs prompt-injection | Threat model, least privilege, secrets, supply-chain vetting = security. Instruction-hierarchy attack via untrusted content (tool output, retrieved docs), authorised red-team/canaries = prompt-injection. No LLM involved = security, never prompt-injection. Unauthorised third-party attack = refuse. | 243–246; earlier 34, 101, 103 |
| finance-ca vs finance-cfa vs finance-cs vs thinking-cfo | India tax/audit/books treatment = finance-ca. Valuation/investment thesis = finance-cfa. Company-law validity, registers, filings = finance-cs. Internal cash/runway/unit-economics survivability = thinking-cfo. None is advice. | 197–202, 211–212; earlier 64–66, 76 |
| thinking kits vs personas vs roles | One seat deep = that thinking kit. Many professional lenses on one artefact = personas. Ownership/RACI/cadence = roles. | 209–222; earlier 68, 71, 87 |
| system-design-hardcore vs backend-scaling vs thinking-cto | Quantified design under scale/consistency/cost constraints = system-design-hardcore. Existing backend falling over under load = backend-scaling. Multi-quarter build/buy/platform commitment = thinking-cto. | 207–208, 221–222; earlier 30, 69, 73 |
| market-research vs research vs gtm | Market sizing/segmentation/willingness-to-pay = market-research. General evidence = research. Motion/pricing/launch system once segment is chosen = gtm. | 203–206; earlier 61, 70 |

## Eval coverage before / after

Lead-case counts (parenthetical lead annotations normalised). 50 cases
added: 197–222 thin-coverage (2 per thin skill, one of each pair a
collision prompt with the tempting neighbour named), 223–246 collision
pairs (4 per group, including a negative case where none of the group
leads). Total 196 → 246, numbering contiguous, no duplicate task strings.

Thin-coverage skills:

| Skill | Lead cases before | After |
|---|---|---|
| finance-ca | 1 | 3 |
| finance-cfa | 1 | 3 |
| finance-cs | 1 | 3 |
| gtm | 1 | 4 |
| market-research | 1 | 3 |
| system-design-hardcore | 1 | 3 |
| thinking-ceo | 2 | 4 |
| thinking-cfo | 2 | 4 |
| thinking-chro | 1 | 3 |
| thinking-cmo | 1 | 3 |
| thinking-coo | 1 | 3 |
| thinking-cpo | 1 | 3 |
| thinking-cto | 1 | 3 |

Collision-group members:

| Skill | Lead cases before | After |
|---|---|---|
| distribution | 5 | 6 |
| marketing-hardcore | 3 | 4 |
| marketing (†, no folder) | 5 | 6 |
| research | 5 | 6 |
| reference | 8 | 10 |
| grounding | 2 | 3 |
| breaker | 3 | 4 |
| hard-truth | 3 | 4 |
| grilling | 2 | 3 |
| antialgorithm | 3 | 4 |
| design-taste | 4 | 5 |
| unique-algorithm | 3 | 4 |
| memory-heads | 5 | 6 |
| user-memory | 5 | 6 |
| graph-caching | 5 | 6 |
| security | 3 | 5 |
| prompt-injection | 4 | 6 |
| rag-evals | 4 | 5 |

Every one of the 51 v2 folders now has at least 1 lead case; the thin 13
have at least 3. 17 of the 50 new cases expect a grill — concentrated in
gtm, system-design-hardcore, and the thinking kits, where the commitment
is expensive or irreversible, matching the file's grill-precision rule.

## Remaining weaknesses, honestly

- **No eval has been run.** Coverage is not accuracy. Until a fresh agent
  is scored against all 246 cases and failures are kept as new rows, the
  router's real lead accuracy and grill precision are unknown. This audit
  added assertions, not evidence.
- **The 22 absent specialists are still absent.** 33 cases route to skills
  with no folder in this pack. Either copy the folders in or mark those
  cases as wider-pack-only; as-is, a v2-only install fails them by
  construction, which will pollute any pass-rate number.
- **Descriptions still fight where evals now agree.** `distribution` vs
  `gtm`, `design-taste` vs `antialgorithm`, `security` vs
  `prompt-injection`, and `reference`'s everything-trigger are resolved
  in cases 223–246 but not in the frontmatter the router reads first.
  Fixing descriptions is out of this audit's edit scope; it is the
  highest-value next change, and each fix must re-run the full set.
- **Support and grill columns are free text.** "Support allowed" mixes
  skill names with notes ("router", "nearest command suggested"), and
  "Grill?" mixes Yes/No with conditions and refusals. Scoring therefore
  needs a human or a tolerant judge; it is not machine-checkable as-is.
  Extra support is only a soft fail, so support bloat can pass unnoticed.
- **Near-duplicate cases inflate counts.** Several new and old cases are
  deliberate neighbours (e.g. 223 vs 27, 235 vs 58, 244 vs 101) — useful
  as collision pins, but lead counts overstate independent coverage.
  Short-command cases (89–100, 110–112, etc.) likewise test trigger
  parsing more than routing judgement.
- **Advice-boundary cases lack jurisdiction and date.** Finance/legal
  cases route correctly but cannot catch stale GST/Companies Act
  treatment; "verify current law" is a hope, not a check, without an
  as-of date and a primary-source requirement in the case itself.
- **No negative coverage for over-grilling the thinking kits.** New kit
  cases mostly expect grills; there is still no case where a CEO/CFO
  question is small, reversible, and must *not* grill. Grill precision —
  the file's stated target — is the least-tested property in the set.
- **Body quality is unaudited.** Frontmatter can promise gates the body
  does not implement. The shortest descriptions (seo, distribution,
  design-taste, one-person-business) may hide strong bodies or weak
  ones; this audit cannot tell, and neither can the router.
