# Audit: high-impact-skills v2 pack

Audited 1 Jan 2027, local pack only. Nothing pushed, nothing emailed.
Scope: every file in this folder — 49 Markdown files before this
audit, 36 skill folders (router + 35 v2 specialists), canonical
total 1 router + 57 specialists = 58 with the 22 existing indexed
specialists that merge in at publish time.

## Checks run

| Check | Result |
|---|---|
| Frontmatter present, name = folder | Pass, 36/36 |
| Description with Not-for routing | Pass, 35/35 specialists |
| Internal Markdown links resolve | Pass, 0 broken |
| Count consistency README/GUIDE/INDEX/router/CHANGELOG | Pass after fix below; historical counts in CHANGELOG marked superseded |
| Short-command conflicts | Pass, 75 commands, all unique |
| Approval/evidence/grounding gates present | Pass after fix below |
| Finance/legal caveats | Pass: CFA/CA/CS/CFO/CHRO/startup all carry not-advice + verify-law/professional boundaries |
| Persona impersonation | Pass: archetypes only, named-person impersonation explicitly banned in personas, router, short-commands, eval 88 |
| Invented numbers/benchmarks | Pass: no benchmark claims found; example targets labelled illustrative; no tax rates/thresholds/deadlines stated |
| Eval collision coverage | Pass: 100 routing cases incl. negatives, fast/cheap tiers, short commands |
| Fast-cheap routing consistency | Pass: router, GUIDE, INDEX, evals 81–86 aligned; quality floor stated |
| Duplicated boilerplate | Acceptable: shared reasoning/output/response files referenced; per-skill structure is intentional template, content differs |

## Findings and fixes applied

1. **Missing Bring-in-support sections** in 8 early v2 skills
   (agent-orchestration, backend-scaling, design-taste,
   distribution, one-person-business, rag-evals, security, seo).
   Fixed: support table + explicit approval-gate line added to each.
2. **Stale count in PHASE0-FIXES.md** (1 + 31 = 31 folders, also
   arithmetically wrong). Fixed to 1 router + 57 specialists = 58.
3. **Grilling skill uses different headings** (When to grill /
   frontier method / Output) instead of template sections.
   Accepted: content covers first decision, gates, verification
   and output; renaming would churn a working skill. Noted, not fixed.
4. **README/GUIDE/router carry no hard total** by design; INDEX and
   CHANGELOG carry the canonical 58. Consistent, no contradiction.

## Remaining risks

- **22 existing specialists not in this folder.** Their text was
  read during the original audit but not re-audited line-by-line
  here; merge must reconcile descriptions with new neighbours
  (marketing vs gtm/thinking-cmo, data-science vs hardcore,
  system-design vs hardcore, accounting vs finance-ca).
- **Private-project skill removed** from this branch
  (duwality-backbone deleted 2027-01-01); it remains on main and in
  git history until this PR merges. See PHASE0-FIXES.md.
- **No licence file yet.** Intended MIT pending Abhi's confirmation;
  do not publish as open source until LICENSE lands.
- **Routing evals are specified, not yet run** against a live
  harness. 100 cases ready; run before claiming routing quality.
- **Finance/legal content ages.** CA/CS skills instruct verifying
  current law; keep that instruction, never hard-code rates/dates.
- **Skill count is large (58).** Install router + grilling first,
  add specialists as needed; installing all at once may degrade
  routing in some harnesses. README already advises this.
- **Two scripts in existing repo** (scope_inventory.py,
  check_dcf.py) still need a safety read before promotion.

## Readiness verdict

**Ready for a GitHub branch + PR for Abhi's review**, provided the
PR also applies Phase 0: licence file, privatise/remove the
private-project skill, generalise the sprint skill, merge the 22
existing specialists with description reconciliation, and run the
100 routing evals. Not ready to merge to main or announce publicly
until those land and Abhi approves.

## Addendum — injection, subagent prompting, live evals, uniqueness, memory/caching

Added 7 skills (prompt-injection, subagent-prompting, live-evals,
unique-algorithm, thinking-language, graph-caching, memory-heads),
evals/live-eval-rubrics.md, evals/prompt-injection-tests.md (12
authorised canary cases), examples/benchmark-examples.md,
shared/quality-floor.md, 8 short commands, routing evals 101–130.

Validation re-run: 43 skill folders, 62 Markdown files, ~9,139
lines; frontmatter/name/description pass for all skills; internal
links 0 broken. Short-command scan: 83 rows, 82 unique; the one
repeat is `/hi status` appearing in both table and examples, not a
conflict. Canonical total now 1 router + 64 specialists = 65.

Safety checks: prompt-injection skill is defensive/authorised-only
with explicit refusal for unauthorised third-party attacks;
unique-algorithm/thinking-language use honest cognitive-strategy
framing, no literal neural-rewiring or guaranteed-competitor claims;
benchmark examples label real pattern vs illustrative, no invented
client facts; graph-caching forbids caching money/permissions;
memory-heads requires consent, provenance, deletion incl. derived
data, and quarantines instruction-shaped memories.

Remaining risks at time of writing: licence then pending (Apache-2.0 since added), private duwality skill then still public (since removed on this branch), routing/live evals specified not yet
run live, existing 22 specialists need description reconciliation
at merge. Verdict unchanged: ready for branch + PR review.

