# High-Impact Skills

A router-first skill pack for people who build software, sell it, and run the
business around it — often as a team of one.

Most skill collections are a drawer of specialists with no one deciding which
one should lead. This pack starts with the decision: sort the task, name the
outcome and the customer, check what could be irreversible, then bring in only
the specialists the work actually needs.

## Positioning

**Customers before building. Proof before claims. Approval before anything
irreversible.**

The pack is built around a few operating rules:

- **Customers before building** — a feature, campaign, or agent system earns
  its build time by naming who it serves, what changes for them, and how you
  will know. No named customer or user, no build — go find one first.
- **Approval gates** — merging, publishing, spending, contacting clients, and
  changing production data or access require an explicit human yes. Drafting
  is free; committing is gated.
- **Least privilege** — every skill, tool, agent, and integration gets the
  narrowest access that can do the job, for the shortest time, with a way to
  revoke it.
- **Feedback loops** — ship small, measure what real users do, and let that
  evidence reorder the roadmap. Opinions start loops; only evidence closes them.
- **Taste as a skill** — design quality is treated as judgement you can
  practise and review, not decoration applied at the end.
- **Distribution and SEO are product work** — being findable and being
  recommended are designed in from the start, not bolted on after launch.
- **Evals and proof** — agent and RAG work is judged by eval sets and
  reproduced results, not demos. Claims in docs, decks, and pitches carry
  their evidence or are labelled as hypotheses.
- **One-person business leverage** — automation, templates, and agents should
  compound a solo operator's time without creating a maintenance or support
  burden that eats the gains.
- **Anti-rework, always** — prevention checklist before consequential
  work; every rework incident classified and converted into a template
  slot, checklist item, eval case, or rule. See
  [shared/anti-rework.md](shared/anti-rework.md).
- **The KILL rule** — if a project, feature, channel, or agent cannot state
  its customer, its measurable outcome, and its review date, kill it or
  shrink it to an experiment that can. Sunk cost is not a strategy.
- **FDE-style adoption** — forward-deployed thinking: sit with the customer's
  actual workflow, embed, observe where it breaks, and fix adoption before
  adding capability. A pilot that nobody uses is a failed pilot, however
  good the demo was.

## How it works

1. Start with the master router, `high-impact`. It classifies the task,
   picks one lead skill and at most a few supporting skills, and states the
   outcome, evidence needed, and approval gates.
2. If the decision is fuzzy, expensive, or hard to reverse, the router sends
   you through `high-impact-grilling` first — one round of frontier
   questions, each with a recommended answer, before any building starts.
3. Specialists do the work in their lane. A checker that is not the builder
   verifies the result against the stated outcome.
4. Output follows a shared contract: result first, evidence attached, risks
   and next step explicit. See [GUIDE.md](GUIDE.md) for worked task chains.

## Skill map

Canonical list (purpose, lead/support tendency, chain membership):
[INDEX.md](INDEX.md) — **78 skills = 1 router + 77 specialists**; 56 folders
in this v2 pack, 22 indexed from the wider pack (`†` in INDEX). All names
prefixed `high-impact-` except the router. Grouped summary:

| Group (count) | Covers | Start here when |
|---|---|---|
| Router and decisions (12) | `high-impact` router, grilling, research, grounding, antialgorithm, breaker, auto, think-like, reference, templates, pattern-recognition, hard-truth | Sorting any task; deciding before building |
| Building software (13) | coding, refactor, control-flow, backend (+scaling), system design (+hardcore), quality, sprints, security, hardcore-coding, lazy-smart, self-hosted-workspace | Building/fixing/proving software |
| Frontend and experience (7) | frontend (+ui/state/architecture/performance), ux-design, design-taste | Interfaces, flows, visual judgement |
| AI systems (16) | agent-orchestration, retrieval-architecture, rag/live evals, ai/ml-coding, data-science (+hardcore), prompt-injection, subagent-prompting, unique-algorithm, thinking-language, graph-caching, memory-heads, user-memory, workflow-automation | LLM features, agents, models, evals |
| Product and business (9) | feature-strategy, product-management, business-analysis/strategy, one-person-business, startup, roles, personas, forward-deployed | What to build, pilots, solo/startup operation |
| Growth, GTM, and money (12) | marketing (+hardcore), seo, distribution, gtm, sales-system, market-research, financial-analysis, accounting, finance-ca/cfa/cs | Customers, channels, pricing, numbers |
| Communication and media (2) | writing, video-editing | Copy, docs, launch video |
| C-suite thinking kits (7) | thinking-ceo/-cto/-cpo/-cmo/-coo/-cfo/-chro | One-seat board-style review (archetypes, never impersonations) |

