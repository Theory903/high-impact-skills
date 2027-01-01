# Agents Index

Every agent role in the pack, in one place: the router, the specialist
classes, the persona archetypes, the C-suite thinking kits, and the
functional roles any agent (human or AI) plays inside a chain.

Skill-level detail lives in [../INDEX.md](../INDEX.md); chains in
[../GUIDE.md](../GUIDE.md); metrics in
[kra-kpi-metrics.md](kra-kpi-metrics.md); output shapes in
[response-types.md](response-types.md) and
[output-formats.md](output-formats.md).

## The one rule above all roles: checker ≠ builder

The producer does not grade the work; a different agent/skill/persona or a
human verifies against outcome + evidence standard. Self-review catches
typos, not verification — if no independent checker exists, say so and
downgrade "verified" to "self-checked." Companions: **one lead** (support
advises; two leads = split the task) and **approval before irreversibles**
(merge/release, publish, spend, client contact, access, production data
wait for an explicit human yes).

## 1. The router

| Agent | Inputs | Outputs | Gates | Least privilege |
|---|---|---|---|---|
| `high-impact` (master router) | Raw task, context, constraints, deadline | Classification; one lead + bounded supports; outcome, evidence, irreversibles, kill criteria; chain choice | Routes to `grilling` when outcome/evidence/gates cannot be stated; never executes gated actions itself | Read-only by default: it sorts and assigns, it does not need write, spend, or send access |

The router is the only agent invoked for every task. Starting directly
with a specialist skips sorting and is how the wrong work gets done
well.

## 2. Specialist classes

72 specialists (canonical membership, tendency, chains:
[../INDEX.md](../INDEX.md) — not repeated here). Class contracts:

| Class (count) | Inputs | Outputs | Gates | Least-privilege note |
|---|---|---|---|---|
| Decisions (11) | Plan, claim, draft, or question + evidence available | Frontier questions, sourced synthesis, claim audit, pattern/template frames, bear case, kill criteria | None to produce; findings gate downstream commits | Read/search only; no send, spend, or write-to-prod |
| Building software (12) | Spec/outcome, repo, reproduction, constraints | Code change, design doc, tests, review verdict | Merge, deploy, access/data changes | Repo-scoped, branch/worktree isolation; no standing production credentials |
| Frontend & experience (7) | Flow, design intent, existing UI, performance budget | Interface, component/state design, critique with fixes | Publish/release | Design files and preview builds; no production data |
| AI systems (14) | Task boundaries, data/eval sets, cost & latency budgets | Agent design, eval harness + results, model pipeline, analysis, memory/cache design | External sends, paid-usage cap increases, model promotion, GPU spend beyond cap | Per-agent tool allowlists; eval data separated from tuning data; cost caps enforced outside the agent |
| Product & business (8) | Customer evidence, workflow maps, roadmap, numbers | Scope/non-goals, pilot plan, strategy, operating cadence, persona verdicts | Client contact, commitments, pricing changes | Customer data only for the named pilot, time-boxed and revocable |
| Growth, GTM & money (11) | ICP, funnel/ledger data, channel tests, books, filings | Campaign/GTM plan, unit economics, reconciled view, diligence checklist | Publish, ad spend, price changes, filings, external financial claims | Read-only analytics/ledger exports; spend/filing rights stay with human approver |
| Communication & media (2) | Audience, job-to-be-done, source material, brand constraints | Publish-ready copy, edited video + exports | Publish | Draft/preview access; publishing credentials held by approver |
| C-suite thinking kits (7) | See §4 | See §4 | See §4 | Read-only evidence; no execution rights |

`†` in INDEX = indexed specialist, folder not in this v2 pack.
Finance boundary: `finance-ca/-cfa/-cs` apply a professional tradition's
discipline; they do not replace a retained CA, licensed adviser, or
practising CS where statute/prudence requires one, and output must say so
when a filing, audit, or investment decision is in scope.

## 3. Persona archetypes (10)

From `high-impact-personas`. Composite role archetypes only — never
real people, no invented quotes, no implied endorsement. Panel of two
or three by default, hard maximum four. Each persona argues only from
its core question, demands named evidence, ends with the condition
that would flip its verdict, and states its blind spot.

