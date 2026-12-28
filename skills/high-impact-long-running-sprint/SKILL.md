---
name: high-impact-long-running-sprint
description: "Execute multi-step, long-running engineering sprints with explicit plans, live todos, small vertical slices, real-dependency verification, and honest checkpoints. Use when asked to 'plan and complete', 'keep building', 'build everything', or run sustained multi-phase work in Duwality Backbone."
---

# Long-Running Sprint Execution Skill

Run every sustained build as a tight loop of **Plan → Todo → Slice → Verify → Checkpoint** so progress is durable, provable, and never drifts into broken half-finished code.

## Procedure
1. **Audit current truth first.** Check live workspace state (files, git status, running services, failing tests) before planning. Distinguish what is already verified from what is missing.
2. **Write the sprint plan as a live checklist.** Name 3–6 concrete vertical slices (each ending in working, tested behavior—never horizontal "all models first, tests later" layers). Keep exactly one slice `in_progress` at a time.
3. **Build the smallest complete slice.** Reuse existing domain commands and `foundation/` primitives. Avoid speculative scaffolding, generic base classes, or silent stubs.
4. **Verify against real dependencies.** Run the repo gate after every slice:
   - Static checks: `make check` (`ruff`, `mypy --strict`, `lint-imports`)
   - Live integration: `make test-pg` (real PostgreSQL 17 + `pgvector` RLS, idempotency, conflict tests)
   Fix root causes immediately when any check goes red. Never claim unrun checks passed.
5. **Checkpoint and report honestly.** After each slice passes: mark it `done`, state exact files changed, exact command results, any remaining blockers (e.g., stopped Docker daemon, missing credentials), and the next highest-leverage slice.
6. **Gate irreversible external actions.** Pause and confirm before pushing to a new GitHub repo, deploying infrastructure, modifying production data, or spending paid API quota.

## Completion Criterion
A sprint is complete only when every planned slice is either **verified green** on real checks or explicitly marked **blocked** with the exact error and unblock step.