## Addendum — auto skill-calling and think-like

Added 2 skills (auto, think-like), GUIDE chain 18, 4 short
commands (`/hi auto`, `/hi think-like`, `/hi einstein`,
`/hi feynman`), routing evals 131–146.

Validation re-run: 45 skill folders, 64 Markdown files, ~9,653
lines; frontmatter/name/description/not-for pass for all skills;
internal links 0 broken. Short-command scan: 86 rows, 86 unique,
no conflicts. Canonical total now 1 router + 66 specialists = 67.

Safety checks: think-like is documented-style only — impersonation,
invented quotes, and endorsement claims explicitly banned, era
limits stated and updated with current knowledge, evidence outranks
archetype; auto never waives approval gates, never auto-sends/
publishes/spends, low-confidence money/client/production routes
stop for one question, wrong routes must be declared and rerouted,
routing decisions logged for evals.

Remaining risks at time of writing: licence then pending (Apache-2.0 since added), private duwality skill then still public (since removed on this branch), routing/live evals specified not yet
run live, existing 22 specialists need description reconciliation
at merge. Verdict unchanged: ready for branch + PR review.

## Addendum — reference-first pattern finding

Added 1 skill (high-impact-reference), shared/reference-sources.md,
GUIDE chain 19, 2 short commands (`/hi reference`, `/hi patterns`),
routing evals 147–156.

Validation re-run: 46 skill folders, 66 Markdown files, ~10,015
lines; frontmatter/name/description/not-for pass for all skills;
internal links 0 broken. Short-command scan: 88 rows, 88 unique,
no conflicts. Canonical total now 1 router + 67 specialists = 68.

Safety checks: reference is adapt-not-copy — licence/attribution
check required before reusing code, text, diagrams or data;
unknown licence means idea only; vendor material labelled;
stale/conflicting guidance flagged and weighed by tier/recency;
finance/legal patterns route to primary regulator/standard sources
with verify-current-law and not-advice boundaries; failure-first
search required so success-story marketing cannot pass as evidence.

Remaining risks at time of writing: licence then pending (Apache-2.0 since added), private duwality skill then still public (since removed on this branch), routing/live evals specified not yet
run live, existing 22 specialists need description reconciliation
at merge. Verdict unchanged: ready for branch + PR review.

## Addendum — templates, pattern recognition, hard truth

Added 3 skills (high-impact-templates,
high-impact-pattern-recognition, high-impact-hard-truth),
GUIDE chain 20, 4 short commands (`/hi template`, `/hi pattern`,
`/hi hard-truth`, `/hi road-not-taken`), routing evals 157–168.

Validation re-run: 49 skill folders, 69 Markdown files, ~10,495
lines; frontmatter/name/description/not-for pass for all skills;
internal links 0 broken. Short-command scan: 92 rows, 92 unique,
no conflicts. Canonical total now 1 router + 70 specialists = 71.

Safety checks: pattern recognition is ethical-bounded — own
accounts, public ad libraries and consented data only; scraping,
fake accounts, individual profiling and creative copying refused.
Mindset reading requires evidence over projection. Hard truth is
anti-sycophancy with respect: steelman first, evidence over vibes,
owner decides after informed pushback, refusal only for safety/
legality/consent/gates. Templates carry fill-check and anti-example
discipline; filled form is not evidence, grounding still applies.

Remaining risks at time of writing: licence then pending (Apache-2.0 since added), private duwality skill then still public (since removed on this branch), routing/live evals specified not yet
run live, existing 22 specialists need description reconciliation
at merge. Verdict unchanged: ready for branch + PR review.

## Addendum — lazy-smart, user memory, git workflow, anti-rework

Added 2 skills (high-impact-lazy-smart, high-impact-user-memory),
shared/git-workflow.md, shared/anti-rework.md as a standing router
gate (section 4b), GUIDE chain 21, 4 short commands (`/hi lazy`,
`/hi reuse`, `/hi mvp-prod`, `/hi style-memory`), routing evals
169–184. Templates/grilling/lazy-smart cross-reference anti-rework.

Validation re-run: 51 skill folders, 73 Markdown files, ~11,370
lines; frontmatter/name/description/not-for pass for all skills;
internal links 0 broken. Short-command scan: 96 rows, 96 unique,
no conflicts. Canonical total now 1 router + 72 specialists = 73.

Safety checks: lazy-smart refuses false economy on money,
permissions, personal data and safety; gold-plating one-use
frameworks refused; optimisation requires correctness + profile +
before/after proof. User memory: soul changes, sensitive storage,
sharing, and public git storage are approval gates; secrets never
stored; third-party content quarantined from profile writes;
deletion/correction/scope/poisoning tests specified. Git workflow:
secrets/personal data never committed, committed secret = rotated,
merge/release gated, memory in git private by default. Anti-rework
gate cannot be waived by brevity, short commands, fast/cheap
routing, or auto dispatch; trivial reversible skips must be
explicit and reasoned.

Remaining risks at time of writing: licence then pending (Apache-2.0 since added), private duwality skill then still public (since removed on this branch), routing/live evals specified not yet
run live, existing 22 specialists need description reconciliation
at merge. Verdict unchanged: ready for branch + PR review.