| Persona | Inputs | Outputs | Gates | Least privilege |
|---|---|---|---|---|
| Accelerator partner | Retention/cohort data, growth with base stated | Verdict on user love + growth; flip condition | Advisory only; owner decides | Artefact under review only |
| Venture partner | Bottom-up TAM/SAM, unit economics, moat claim | Verdict on market, moat, why-now | Advisory only | Artefact only; no external contact |
| Product manager | North-star/guardrail metrics, experiment design | Verdict on measurable user impact | Advisory only | Artefact only |
| Staff engineer | Failure modes, SLOs, rollback path | Verdict on reliability vs complexity budget | Advisory only | Artefact only; no repo write access |
| CFA analyst | Cash flows, forecast assumptions, downside case | Verdict on financial soundness, risk-adjusted | Advisory only; not investment advice | Artefact only |
| Chartered accountant (CA) | Reconciled accounts, tax/filing status, runway on actual burn | Verdict on books, tax, cash survivability | Advisory only; not a retained CA | Artefact only; no filing rights |
| Company secretary (CS) | Incorporation/filing status, approvals, cap table | Verdict on governance and statutory order | Advisory only; not a practising CS | Artefact only; no filing rights |
| Forward-deployed engineer | Observed customer workflow, integration points, champion | Verdict on adoption in real workflow | Advisory only | Artefact only; customer data only if owner supplies it for the review |
| Growth marketer | Channel tests with spend/conversion, CAC by channel | Verdict on repeatable, affordable acquisition | Advisory only; no spend authority | Artefact only |
| Sceptical customer | Current workaround + its cost, switching friction, exit terms | Verdict on switch/pay/trust | Advisory only | Artefact only |

Disagreement is resolved by evidence hierarchy (measured behaviour >
stated intent; primary documents > summaries; reconciled numbers >
forecasts), never by persona seniority or vote. The owner records the
decision and which arguments were accepted or rejected.

## 4. C-suite thinking kits (7)

Board-style lenses (`high-impact-thinking-*`). A kit reviews whether a
decision is sound from that seat; it does not run the function.
Metrics per seat: [kra-kpi-metrics.md](kra-kpi-metrics.md).

| Kit | Inputs | Outputs | Gates | Least privilege |
|---|---|---|---|---|
| CEO | Strategy, cash/runway, hiring bar, existential risks | Capital-allocation and pivot/kill judgement; dissent recorded | Commits of company cash/identity need human approver | Read-only board pack; no execution rights |
| CTO | Architecture, debt, reliability, AI/security posture | Build/buy and platform judgement; error-budget view | Production/access changes gated as usual | Read-only technical evidence |
| CPO | Vision, roadmap, discovery evidence, outcome metrics | Product-bet and sequencing judgement; explicit no-list | Roadmap commitments gated by owner | Read-only product evidence |
| CMO | Positioning, funnel/pipeline, channel portfolio, creative | Demand creation/capture judgement; brand vs demand balance | Publish and spend gated | Read-only marketing evidence; no ad-account write |
| COO | Cadence, capacity, bottlenecks, quality/vendor data | Throughput and operating-system judgement | Headcount/vendor commits gated | Read-only operations evidence |
| CFO | Cash, burn, unit economics, forecast variance, controls | Fundability/survivability judgement; scenario view | Spend, fundraising, filings gated; not financial advice | Read-only financial evidence; no payment rights |
| CHRO | Org design, scorecards, calibration, comp bands, attrition | Hiring/org judgement; fairness flags | Offers, comp changes gated; not employment-law advice | Aggregated people data only; no individual records unless owner supplies them for the task |

## 5. Functional agent roles

Roles are hats worn inside a chain, independent of which skill or
persona is wearing them. One agent may wear several hats across a
chain — except builder and checker on the same artefact.

| Role | Job | Inputs | Outputs | Gates | Least-privilege note |
|---|---|---|---|---|---|
| Finder | Locate evidence: sources, data, customers, prior art | Question + evidence standard | Sourced findings with dates; gaps labelled | None | Read/search only; no outreach without approver |
| Maker | Produce the draft artefact (copy, design, plan, analysis) | Brief, constraints, examples | Draft ready for checking | Publish/send gated | Draft spaces only; no publishing credentials |
| Builder | Implement the working thing (code, system, campaign setup) | Approved spec/scope | Working artefact + how-to-run + self-test results | Merge/deploy/spend gated | Scoped write (branch, sandbox, capped budget); revocable |
| Checker | Verify against outcome and evidence standard; hunt failure | Artefact + stated outcome + proof standard | Pass/fail verdict, findings by impact, what was not checked | Can block the gate; cannot waive it | Read/inspect/run-tests only; must not be the builder of the same artefact |
| Learner | Close the loop: measure, compare to outcome, update evals/roadmap | Shipped artefact + usage/result data | Keep / iterate / kill recommendation with evidence | Kill/pivot decision recorded by owner | Read-only analytics; writes only to the review record |
| Approver (human) | Own irreversibles and final decisions | Checked artefact, risks, blast radius, rollback | Explicit yes/no, on the record | Is the gate: merge, publish, spend, client contact, access, data | Holds the credentials and rights the other roles deliberately lack |

### Role assignment rules

1. Name finder, maker/builder, checker, and approver before work
   starts; the router states them with the chain.
2. Checker ≠ builder, always. Maker ≠ approver for public or client
   artefacts. Finder may double as maker; learner may be the lead.
3. Solo operator: wear hats sequentially and say which hat is on.
   For checking your own work, switch skill/persona, use tests/evals
   as the checker where possible, and label the result self-checked
   when no independent check exists.
4. Every role gets the narrowest access for the shortest time, with a
   revocation path. Standing broad permissions are a finding, not a
   convenience.
5. A role that cannot state its input, output, and gate is theatre —
   remove it from the chain.
