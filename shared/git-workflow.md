# Git Workflow

Shared technique for every skill that touches code, templates,
memory, or rules stored in git. Git is the pack's time machine and
audit trail: small, named, reversible steps with proof attached.
Approval gates still apply — merge, release, publish, and anything
public need an explicit human yes, however clean the branch looks.

## Branch strategy

- **Main is always releasable.** Nothing lands on main that breaks
  build, tests, or the stated outcome. If it is not ready, it
  lives on a branch.
- **Short-lived branches, one outcome each:** `feat/<thing>`,
  `fix/<thing>`, `chore/<thing>`, `docs/<thing>`, named for the
  outcome, not the person. A branch older than a few days is
  either too big or blocked — split it or say why.
- **Branch from current main, rebase or merge main in early.**
  Long divergence is merge-conflict rework scheduled in advance.
- **Worktree isolation for parallel agents:** each agent/subagent
  gets its own branch/worktree; shared files and decisions run
  sequentially under one owner. Checker ≠ builder applies to
  branches too — the author does not approve their own merge.
- **Delete merged branches.** A branch graveyard hides what is
  live. Tags and history remember; branch list should show only
  work in flight.

## Commit discipline

- **Small, atomic commits:** one logical change each, buildable
  and testable on its own. A commit that mixes refactor, feature,
  and formatting cannot be reviewed or reverted cleanly.
- **Message format:** imperative subject naming the outcome
  (`fix: stop double-charge on retry`), body with why, evidence
  (test/eval run), and risk/rollback when non-obvious. Follow the
  repo's existing convention over any imported one — style memory
  beats generic rules.
- **Commit early, push the branch, open draft PR early.** Visible
  work gets corrected cheaply; a giant final reveal gets reworked.
- **Never commit:** secrets, credentials, tokens, `.env` files,
  personal data, generated artefacts that belong in build output,
  or vendored copies without licence. Secret committed = secret
  rotated, even after deletion from history.
- **Generated files:** commit only if they are the deliverable or
  needed to run; otherwise gitignore and generate in CI. Decide
  once per repo, write it down.

## Pull requests and review

- **PR size:** small enough to review properly in one sitting.
  Large change = stack of small PRs, each with its own proof.
  Reviewers rubber-stamp what they cannot hold in their head.
- **PR description contract:** outcome + customer, what changed,
  proof (tests/evals/screenshots/metrics), risks and not-run
  checks, rollback path, gates pending. Answer first, evidence
  attached — same output contract as every skill.
- **Review for correctness, then design, then style.** Style
  nits a formatter can fix should be fixed by the formatter,
  not by review comments. Automate lint/format/typecheck in CI
  so humans review judgement.
- **CI is the floor, not the ceiling:** build, tests, lint,
  security/secret scan, and eval gates where agent/RAG behaviour
  changed. Red CI never merges on a promise to fix later.
- **Approval gate:** merge to main, release tags, and deploys
  wait for explicit human yes. Agents prepare; humans commit.

## Tags, releases, rollback

- **Tag releases** with version + changelog entry: what changed,
  who it affects, migration notes, known risks. Version numbers
  mean something: breaking vs additive vs fix.
- **Release from main (or a release branch for hotfixes),**
  deploy the tagged artefact, not a snowflake build.
- **Rollback is rehearsed, not hoped:** previous tag redeployable,
  migrations reversible or expand/contract, feature flags for
  risky launches. Name the rollback in the PR before merging.
- **Hotfix path:** branch from the release tag, minimal fix,
  regression test, tag patch, merge back to main so the fix is
  not lost.

## Memory, rules, templates in git — when asked

When the user asks to store memory/rules/examples in git, git is
an excellent home: diffs show what changed, review catches drift,
history explains why, rollback undoes mistakes.

- **What belongs:** soul file, style profile, preference/decision
  records, templates, component catalogue, routing evals,
  benchmark examples, rules learned from edits. Text, diffable,
  one claim/rule per entry where practical.
- **What never belongs:** secrets, credentials, raw personal
  data, client-confidential material, private-project internals
  in a public repo. Public vs private repo choice is a gate —
  ask before pushing memory anywhere public.
- **Commit memory changes like code:** small commits, message
  naming the rule/preference changed and the evidence
  (`memory: prefer daily cumulative report over per-item email`).
  Corrections supersede with history intact, never silent
  rewrites of what was believed.
- **Review memory diffs:** soul/profile changes get human
  approval before merge, same as code. Consolidation jobs open
  PRs with diffs, not silent background rewrites.
- **Graph memory in files:** nodes/edges as structured text
  (markdown + frontmatter, or JSON/YAML) diffs cleanly and
  ports anywhere; see high-impact-user-memory for the model.

## Anti-rework git habits

- Draft PR + early feedback beats polished surprise.
- Small branches and atomic commits make review, revert, and
  bisect cheap; giant branches make all three expensive.
- Rebase/sync with main frequently; resolve small conflicts
  while context is fresh.
- Write the PR description as you go, not from memory at the end.
- Every rework incident (conflict storm, bad merge, lost work)
  becomes a rule, template slot, or CI check — see
  [anti-rework](anti-rework.md).

## Verification

- Branch names outcome, one outcome per branch, merged branches
  deleted.
- Commits atomic, messages explain why + evidence, no secrets or
  personal data in history.
- PR carries outcome, proof, risks/not-run, rollback, gates.
- CI green: build, tests, lint, secret scan, evals where relevant.
- Release tagged with changelog; rollback path named and viable.
- Memory/rules in git only when asked, private by default,
  diffs reviewed, corrections supersede with history.
