---
name: high-impact-lazy-smart
source: ../skills/high-impact-lazy-smart/SKILL.md
---
# high-impact-lazy-smart (compact)
>NOTE full prose wins: [source](../skills/high-impact-lazy-smart/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md) [fast-cheap-routing](../shared/fast-cheap-routing.md) [quality-floor](../shared/quality-floor.md) [git-workflow](../shared/git-workflow.md)
PURPOSE: spend effort once, never again: templates|components|reusable modules|MVP->prod by addition|boring tech|deletion|automation|optimise after correctness+profiling. lazy-dumb (skip thinking, pay interest) refused.
USE: same code|UI|workflow rebuilt; MVP must survive to prod; clever vs reusable choice.
NOT-FOR: recurring document frame->high-impact-templates; hot-path algorithm|concurrency->high-impact-hardcore-coding; capacity under load->high-impact-backend-scaling; remove existing duplication|restructure no-behaviour-change->high-impact-codebase-refactor.
LIM: reuse pays ONLY IF repetition real|near-certain; framework for used-once=gold-plating; novelty budget only where novelty=product.
PF: [ ] what keeps/will be rebuilt EXPECT named (form|table|auth|API client|report|deploy|prompt|layout); [ ] past count+expected future count EXPECT honest numbers.
## NORMAL ladder (stop at first rung that solves)
1. Delete: need exist? cheapest code=removed; cheapest feature=killed by KILL rule pre-build.
2. Reuse as-is: existing component|module|template|library; search codebase->ecosystem->web via high-impact-reference BEFORE writing.
3. Configure: existing+config|props|flags; config<fork cost.
4. Extend at seam: variation behind existing interface; all callers benefit.
5. Extract at 2nd real use: shared part->component|module+named interface; rule-of-three=guide: extract-at-2 IF seam obvious+copies drifting; wait-3 IF shape changing.
6. Build new reusable: component next-3-uses need, not hack this use tolerates.
7. Automate: hand-done x3 -> script|template|checklist|agent workflow; gates IF money|publishing|prod.
Templates|components:
- template frame (docs|pages|APIs|workflows; anatomy: high-impact-templates); repeated UI|logic->components (props|contracts|examples|anti-examples).
- contract: name|purpose|inputs|outputs/events|states(loading|empty|error|success)|accessibility|theming|non-goals; missing error|empty states reinvented per consumer.
- design for 2nd consumer: business logic out, data in, events out, no globals; 2nd consumer=import, not refactor.
- catalogue searchable index; update same change as addition; unfindable=>rebuilt.
- version+deprecate; never silently break; consumers cite versions; breaking=>migration notes; untrusted reusable=>forked=rework.
Reusable code:
- interfaces>implementations: depend contracts (types|schemas|protocols); small|stable|honest-about-errors.
- pure core, impure shell: rules=pure functions; I/O|clocks|randomness|network at edges; testable|portable|reusable.
- config>hardcoding: endpoints|limits|flags|copy|thresholds in config+sane defaults; same build dev|staging|prod|next client.
- errors=typed named values; no stringly-typed mystery errors re-parsed per consumer.
- tests+examples travel with reusable part; reuse=proof, not hope.
!CAUT copy-paste-with-edits banned: bugfix xN, missed in one; parameterise difference OR extract sameness.
MVP->prod (scope decision, not quality exemption; smallest value-proof on growth seams):
- seams day-1: module boundaries; FE-BE API|contract; data-access layer; interface before every external service (payments|email|LLM|storage) for swap|fake.
- data early: real schema+constraints; migrations from first table, never hand-edited prod DDL; IDs|timestamps|soft-delete/audit where domain needs; data shape hardest retrofit, UI easiest.
- config|env: twelve-factor scaled to stage; env config; no secrets in code; one-command local; staging resembles prod.
- auth|tenancy early IF ever: retrofit=multi-tenancy rewrite; user_id|tenant_id+boundary check day-1~=free.
- observability scaled: MVP=structured logs+correlation IDs+health endpoint; users|money arrive->metrics|tracing|alerting; incident-time visibility=most expensive.
- idempotency|retries on charge|send|external-write; duplicate effects prevented at design.
- feature flags risky|partial launches; release!=deploy; rollback=switch.
- upgrade path written: next-stage triggers (users|revenue|load|compliance), additions per trigger, deliberate not-yet; staircase, not "rewrite later" cliff.
>NOTE stage: seams|schema now (cheap, hard retrofit); scale|polish|platform later (expensive, easy add).
Optimisation order: 1 correct (tests|invariants; optimised-wrong=faster wrong) 2 readable (cleverness needing comment=liability UNLESS hot path) 3 profile-then-optimise bottleneck (usually I/O|queries|N+1, not loops) 4 algorithm>micro (depth high-impact-hardcore-coding) 5 cache+invalidation designed (depth high-impact-graph-caching; no invalidation=stale bug on timer) 6 prove gain before/after representative load, recorded findably; unmeasured=rumour.
Boring|delete|automate: proven stack|managed|known framework default; exotic=maintenance mortgage. Delete dead code|unused flags|stale templates|zombie components (only surface-reducing refactor; git remembers). Automate repetitive+reversible (deploys|format|changelog|reports|reminders|sync); human approval merge|publish|spend|client-contact. Non-automatable->checklist in template; quality!=memory|mood.
## ABNORMAL false economy -> do properly
skip tests|seams|schema now=>rewrite later (deferred expensive); shortcut touches money|permissions|personal-data|safety (incident waiting); "temporary" no owner|expiry (=permanent worse design); reuse forces unlike together (5-shape flag component < 2 honest; split when variations fight); abstraction pre-2nd-use on imagined futures (pre-paid rework). Record trade-off: saved-now|possible-cost-later|proper-fix trigger, where next builder sees it.
## GATES
new framework|platform|library long-term dependency OR stack replacement -> G/APPR:owner. Breaking shared component|interface with live consumers -> G/APPR:owner.
!WARN delete code|data paths still reachable in prod -> G/APPR:owner.
automation merge|publish|spend|contact-clients without human gate -> G/APPR:owner.
## CHK
CHK: [ ] reuse check EXPECT searched codebase|catalogue; reused|extended|deliberately-not named; [ ] component|module EXPECT contract+states+tests+example+catalogue entry; [ ] MVP seams EXPECT boundaries|migrations|config|auth/tenancy hooks|logs/health|idempotency where duplicates; [ ] optimisation EXPECT before/after representative load + correctness pass; [ ] duplication EXPECT down|flat, no copy-paste forks; [ ] shortcuts EXPECT named+owner+expiry/trigger.
SUP: high-impact-templates=document frame; high-impact-reference=pattern|library best practice; high-impact-hardcore-coding=algorithmic|concurrency bottleneck; high-impact-backend-scaling=capacity|pooling|queues; high-impact-system-design-hardcore=seams=architecture; high-impact-user-memory=user style|past patterns; high-impact-pattern-recognition=what repeats enough to componentise.
OUT: Repetition(what, count, future uses); Ladder(rung+why); Component/template(contract, states, defaults, example, catalogue); MVP->prod seams(boundaries, schema/migrations, config, auth, observability, idempotency); Optimisation(bottleneck measured, change, before/after); Deleted/automated(code removed, toil automated, gates kept); False-economy(shortcuts, owner, trigger); Next(2nd consumer, upgrade trigger, review date).
EX: 3rd admin page same table/filters/export -> reuse ladder: extract component contract/states/tests/catalogue, not 3rd copy tripling fixes; BAD clone+unify-later. OUT repetition|ladder-rung+why|contract|seams|deleted/automated|false-economy|next-consumer.
SRC: SKILL.md Source map (counted repetition + pack evals primary; 12factor/SRE toil > Hunt-Thomas/Ousterhout/Fowler > Brooks/McKinley); hierarchy shared/source-of-truth.md — verify live, cite in output.
