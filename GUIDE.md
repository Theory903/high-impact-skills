# Guide: sorting tasks and chaining skills

Never start with a specialist. Start with the router (`high-impact`), let it
sort the task, and follow the chain it names. Skill names below omit the
`high-impact-` prefix. Canonical skill list: [INDEX.md](INDEX.md).

Short commands: `/hi <command> [object] [constraint]` (e.g. `/hi grill
pricing`, `/hi board fundraise`, `/hi ship-check`). Defaults inferred, one
question only when a choice changes the result, gates never waived. Full
table: [shared/short-commands.md](shared/short-commands.md).

## Task sorting: lead and support

Exactly **one lead** (owns outcome, sequencing, report) plus only needed
**support** (bounded piece handed back; never silently takes over). Two
apparent leads = two tasks: split, sort each, run in order. No fitting
skill: say so and work directly rather than forcing a match.

Before any chain, the router states: **(1) outcome** (what changes, for
whom, by when), **(2) evidence** (test/eval/metric/reproduction/sign-off),
**(3) irreversibles** + their approval gate, **(4) kill criteria**. If any
cannot be stated, route through `grilling` first — grilling is cheap,
building the wrong thing is not.

## The chains

Starting patterns, not scripts: the router adapts, dropping valueless steps
and saying why. Format: *trigger question* → sequence → gates/output.

### 1. New feature — *should this exist, and what's the smallest version a real customer will use?*
- Seq: `grilling` (who for, today’s workaround, measurable change, kill
  condition) → `feature-strategy` (lead; smallest useful version, non-goals
  written) → `ux-design` + `design-taste` → `frontend`/`backend`
  (`system-design` only if boundaries move) → `quality` (checker ≠ builder).
- Gates/output: merge + release gate; measure usage vs step-1 outcome —
  keep, iterate, or KILL.

### 2. Production bug — *what broke, who is affected, how is the fix proved?*
- Seq: `coding` (lead; reproduce first — no reproduction, no fix) →
  `control-flow` (trace to fault) → `quality` (regression test failing
  before, passing after) → `security` co-lead only if auth/data/access.
- Gates/output: deploy gate with blast radius + rollback stated; record
  cause class so a test/alert/design change catches recurrence.

### 3. Client pilot — *will this customer's team adopt it in their real workflow? (FDE-style)*
- Seq: `grilling` (success in their numbers, adoption owner, early-end
  condition) → `business-analysis` (lead; map workflow as it actually
  happens) → `product-management` (smallest slice touching real work daily)
  → build skills as needed (`backend`/`frontend`/`agent-orchestration`) →
  `rag-evals` or `quality` on the client's own cases, not demo data.
- Gates/output: anything sent to client; data access least-privilege,
  time-boxed, revocable. Adoption review by named users + observed
  friction → expand, fix, or kill on evidence.

### 4. Marketing launch — *who should care, why now, how will we know it worked?*
- Seq: `grilling` (audience, promise, proof, deciding number) → `marketing`
  (lead) → `writing` (one true thing well) → `distribution` (where audience
  already is) → `design-taste` review.
- Gates/output: publish + spend vs pre-agreed cap; measure vs step-1 number,
  double down or kill channel — vanity metrics don't close the loop.

### 5. SEO harvest — *what are people already searching for that we can genuinely help with?*
- Seq: `seo` (lead; harvest intent matching real offer) → `writing` (answer
  better than what ranks; no keyword filler) → `frontend-performance` →
  `distribution` (earn first visits/links; search cold-starts slowly).
- Gates/output: publish gate; fixed-cadence review of rankings/clicks/
  conversions — keep, improve, or prune.

### 6. Agent system build — *what runs unsupervised, what's gated, how is quality measured?*
- Seq: `grilling` (boundaries, failure cost, irreversibles) →
  `agent-orchestration` (lead; checker ≠ builder) → `security`
  (least-privilege per agent, no standing broad permissions) → `rag-evals`
  (real-case eval set before tuning; no eval, no claim) →
  `backend`/`backend-scaling` (runtime, queues, cost/run, failures) →
  `subagent-prompting` (delegate contracts: outcome, constraints, evidence,
  stop rules) → `prompt-injection` (authorised canaries,
  [evals/prompt-injection-tests.md](evals/prompt-injection-tests.md)) →
  `live-evals` (rubrics, blind judging, drift alarms,
  [evals/live-eval-rubrics.md](evals/live-eval-rubrics.md)) →
  `memory-heads` + `graph-caching` (remember/forget; cache invalidation proof).