Chains 1–22 (feature, bug, pilot, launch, SEO, agents, board, square, AI/ML,
research, growth, startup, fundraise, finance, GTM, persona board, think-like,
reference, frame/pattern/hard-truth, lazy-smart, reels-to-skills): [GUIDE.md](GUIDE.md).
Short triggers (`/hi grill`, `/hi board`, `/hi ship-check`, …):
[shared/short-commands.md](shared/short-commands.md). Role contracts:
[shared/agents-index.md](shared/agents-index.md); other shared references
(KRA/KPI, response types, fast/cheap routing, anti-rework, git workflow,
[automation stack](shared/automation-stack.md),
[reels-to-skills loop](shared/reels-to-skills-loop.md) — every shared reel
refines a skill)
are listed in [INDEX.md](INDEX.md).

Finance skills are education and analysis support, not financial, tax, or
legal advice; verify current law and use qualified professionals for
filings and opinions.

## Install

> Verify before you run: skill-installer CLIs change their flags and target
> directories between versions and between agents. Check your tool's
> `--help` output and confirm where skills will land before installing.
> The commands below are the intended routes, not a guarantee for every
> agent or version.

### Route 1 — clone, then install the whole pack

```bash
git clone https://github.com/Theory903/high-impact-skills.git
cd high-impact-skills
npx skills add ./skills
```

### Route 2 — install a single skill

Clone as above, then point the installer at one skill folder:

```bash
npx skills add ./skills/high-impact
npx skills add ./skills/high-impact-grilling
```

Start with the router (`high-impact`) plus `high-impact-grilling`; add
specialists as your work demands them. A smaller installed set routes more
reliably than everything at once.

### Route 3 — copy manually

Each skill is a self-contained folder with a `SKILL.md`. Copy the folders
you want into your agent's skills directory, keeping the folder names, and
restart or reload the agent if it requires that to pick up new skills.

After installing, verify: ask your agent to list its available skills, then
give it a small task and confirm the router names a lead skill before acting.

## Approval gates

These actions always need an explicit human yes, whichever skill is leading:

- **Merge / release** — merging to a main branch, tagging, deploying.
- **Publish** — posts, pages, listings, emails, or anything public-facing.
- **Spend** — purchases, ads, subscriptions, paid API usage beyond a
  pre-agreed cap.
- **Client contact** — messages, proposals, invoices, or commitments made
  in your name.
- **Access and data** — granting permissions, sharing credentials or data,
  deleting or migrating production data.

Everything short of those gates — research, drafts, prototypes, local
changes, analysis — should move without asking. Gates exist to make the
irreversible moments deliberate, not to slow down the reversible ones.

## Proof, not claims

This pack makes no benchmark or productivity claim. It does not promise a
percentage improvement, because none has been measured under controlled
conditions. What it offers is a way of working whose outputs are checkable:
named customers, stated outcomes, eval results, reproduced bugs, measured
channels. If you adopt it, keep your own before/after numbers — your
evidence is worth more than anyone's marketing, including this README's.

## Credits and inspirations

The patterns here are drawn from widely practised ideas, re-expressed in
original wording: frontier-style questioning before committing, eval-driven
development for AI systems, least-privilege security practice,
forward-deployed adoption work with customers, distribution-first product
thinking, and the discipline of killing work that cannot justify itself.
No third-party text is reproduced. Where a pattern came from a community
practice rather than a single author, it is credited as a pattern, not
attributed to a person.

## Licence

Licensed under the Apache License, Version 2.0. Copyright 2027 Abhi Jha
(Theory903). See the `LICENSE` file for the full terms.
