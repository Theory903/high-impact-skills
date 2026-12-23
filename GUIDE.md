# Which High-Impact skill to use

Use `/high-impact <task>`. Describe the task and the agent should pick the skill. To force one, name it (in Claude Code: `/high-impact-backend`).

Rule of thumb: pick the narrowest skill that covers the deliverable. Use one as the lead, and add a second only when the work really crosses into it.

## Code

| Skill | Use it when | Example request |
|---|---|---|
| `high-impact-coding` | A code change that crosses layers, or no narrower skill fits | "Add CSV export from database to button" |
| `high-impact-codebase-refactor` | Cleanup across a whole repo or many modules | "Remove duplication across all services" |
| `high-impact-control-flow` | One piece of branching or state logic | "Flatten this nested if/else" |
| `high-impact-backend` | APIs, databases, migrations, workers | "This Celery task charges twice" |
| `high-impact-system-design` | Choosing architecture, data structures or capacity | "Will this queue handle 10x load?" |
| `high-impact-quality` | Tests, CI failures, diff review, release checks | "Why does CI fail only on main?" |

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

Skip any step you do not need. Every name above takes the `high-impact-` prefix.
