---
name: high-impact-quality
source: ../skills/high-impact-quality/SKILL.md
---
# high-impact-quality (compact; full wins)
PURPOSE: testing strategy, CI failure investigation, diff review, release confidence — reproduce, first wrong state, regression test, exact commands/results. USE CI fails incl only-on-main, flaky tests, diff review, typing/lint gates, completion-claim checks.
NOT-FOR: agent proof gates/delegation checks->high-impact-agent-orchestration; live LLM/agent output rubrics/blind judging->high-impact-live-evals; building feature->high-impact-coding.
SHARED: reasoning-protocol, output-formats, quality-floor, anti-rework, fast-cheap-routing gates (../shared/).
PF: [ ] mode investigate|review|verify|repair EXPECT verify=read-only unless repair asked; check tied to change it detects; "make CI green"=make change safe, failing/flaky test=evidence BEFORE touch
REPRODUCE: real diff+output+environment BEFORE view, seen != assumed. Reproduce/narrow smallest command|input|commit. Fails-only-on-main: diff vs last green, merge-order, shared state, test order, time, env drift BEFORE blaming newest code. First wrong state != loudest symptom; symptom patch=green pipeline, defect survives.
TESTS: observable behaviour/invariants != private implementation; regression+negative/boundary+access+rollback+concurrency+idempotency as touched. ONE catching test, lowest level unit>integration>e2e, MUST fail w/o fix + pass with, verify both. Real API/DB/worker where consequential; mocks hiding defect/weakened expectations/deleted meaningful tests=failure as pass. No coverage target unless project requires; test actual risk; suite cost>protection=finding.
TYPES/LINT: contracts first interfaces/schemas/domain/nullability/exceptions/external data, type precisely. Fix root mismatch; Any/cast/ignore/assert to suppress=defect to runtime. Project formatter/linter/type-checker, fix introduced+real in-scope; NO blanket ignores/lowered thresholds; never lint-clean after ignoring — report rules/exclusions/pre-existing+rationale. Lint=hygiene != semantic refactor/testing; mechanical formatting separate from logic in diff.
REVIEW: semantic diff dependencies/resources/dead code/obsolete callers-tests/logging boundaries safe correlation no secrets. Passes: right? hold (untested/timing/shared-state/compat/rollback)? right thing (worst failure, would we notice, why reached review)? Raise ONLY result-changing; out-of-scope noted separate, not fixed/buried.
FAIL: green-by-weakening (loosened/skipped/deleted/threshold/retry-mask — diff tests as hard as code); stale proof pre-last-edit; subset-as-whole/unavailable-infra-as-pass; flake rerun-till-green no owner (quarantine named owner+expiry, starting point 2 weeks); coverage theatre risky path untested.
EX: CI red only main -> bisect first red=merge of 2 green branches field rename vs old reader; fix+contract test fail-before/pass-after. BAD "reran, green, probably flaky" GOOD first-red+root cause+exact commands/counts+process gap.
GATES !WARN G/APPR publish|deploy|merge|delete-quarantine tests|lower threshold|blanket ignores. No completion w/o checks on exact final tree post-last-edit. Preserve user uncommitted changes.
CHK: [ ] commands/results/counts, baseline vs final, skips, exceptions, real-dependency?, verified behaviour, unresolved risks
     [ ] regression fails w/o fix; no expectation weakened; infra unavailable=>command+blocker+remaining, never inferred pass/perfection claim
SUP: high-impact-backend-scaling (load/pooling/queue only); high-impact-system-design-hardcore (structural consistency/failover); high-impact-security (auth/secrets/access); high-impact-live-evals (LLM output quality); high-impact-agent-orchestration (proof-gate/checker contract).
OUT: mode+scope -> findings impact+location | root cause+reproduction; fix+regression fail-before/pass-after, exact commands/results/counts, baseline vs final, exceptions/skips, risks, next action/owner.
SRC: ISO/IEC/IEEE 29119 (named-standard vocabulary); Myers Art of Software Testing 1979 (boundary/equivalence); Beck TDD By Example 2002 (regression-first); Feathers Legacy Code 2004 (seams); Luo et al. FSE 2014 (flake causes). Verify live, cite; shared/source-of-truth.md.
TOP1: average rerun-until-green+coverage%; top smallest repro, first wrong state, fail-before/pass-after, flake=evidence, exact commands/counts/skips/risk.