- Gates/output: external sends, spend, merges, client contact wired into
  the system. Log failures, grow eval set, re-run before significant
  change; [shared/quality-floor.md](shared/quality-floor.md),
  [examples/benchmark-examples.md](examples/benchmark-examples.md).

### 7. Board pitch — *what is the claim, the evidence, and the ask?*
- Seq: `grilling` (hardest questions, honest answers) → `business-strategy`
  (lead; positioning, moat, why this team/now) → `financial-analysis`
  (reconciling numbers, labelled assumptions) → `accounting` (actuals tie
  to books) → `writing` + `design-taste` → proof check (every claim
  evidenced, labelled hypothesis, or removed).
- Gates/output: sending deck / commitments in the room.

### 8. One-person square — *how does one person cover product, engineering, growth, money?*
- Seq: `one-person-business` (lead) runs weekly review of the square —
  **Build** (`coding`, `frontend`, `backend`, `long-running-sprint`),
  **Sell** (`marketing`, `seo`, `distribution`, `writing`), **Serve**
  (`product-management`, `business-analysis`, FDE adoption), **Count**
  (`financial-analysis`, `accounting`, KILL rule on own roadmap).
- Gates/output: which side was starved, what to automate/template/kill,
  where an agent carries load — behind gates, least privilege, checker ≠
  builder. The square fails when one side is fed by starving another.

### 9. AI feature build — *does the LLM feature work measurably, in budget, failing safely?*
- Seq: `grilling` (outcome, failure cost, cost/latency budget) →
  `ai-coding` (lead; prompts as versioned code, structured outputs,
  least-privilege tools, caching, fallbacks, tracing) → `rag-evals` if
  retrieval (gold set first) → `security` (injection/tool access) →
  `grounding` (user-facing claims tied to evidence or labelled uncertain).
- Gates/output: production deploy, paid-usage cap increase.

### 10. ML model to production — *does the model beat the baseline honestly and stay true?*
- Seq: `ml-coding` (lead; baseline first, leakage audit, data versioning,
  experiment tracking, registry) → `data-science-hardcore` (slice eval,
  uncertainty, metric–decision fit) → `backend-scaling` (serving latency,
  batch vs online).
- Gates/output: GPU spend beyond cap, model promotion; drift monitoring
  with retraining triggers named before launch.

### 11. Research to decision — *what is actually true here, and what do we do?*
- Seq: `research` (lead; primary sources, triangulation, contradictions
  open) → `grounding` (claim-by-claim; identifiers/numbers checked
  character-for-character) → `antialgorithm` if conclusion is the average
  take → `grilling` (decision frontier).
- Gates/output: decision format, unknowns labelled, never filled.

### 12. Growth economics review — *is growth actually profitable at the margin?*
- Seq: `marketing-hardcore` (lead; funnel maths, fully-loaded CAC,
  retention LTV, payback vs runway, marginal CAC/saturation) →
  `data-science-hardcore` (holdouts/geo tests before believing
  attribution) → `distribution`/`seo` fixes the numbers point to.
- Gates/output: budget increases, price changes, public claims; KILL any
  channel with no path to payback.

### 13. Startup validation — *does anyone want this enough to pay, before we build more?*
- Seq: `startup` (lead; talk to users, smallest lovable MVP, weekly
  growth/retention, default alive or dead) → `market-research` (bottom-up
  TAM/SAM/SOM, willingness-to-pay) → `breaker` (pre-mortem, kill criteria
  before sunk cost argues back).
- Gates/output: spend beyond cap, public launch claims; pivot/persevere on
  evidence on a date set in advance.

### 14. Fundraise prep — *is the story true, fundable, priced with eyes open?*
- Seq: `thinking-ceo` (lead; capital allocation, why/how much raise, what
  it must prove) → `thinking-cfo` + `finance-cfa` (runway, burn multiple,
  unit economics, valuation sensitivity) → `personas` (accelerator/venture
  lenses on traction, market, moat, why now) → `grounding` (every deck
  number verified or cut).
