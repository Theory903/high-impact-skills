# Cleanup Report: KISS / DRY / bloat + compact notation

Date: 2027-01-01. Scope: whole v2 pack. No push, no email. No skill deleted.

## Totals

| Measure | Before | After |
|---|---:|---:|
| Full pack lines (73 files) | 11,401 | 10,869 total across 126 files incl. compact + 2 new shared docs |
| Skills A–M (24) | 3,272 lines / 27,893 words | 1,978 lines / 26,515 words (−40% lines, −4.9% words; most line cut is unwrapping) |
| Skills N–Z (25) | ~3,503 lines | words −13% to −44% per file (see track table in audit notes) |
| GUIDE+INDEX+README+router+agents+commands | 1,625 lines | 1,189 lines (−27%) |
| response-types + output-formats | 495 lines / 3,182 words | 374 lines / 2,336 words (−27%) |
| Compact skills (51) | 49,037 words full | 24,055 words compact (−51% words; slash-compounds flatter wc, true token saving lower but >⅓) |
| Compact lines | 5,243 full skill lines | 1,607 compact lines |

Honest note: line counts flatter Track A (70-column unwrap). Word counts are the real measure. Compact word saving likewise overstates token saving somewhat; still comfortably past the one-third test on every skill (min 34.8%).

## Duplicates extracted / removed

- Shared-protocol boilerplate (3 wrapped lines × ~40 skills) → one reference line.
- Generic router-approval paragraph deleted from 11 skills; covered by shared gates reference. Skill-specific gates kept.
- `Follow output-formats. Default:` intros deleted; output blocks kept.
- README per-skill map (~110 lines duplicating INDEX) → grouped summary linking INDEX.
- INDEX chain-membership block and persona table → GUIDE/personas as sole sources.
- agents-index specialist lists → class counts + INDEX link.
- response-types format bodies → output-formats canonical (14 formats); response-types is selector + exact headers only.
- GUIDE 21 chains compressed to trigger → sequence → gates/output.
- Router collision prose compressed to grouped bullets; task-signal tables kept verbatim.

## Stale counts fixed

- agents-index 57 → 72 specialists, 8 classes.
- INDEX chains 1–12/13–17 markers → chains 1–21 in GUIDE; chain 14 lead corrected.
- Canonical everywhere: 73 = 1 router + 72 specialists; 51 v2 folders; 22 indexed-only.

## Compact notation + flight-manual style

- `shared/compact-notation.md`: grammar, gate codes G/APPR|EVID|AR|CHK|LIM, routing/output codes, !WARN/!CAUT/>NOTE, challenge-response, brevity codes, LIM/PF blocks, readability guardrails.
- `shared/flight-manual-style.md`: 8-section anatomy, do-verify vs read-do, memory items ≤5, normal/abnormal/emergency, limits, preflight. Original wording, conventions only, no military text copied.
- `compact/<skill>.md` for all 51 skills: USE/NOT, LIM, PF, rules, gates, CHK, SUP, OUT. Full prose wins disputes.
- Router §10: load compact by default for execution, full for audit/teaching/disputes; abnormal = stop/state/escalate; emergency = stop harm → preserve evidence → notify → diagnose.

## Overlaps resolved / merge candidates (not deleted)

Resolved by scoping/collision rules: auto vs router, reference vs research vs grounding, templates vs reference, hard-truth vs breaker vs grilling, lazy-smart vs templates/hardcore-coding, user-memory vs memory-heads/graph-caching.
Merge candidates for owner decision:
1. antialgorithm ↔ design-taste (near-verbatim average-idea rules; design-taste could reference antialgorithm).
2. distribution ↔ gtm ↔ marketing-hardcore ↔ market-research (ICP/channel/KILL overlap).
3. grilling ↔ breaker ↔ hard-truth stop-rule template → shared.
4. research ↔ reference evidence rules → shared; pattern-recognition third leg.
5. security ↔ prompt-injection (also fix: security support table omits prompt-injection).
6. 7 thinking-* seats share skeleton → shared seat template.
7. Per-skill output blocks vs canonical formats → "Type: X; deltas:" (biggest remaining DRY win).
8. `/hi patterns` vs `/hi pattern` confusable; alias/merge is owner call.
9. Dangling references to 22 indexed-only skills (accounting, backend, writing, etc.) — planned folders or remove references at merge.
10. Structural inconsistency: grilling/graph-caching/memory-heads heading variants.

## Validation

- Frontmatter name = folder, not-for present: 51/51.
- Compact files: 51/51 present.
- Internal links: 0 broken across 126 files.
- Short commands: 96 unique (mentions repeat in examples only).
- Routing evals mention every skill; 184 cases.
- Counts consistent: 73 canonical, 51 v2 folders.

## Remaining bloat risks

- Gates repeat in README/GUIDE/router/agents-index/short-commands — deliberate standalone safety; single-sourcing needs accepting non-standalone router.
- Compact + full doubles maintenance: edit full first, regenerate compact, evals should test both.
- Evals specified, not yet run live. Licence since added (Apache-2.0). Private duwality skill since removed on this branch; remains on main/history until merge.
