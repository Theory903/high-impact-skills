---
name: high-impact-long-running-sprint
source: ../skills/high-impact-long-running-sprint/SKILL.md
---
# high-impact-long-running-sprint (compact; full wins)
PURPOSE: multi-day/multi-phase engineering surviving interruptions — audit truth, vertical slices, live checklist 1 in-progress, real-dependency verify, honest checkpoints, resume w/o rework. USE plan-and-complete|keep building|build everything|sustained build across sessions.
NOT-FOR: ownership/RACI/cadence->high-impact-roles; solo business model/offers/pricing->high-impact-one-person-business; single scoped feature/bug->high-impact-coding.
SHARED: reasoning-protocol, output-formats, anti-rework, git-workflow, fast-cheap-routing gates (../shared/).
PF: [ ] truly sprint sessions|phases|interruptions? single change=>coding direct, machinery=overhead. Sprint=>AUDIT before plan: workspace, VCS status, services, failing checks; verified != merely present
AUDIT: files/branch/uncommitted/services/project verification commands; baseline checks once => later red attributable. Record in checklist file != chat memory. Blockers credentials/services/environments named start w/ exact unblock+owner.
SLICES: live checklist 3-6 vertical (starting point; split if >1 focused session), each ends working tested exercisable behaviour, NEVER horizontal all-models-first. Order leverage+risk: riskiest assumption/most unblocking first != easiest. Exactly ONE in_progress; 2nd before verified|explicitly blocked=half-finished pile. Done condition BEFORE start: behaviour+verify command+out-of-scope.
BUILD: reuse existing domain/primitives/component/template/pattern BEFORE new; no speculative scaffolding/generic base 1 caller/silent stubs. Only done-condition scope; adjacent=>candidate slices recorded, never absorbed unverified. Tree working every checkpoint, no broken build/TODO holes as progress.
VERIFY: project own gate every slice static format/lint/strict-typing + integration real DB/queue/API-sandbox where provided != mocks of proven thing. Red=>root cause immediate, never stack slice on red; unrun != passed, subset != whole gate. Done ONLY green on slice final state; post-run edits invalidate.
CHECKPOINT: mark done, exact files, exact command results, blockers+unblock, next highest-leverage slice. Written for stranger/fresh session resume from checklist alone: current slice, tree state, verify how, do-not-touch. Resume=>re-audit, spot-check checkpoint facts, tree/services/assumptions move.
FAIL: horizontal drift nothing demoable till end; parallel half-slices; checkpoint fiction "mostly done" no results=>re-derive=rework; stub rot placeholders treated real; gate erosion skipped checks red=normal.
EX: "keep building invoicing, check tomorrow" -> audit models+tests ok, no PDF, DB service stopped=blocker+restart; 4 slices, slice1 real-DB integration green, checkpoint files/counts/next. BAD "good progress, parts underway" GOOD verified slice+blocker+cold resume point.
GATES !WARN G/APPR irreversible/external push new remote|deploy|production data|paid quota|delete work. No done w/o verify final state; blocked=exact error+unblock != hopeful. Scope change=>new/reordered slice+done condition, never silent absorption.
CHK: [ ] complete ONLY every slice verified green real checks OR blocked exact error+unblock; else unfinished any code volume
     [ ] full project gate sprint end != per-slice subsets, baseline vs final; checklist statuses/files/blockers true at handoff
SUP: high-impact-quality (test design/CI/release proof); high-impact-roles (ownership/handoffs/cadence); high-impact-one-person-business (client offer/pricing intrudes); high-impact-agent-orchestration (parallel agents proof gates); high-impact-lazy-smart (reuse/templates/delete-automate slice shape).
OUT: audit verified+blockers -> slice checklist statuses+done conditions; per checkpoint slice/files/commands+results/blockers+unblock/next; final criterion met|blocked list, full-gate results, resume instructions.
SRC: Scrum Guide Nov 2020 (goal/DoD/inspect-adapt); DORA dora.dev (flow diagnosis); Accelerate 2018 (batch/WIP); Singer Shape Up 2019 (appetite/circuit-breaker); Team Topologies 2019 (cognitive load); Forsgren et al. SPACE, ACM Queue 2021 (no single metric). Verify live, cite; shared/source-of-truth.md.
TOP1: average %-complete+parallel slices+silent scope; top one verified slice, WIP cap, cold-resume checkpoint, kill/re-scope at appetite.