- Gates/output: sending deck, term discussions, commitments. Finance
  skills are education, not advice; qualified counsel for documents.

### 15. Finance review — *do the numbers reconcile, comply, support the decision?*
- Seq: `thinking-cfo` (lead; cash, margin, forecast variance, scenario
  triggers) → `finance-ca` (India tax/audit/GST/TDS/Ind AS; verify current
  law, qualified CA for filings) → `finance-cs` (board, filings, registers,
  governance calendar) → `breaker` (fraud/error, too-clean numbers).
- Gates/output: filings, payments, external opinions.

### 16. GTM launch — *who buys first, through which motion, at what pipeline maths?*
- Seq: `gtm` (lead; ICP, positioning, pricing/packaging, PLG vs sales-led,
  sequencing) → `market-research` (segment/WTP evidence) →
  `thinking-cmo` (category, brand vs demand, channel portfolio) →
  `video-editing` + `writing` (hook-first assets) → `distribution` (first
  customers, consent guardrails).
- Gates/output: approval before publish; measure activation + pipeline
  conversion, kill channels with no path to payback.

### 17. Persona board review — *how does this look from every seat that will judge it?*
- Seq: `personas` (lead; 2–4 lenses by risk: accelerator/venture partner,
  Google-style PM/staff engineer, CFA/CA/CS, FDE, sceptical customer) →
  C-suite kits as needed (`thinking-ceo/-cto/-cmo/-coo/-cfo/-cpo/-chro`,
  one seat deep) → `breaker` (bear case, reversal triggers) → `roles`
  (decision owner, RACI, handoffs).
- Gates/output: board-review format
  ([shared/response-types.md](shared/response-types.md)); dissent recorded,
  owner decides. Archetypes, never impersonations of real people.

### 18. Hard problem, best-fit mind — *how does this become easy without becoming false?*
- Seq: `auto` if input raw/messy (identify real problem, dispatch) →
  `think-like` (lead; best-fit archetypal mind by problem shape,
  era-updated, never impersonation: simplest true restatement, invariant,
  thought experiment, easy candidate, hard stress-test, rebuilt solution) →
  `research` + `grounding` (current facts, verified claims) → `breaker`
  (possibility tree, branching futures, what changes the answer).
- Gates/output: think-like format — mind + why, restatement, thought
  experiment, hard test, easy solution, limits/unknowns.

### 19. Reference-first build — *what pattern do prior solvers use, and does it fit my forces?*
- Seq: `reference` (lead; frame problem + forces, source hierarchy —
  official docs, papers, standards, pattern catalogues, practice blogs —
  extract canonically, compare 2–3, adapt not copy, licence-check, cite) →
  `breaker` (anti-pattern/failure cases of chosen pattern) → domain
  specialist prototype spike (smallest test that can kill pattern fit) →
  `grounding` (borrowed claims verified, stale/conflicting guidance flagged).
- Gates/output: reference format — decision, candidates, adaptation, spike,
  sources, revisit trigger.

### 20. Frame, pattern, hard truth — *avoid rework, learn what repeats, don't lie about the path?*
- Seq: `templates` (lead when deliverable recurs; frame before content:
  slots, defaults, constraints, example + anti-example, fill-check) →
  `pattern-recognition` (index repeats across customers/ads/content/
  decisions with base rates + predictions; ethical reading only) →
  `hard-truth` (steelman, break load-bearing assumption with evidence,
  price downside, road not taken, revisit triggers; owner decides, dissent
  recorded).
- Gates/output: template frame + fill-check, pattern-index updates,
  hard-truth verdict. Gates unchanged.

### 21. Lazy-smart build, no rework — *build once, in the user's style, to production without rewrite?*
- Seq: anti-rework gate ([shared/anti-rework.md](shared/anti-rework.md):
  customer/outcome/evidence, template fill-check, reference, style profile,
  assumptions, proof, reuse search, gates, smallest slice, kill/rollback;
  skips explicit + reasoned) → `user-memory` (soul, style, scoped
  preferences; confirm load-bearing unknowns) → `lazy-smart` (lead; ladder:
  delete, reuse, configure, extend, extract, build reusable, automate;
  components/templates before one-offs; MVP seams — boundaries,
  schema/migrations, config, auth/tenancy, observability, idempotency —
  scaled to stage) → domain specialist builds in frame, checker ≠ builder
  verifies vs step-1 proof → git per
  [shared/git-workflow.md](shared/git-workflow.md) (short branch, atomic
  commits, draft PR early, small review, merge/release gate, tag +
  changelog, rollback named).
