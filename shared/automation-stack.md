# Automation stack: verified picks and install order

Distilled from Abhi's automated-setup master plan (research verified
2027-01-01; re-verify licence, activity and terms before any install —
stars are activity signals, not quality proof). Nothing here is
installed by default. Every install: audit first
(`high-impact-security`), pin version, least privilege, dry-run.

## Architecture (do not confuse the layers)

Planner → human gate → specialist subagents (read-only first) →
builder agents in isolated branches/worktrees → checker agents
(tests, evals, security scans) → human merge/publish/spend gate →
deploy/schedule → learner loop (edits become rules + eval cases).

- Skills: procedures loaded on demand. Plugins: packaging.
- Subagents: isolated workers. Orchestrators: external coordinators.
- Frameworks: libraries to build your own agent system.
- MCP: tool/data access; each server is new privilege, read-only first.
- n8n-class glue: deterministic workflows, agent as one node.

"Perfect" = maximum *verified* automation: test-proven changes,
human-approved publish/spend/merge, audited pinned skills,
consent-recorded leads, every edit turned into a rule.

## Backend and scaling picks

| Role | Pick (verify before use) | Rule |
|---|---|---|
| Methodology skills | obra/superpowers (MIT) | One methodology, not two |
| Reference skills | anthropics/skills | Check each skill's licence |
| Specialist plugins | wshobson/agents (MIT) | Install singles only |
| Backend template | fastapi/full-stack-fastapi-template (MIT) | Conventions, not blind copy |
| Agent runtime | langchain-ai/langgraph (MIT) | Production default; checkpoints + human interrupts |
| Evals | promptfoo, ragas | CI gates before ship |
| LLM observability | langfuse | Mixed licence; mind trace sensitivity |
| Vectors | pgvector | One less system than a vector DB |
| Queues | taskiq | Idempotency required |
| Auth | better-auth | Own DB; patch fast |
| Load testing | grafana/k6 | Own systems only; verify licence |
| Security CI | trivy, gitleaks, semgrep | Scan in CI, not by memory |
| Tooling | uv, pre-commit, alembic, OpenTelemetry | Boring and pinned |

Render-class scaling: health checks and `render.yaml` first, connection
pooling before scaling Postgres clients, cap max instances, autoscaling
last and capped.

Install order: hygiene CI → template conventions/migrations/vectors/
queue → eval gates + observability + load smoke → methodology skills +
2–3 audited plugins, MCP read-only → auth/tracing/capped autoscaling.

## Marketing automation picks

| Role | Pick (verify before use) | Rule |
|---|---|---|
| Marketing brain | coreyhaines31/marketingskills (MIT) | Subset only; note partner-funded recommendations |
| Official plugin | anthropics knowledge-work marketing (Apache-2.0) | Brand/campaign/SEO/report |
| SEO | AgriciDaniel/claude-seo (MIT) | Cap paid data spend |
| Ads audit | AgriciDaniel/claude-ads (MIT) | Read-only first, KILL rule, hard caps |
| Data MCP | google-marketing-stack-mcp | GA4/Search Console read-only; Tag Manager write = publishing |
| CRM | twentyhq/twenty (AGPL core) | Source, date, consent basis, status on every lead |
| Email | listmonk (AGPL) | Opted-in only; deliverability is yours |
| Social | postiz (AGPL) | Draft/approval queue first |
| Analytics | umami (MIT) | Every landing page |
| Glue | n8n (fair-code) | Internal use; hosted-for-clients needs commercial terms |

Pipeline: research → draft → checker → approval → publish/send →
measure → learn. First fill one product-marketing context file (offer,
ICP, proof, pricing, banned claims, voice); without it every skill
outputs generic slop.

Guardrails: no bought/scraped lists, consent basis recorded, one-click
opt-out, WhatsApp opt-in first, respect robots.txt, agents never raise
ad budgets, publishing/sending/spending always explicit human approval.

## Discovery rules

- Official collections first; aggregators are discovery only. Volume is
  a red flag. Install 3–6 audited skills per job, one at a time.
- skills.sh-style CLIs: discovery only, never auto-install; check
  telemetry and confirmation-skipping behaviour.
- Frameworks: LangGraph default for Python/FastAPI stacks; CrewAI for
  prototypes; do not adopt three frameworks at once. Archived projects
  (e.g. AutoGen) are not starting points.
- Orchestrators: worktree isolation + proof gate + human merge gate;
  none solve merge conflicts or review load for you.
- Creators are discovery, not evidence: comment-to-get-it is a lead
  magnet; verify the repo yourself (`high-impact-research`).

## First moves, in order

1. Audit one methodology pack + marketing subset; install singles.
2. Backend hygiene CI + health checks on the live service.
3. Eval gate on one real RAG flow (`high-impact-rag-evals`).
4. Analytics + Search Console read-only; question-query harvest.
5. CRM with consent fields before any outreach.
6. One orchestrator trial on a test-rich repo you own.
