# Phase 0 fixes for the existing public repo

Exact edits, listed only. None applied. Apply in one sitting, in this order, then run routing evals before pushing.

## 1. Licence (one file, outsized effect)
- Add `LICENSE` at repo root. Recommended: MIT, copyright Abhi Jha, year 2027. Confirm choice before adding; Apache-2.0 if patent grant matters.
- Add one licence line to README. Without a licence nobody may legally reuse, fork or list the repo in a marketplace.

## 2. Privatise the private-project skill — DONE on v2-powerhouse
- Removed `skills/duwality-backbone/` from this branch (2027-01-01, Abhi authorised); merging this PR removes it from main going forward. It exposed internal architecture and secrets design of a named private project and was useless to public users.
- Note: removal from HEAD does not erase git history. If the exposed detail is sensitive, rotate anything it describes and consider history rewrite; at minimum stop advertising it.
- It is no longer in any install-all path, so `--all` can never install it for strangers once merged.

## 3. Generalise long-running-sprint
- Remove hard-coded project commands and paths from `skills/high-impact-long-running-sprint/SKILL.md`.
- Replace with: detect the host repo's own gate commands (Makefile, package scripts, CI config), state them before starting, checkpoint against them.
- Fix its description so it no longer names the private project.

## 4. Reconcile counts everywhere
- Current state: README says 21 specialists, router says 22 skills, GUIDE lists 21, folders total 24.
- After v2 merge and privatisation, canonical count is 1 router + 57 specialists (22 existing indexed + 35 new in v2) = 58 folders.
- Update README, GUIDE and router description to the same numbers. Add long-running-sprint to GUIDE.
- Add a CI check: count `skills/*/SKILL.md`, compare against counts stated in README/GUIDE/router, fail on mismatch.

## 5. Fix the router grilling dead-end
- Router step 2 references `grilling`, which does not exist in the repo.
- Ship `skills/high-impact-grilling/` from this pack and point the router at it by relative path.

## 6. README rewrite
- Replace the 9-line README with the v2 README: positioning, skill map, install routes (remote, clone, per-skill), examples, compatibility, licence, credits.
- Warn explicitly what install-all includes. No private skills in any public install path.

## 7. Uniform packaging
- Add `agents/openai.yaml` and `assets/icon.svg` to router and long-running-sprint, matching the other skills, or drop the convention everywhere. Uniform beats almost-uniform.
- Add version/author/tags metadata only when a marketplace requires it; not before.

## 8. Cross-skill reference paths
- Replace bare reference filenames with explicit relative paths, e.g. `../high-impact-coding/references/bpi-api.md`.
- Keep the "if available" fallback wording uniform so a missing optional reference never dead-ends a task.

## 9. Scripts safety read
- Two skills ship scripts. Read both fully before promoting the repo; document privilege level per skill in README (prompt-only vs script-running).
- Default for new skills: prompt-only. Scripts need a stated reason and a safety note.

## 10. Proof layer before promotion
- CI: frontmatter valid, name matches folder, internal links exist, counts match, no private-project strings in public files.
- Run `evals/routing-evals.md` on the merged router; record results in the repo.
- Add 3-4 example transcripts: router sorting, a grill round, a proof-gated code change.

## Order of operations
Licence and privatisation first (legal and exposure), counts and router fix second (correctness), README and packaging third (adoption), CI and evals last (proof). Push once, with changelog entry, after evals pass.