- Gates/output: retro — any rework logged by taxonomy, converted to
  template slot, checklist item, eval case, or memory correction.

### 22. Reels-to-skills loop — *a reel/link arrived; make the pack better?*
- Standing instruction: every reel Abhi shares improves the skills.
  Note + ground it (verified vs claims, public source behind gates) →
  extract testable rule → map to owning skill in INDEX → refine skill +
  compact in original wording → add eval case that fails without the
  rule → CHANGELOG + REELS-REFINEMENT row → validate → push working
  branch, sync installed skills, report in chat. Full workflow:
  [shared/reels-to-skills-loop.md](shared/reels-to-skills-loop.md).
- Gates/output: no creator text copied, claims never baked in as facts,
  new tools audited before install, merge to main only on Abhi's word.

### 23. Startup operating system — *run the whole company, stage by stage?*
- Idea/customers: `startup` lead (validation, default alive) +
  `market-research`, `feature-strategy`, `distribution` (first customers),
  `sales-system` (paid pilots). Gate: named customer + measurable outcome
  before building at scale.
- Build: `product-management`/`business-analysis` (scope) → `coding`
  (cross-layer lead) + `backend`/`frontend` specialists, `system-design`,
  `quality` checker, `security`; `ai-coding`/`ml-coding`/`rag-evals` for AI
  features; `video-editing`/`3d-modeling` for media assets. Gate:
  merge/deploy approval, proof before claim.
- Legal/compliance/tax: `legal-compliance` lead (contracts, entity, IP,
  privacy/DPDP, compliance calendar) + `finance-cs` (governance/filings),
  `tax` (GST/TDS/income-tax prep, notices), `accounting` (books),
  `finance-ca` (controls/audit evidence). Education + preparation only;
  hire lawyer/CA/CS gates are explicit and non-negotiable; verify current
  law live on official portals ([shared/source-of-truth.md](shared/source-of-truth.md)).
- Finance: `thinking-cfo` lead (cash/runway) + `financial-analysis`
  (unit economics), `accounting` (hygiene), `finance-cfa` (valuation).
  Gate: spend/commitment approval.
- Growth: `gtm` (motion/pricing) → `marketing` (message/campaigns),
  `social-ads` (social ops + paid execution, KILL rules),
  `marketing-hardcore` (CAC/LTV maths), `seo`, `writing`, `video-editing`.
  Gates: publish/spend approval permanent, never auto-spend.
- Operate: `roles` (RACI/hiring/cadence) + `thinking-coo`/`thinking-chro`,
  `workflow-automation`, `forward-deployed` (client adoption),
  `one-person-business` when solo. Weekly: cash, customers, pipeline,
  compliance calendar, proof vs outcome.

## Fast and cheap routing

Match routing weight to stakes: instant/no-skill for trivial reversible
asks, single skill for scoped work, lead+support across boundaries, a chain
for multi-stage outcomes, fan-out only for independent parallel work with a
checker. Cheap models scan, strong models synthesise; proof, gates and
grounding are the floor cheap routing never crosses. Full rules:
[shared/fast-cheap-routing.md](shared/fast-cheap-routing.md).

## Rules that apply to every chain

- **One lead.** Support advises; the lead decides and reports.
- **Gates before irreversibles.** Merge, publish, spend, client contact,
  access, data changes wait for an explicit yes.
- **Checker ≠ builder.** The producer does not grade the work.
- **Evidence closes loops.** End with measurement vs stated outcome, or
  honest "not yet measurable, review on this date."
- **Anti-rework.** Prevention checklist before consequential work
  ([shared/anti-rework.md](shared/anti-rework.md)); rework classified and
  converted into a template/checklist/eval/rule.
- **KILL rule.** Work that cannot name customer, outcome, review date is
  killed or shrunk to an experiment that can.
