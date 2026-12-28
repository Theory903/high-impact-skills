---
name: high-impact
description: "Single entry point to all 22 High-Impact skills. Use when the user invokes high-impact, asks which High-Impact skill to use, or gives a task spanning several of them (code, frontend, design, product, business, finance, accounting, data, writing, long-running sprints). Picks the lead skill, loads it and does the task."
---

# High-Impact

One command for every High-Impact skill. The user should not need to know the specialist names.

## Steps

1. Read the task. If none was given, show the tables below and ask what they want done. Look past the wording to the problem behind it: "write a PRD" may need `feature-strategy` first if nobody has decided to build.
2. **Grill-Me gate (before costly or ambiguous decisions):** If requirements conflict, hide an irreversible choice (schema, auth/identity, cloud spend, data deletion, public API break), or lack a measurable outcome, load `grilling` and settle the frontier in one concise round with recommended answers before implementing.
3. Pick the narrowest skill that covers the deliverable as the lead. Ask one short question only if two fit and the choice would change the result.
4. Say in one line which skill you are using.
5. Load it: invoke it by name with your skill tool, or read `../<skill-name>/SKILL.md` next to this folder. Follow it and its references.
6. Add another skill only when the work actually crosses into it. Each skill's "Bring in support" table says which helper to call and when; the lead keeps ownership of the result. For a chain, finish each step before loading the next.
7. Take the shortest path that fully solves the problem. Before finishing, use the lead skill's junior, senior and staff checks: is it right, will it hold, is it the right thing?
8. **Evidence & honesty gate:** Separate live-verified facts (actual DB/test/CLI output) from assumptions or estimates. Report every unrun check, skipped test, or blocker explicitly; never claim readiness without proof.
9. If you did not do something the user literally asked for, say so in the first line of your reply, give the reason, and offer to do it anyway when it is safe.

Skill names in the tables take the `high-impact-` prefix.

## Code

| Skill | Use it when | Example request |
|---|---|---|
| `high-impact-coding` | A code change that crosses layers, or no narrower skill fits | "Add CSV export from database to button" |
| `high-impact-codebase-refactor` | Cleanup across a whole repo or many modules | "Remove duplication across all services" |
| `high-impact-control-flow` | One piece of branching or state logic | "Flatten this nested if/else" |
| `high-impact-backend` | APIs, databases, migrations, workers | "This Celery task charges twice" |
| `high-impact-system-design` | Choosing architecture, data structures or capacity | "Will this queue handle 10x load?" |
| `high-impact-quality` | Tests, CI failures, diff review, release checks | "Why does CI fail only on main?" |
| `high-impact-long-running-sprint` | Multi-step, sustained builds with live todos and checkpoints | "Plan the full sprint and keep building" |

## Web frontend and design

| Skill | Use it when | Example request |
|---|---|---|
| `high-impact-frontend` | A full web feature across pages, state and API | "Build the orders page end to end" |
| `high-impact-frontend-ui` | Components, layout, CSS, accessibility | "This dialog traps keyboard focus" |
| `high-impact-frontend-state` | Fetching, caching, forms, stale data | "List shows old data after saving" |
| `high-impact-frontend-architecture` | Framework, rendering mode, module boundaries | "SSR or CSR for this dashboard?" |
| `high-impact-frontend-performance` | Slow pages, bundle size, browser release checks | "The page takes 6 seconds to load" |
| `high-impact-ux-design` | User research, journeys, prototypes | "Prototype a new onboarding flow" |

## Product and business

| Skill | Use it when | Example request |
|---|---|---|
| `high-impact-feature-strategy` | Deciding whether to build something at all | "Should we build an AI assistant?" |
| `high-impact-product-management` | PRDs, roadmap, scope, launch, progress | "Write the PRD and milestones" |
| `high-impact-business-analysis` | Requirements, process maps, role matrices, UAT | "Turn these meeting notes into an FRD" |
| `high-impact-business-strategy` | Company-level direction, market entry, M&A | "Should we enter the Gulf market?" |
| `high-impact-marketing` | Positioning, campaigns, funnel, launch | "Why is signup conversion dropping?" |

## Money, data and writing

| Skill | Use it when | Example request |
|---|---|---|
| `high-impact-financial-analysis` | Forecasts, DCF, valuation, investment risk | "Check this DCF" |
| `high-impact-accounting` | Journals, close, GST, TDS, Ind AS, audit | "Book this advance with GST" |
| `high-impact-data-science` | Statistics, SQL analysis, ML, experiments, RAG eval | "Did this A/B test really win?" |
| `high-impact-writing` | The deliverable is the message or document | "Shorten this Slack update" |

## Common chains

- New feature: `feature-strategy` → `product-management` → `business-analysis` → `ux-design` → `coding` → `quality`
- Production bug: `backend` or `frontend-state` → `quality`
- Board pitch: `business-strategy` → `financial-analysis` → `writing`

Skip any step you do not need.

## Output format

Keep replies short and scannable in this exact order (omit empty sections):

1. **Skill:** One line naming the lead skill (and any support skill called).
2. **Result:** The decision, change, or deliverable first—lead with the answer and clickable file/URL links.
3. **Proof:** Exact commands/checks run and their real outcome (pass/fail/skip counts).
4. **Not run / Risks:** Unrun checks, blockers, assumptions, or irreversible trade-offs (never bury these).
5. **Next:** One concrete recommended next action (or a single `grilling` question if blocked on a decision).
