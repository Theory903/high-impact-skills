---
name: high-impact-long-running-sprint
description: Execute multi-day, multi-phase engineering work that must survive interruptions — audit current truth, plan vertical slices, keep a live checklist with one slice in progress, verify each slice against real dependencies, and checkpoint honestly so work resumes without rework. Use when asked to plan and complete, keep building, build everything, or run a sustained build across sessions. Not for deciding who owns which function or RACI/cadence, use high-impact-roles; not for solo business model, offers, or pricing, use high-impact-one-person-business; not for a single scoped feature or bug fix, use high-impact-coding.
---

# High-Impact Long-Running Sprint

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · [git-workflow](../../shared/git-workflow.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [roles](../high-impact-roles/SKILL.md) owns ownership and cadence; [one-person-business](../high-impact-one-person-business/SKILL.md) owns the solo business model; [quality](../high-impact-quality/SKILL.md) owns test and release proof inside each slice.

## First decision

Is this actually a sprint — work spanning sessions, phases, or interruptions — or one scoped change wearing a bigger name? A single feature or bug goes to coding directly; sprint machinery on small work is overhead. If it is a sprint, the first act is an audit, not a plan: live workspace state, version-control status, running services, failing checks. Distinguish what is already verified from what is merely present, because plans built on assumed state collapse on contact.

## Working rules

### Audit current truth first

- Check files, branch and uncommitted changes, running services, and the project's own verification commands before planning. Run the baseline checks once so later red is attributable to the sprint, not inherited.
- Record the audit where the next session will find it: the sprint checklist file itself, not chat memory. Chat context alone is not a coordination layer.
- Name blockers found at audit time (missing credentials, stopped services, unavailable environments) with the exact unblock step and owner. A blocker discovered mid-slice costs more than one named at the start.

### Plan as vertical slices

- Write the plan as a live checklist of 3–6 concrete vertical slices (starting point; split further only when a slice cannot finish in one focused session). Each slice ends in working, tested behaviour a user or caller can exercise — never horizontal layers like "all models first, tests later".
- Order slices by leverage and risk: the slice that proves the riskiest assumption or unblocks the most others goes first, not the easiest.
- Keep exactly one slice `in_progress` at a time. Starting a second slice before the first is verified or explicitly blocked is how half-finished code accumulates.
- Each slice states its done condition before work starts: behaviour, verification command, and what is explicitly out of scope.

### Build the smallest complete slice

- Reuse existing domain code and project primitives before writing new ones; check for an existing component, template, or pattern first. Avoid speculative scaffolding, generic base classes for one caller, and silent stubs that look finished.
- Build only what the slice's done condition requires. Adjacent improvements are recorded as candidate slices, not absorbed mid-flight — scope absorbed silently is scope never verified.
- Leave the tree working at every checkpoint: no slice ends with broken builds, failing checks, or TODO-shaped holes presented as progress.

### Verify against real dependencies

- Run the project's own gate after every slice: its configured static checks (format, lint, strict typing) and its integration tests against real dependencies where the project provides them (real database, real queue, real API sandbox) rather than mocks of the thing being proven.
- Fix root causes immediately when a check goes red; do not stack the next slice on a red base. Never claim an unrun check passed, and never report a subset as the whole gate.
- A slice is done only when its checks are green on the final state of that slice. Edits after the run invalidate the run.

### Checkpoint and resume

- After each slice: mark it done, state exact files changed, exact command results, remaining blockers with unblock steps, and the next highest-leverage slice. Honest checkpoints are the product; optimistic ones are debt.
- Write checkpoints for a stranger: someone (or a fresh session) with no memory of this conversation must be able to resume from the checklist alone — current slice, state of the tree, how to verify, what not to touch.
- On resume, re-audit before continuing: the tree, services, and assumptions may have moved since the checkpoint. Trust the checkpoint's facts only after spot-checking them.

### Failure modes

- **Horizontal drift:** layers built across the whole system, nothing exercisable until the end, integration risk saved for last. Detect when no slice can be demoed.
- **Parallel half-slices:** several `in_progress` items, none verified, context-switching dressed as progress.
- **Checkpoint fiction:** "mostly done" with no command results; the next session re-derives state from scratch — the exact rework this skill exists to prevent.
- **Stub rot:** placeholder implementations silently treated as real by later slices.
- **Gate erosion:** checks skipped "just this slice" until red is the normal colour and nobody trusts the suite.

## Worked example

Input: "Keep building the invoicing module until it's done; I'll check in tomorrow." Decision: sprint mode. Audit finds models and a passing test suite but no PDF generation and a stopped local database service — recorded as a blocker with its restart step. Plan: four slices (create-and-send invoice, payment recording, PDF export, overdue reminders), one in progress. Slice one ships with integration tests against the real database; checkpoint lists files, test counts, and slice two as next. Bad output: "Made good progress on invoicing, several parts underway." Good output: checklist with slice one verified green (commands and counts), blocker named, exact resume point a fresh session can pick up cold.

## Gates

- Approval before irreversible or external actions: pushing to a new remote, deploying, modifying production data, spending paid API quota, or deleting work.
- No slice marked done without its verification run on its final state; blocked slices carry the exact error and unblock step instead of a hopeful status.
- Scope changes mid-sprint re-enter as new or reordered slices with done conditions, never as silent absorption.

## Verification

- Completion criterion: every planned slice is either verified green on real checks or explicitly blocked with exact error and unblock step. Anything else is unfinished, however much code exists.
- Re-run the full project gate at sprint end, not only per-slice subsets, and report baseline versus final failures.
- Confirm the checklist matches reality: statuses, files changed, and blockers all true at handoff time.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-quality | A slice's test design, CI failure, or release proof needs depth |
| high-impact-roles | Ownership, handoffs, or cadence across people is the real problem |
| high-impact-one-person-business | The sprint is client delivery and offer/pricing decisions intrude |
| high-impact-agent-orchestration | Slices will be executed by parallel agents needing proof gates |
| high-impact-lazy-smart | Reuse, templates, or delete/automate choices decide slice shape |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md). Official: Ken Schwaber & Jeff Sutherland, *The Scrum Guide* (November 2020, scrumguides.org) — Sprint Goal, Definition of Done, inspect-and-adapt decisions; DORA research (dora.dev) — delivery metrics as flow diagnosis, never as targets. Books: Forsgren, Humble & Kim, *Accelerate* (2018) — small batches/WIP decisions; Ryan Singer, *Shape Up* (2019) — fixed appetite, variable scope, circuit-breaker when time expires; Skelton & Pais, *Team Topologies* (2019) — cognitive load/dependency slicing. Paper: Forsgren et al., "The SPACE of Developer Productivity," *ACM Queue* 2021 — never judge progress by one metric.

## Top 1% vs average

Average reports "% complete," runs many parallel slices, absorbs scope silently, and ends with code nobody verified. Top 1% finishes one verified slice at a time, caps WIP, writes cold-resume checkpoints (files, commands, blockers, next slice), and kills or re-scopes at the appetite limit instead of extending by hope.

## Output format

Audit summary first (verified state, blockers), then the slice checklist with statuses and done conditions. Per checkpoint: slice, files changed, exact commands and results, blockers with unblock steps, next slice. Final: completion criterion met or blocked list, full-gate results, resume instructions.
