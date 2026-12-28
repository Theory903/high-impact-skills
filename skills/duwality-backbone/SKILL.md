---
name: duwality-backbone
description: "Build, review, or refactor modules in the Duwality Unified Backend (FastAPI modular monolith, Go ws-gateway, PostgreSQL 17 RLS, pgvector RAG, MCP, n8n workflows, DuckDB/Polars/Rust compute, Hybrid PQC secrets). Use for any architecture, DB, API, security, performance, or PR task inside Backbone."
---

# Duwality Backbone Engineering Skill

Execute this exact sequence on every implementation or review task inside `Backbone`.

## Steps
1. **Route to the authoritative spec.** Load only the matching doc(s) from `DOCS/` listed in `AGENTS.md` before writing code or SQL.
2. **Place code in its exact layer.** Assign the change to one module in `foundation/`, `workspace/`, `business/`, or `platform/` using only the minimal files (`__init__.py`, `contracts.py`, `commands.py`, `queries.py`, `router.py`, optional `ports.py`/`models.py`).
3. **Apply nomenclature & KISS.** Follow `DOCS/NOMENCLATURE_AND_CODE_STANDARDS.md`: `verb_noun` functions, `Cmd`/`Out`/`Filter` DTOs, `Port` protocols, `slots=True` only when stateful, why-only comments, zero dead code.
4. **Enforce core invariants.**
   - Parameterized `set_config(..., true)` + `FORCE ROW LEVEL SECURITY` + composite `(workspace_id, id)` keys.
   - `idempotency_keys` slot claim + optimistic `version` check + transactional `outbox_events` in the same DB transaction.
   - External I/O (LLM, SaaS, S3) strictly outside DB transactions via fenced worker leases.
   - Self-hosted zero-external-API default behind narrow `Protocol` ports.
   - Lock-free `audit_events` + `alg_id`-tagged Hybrid PQC envelopes for secrets.
5. **Prove it on real dependencies.** Run `ruff`, `mypy`, `import-linter`, `gitleaks`, and real PostgreSQL 17 + `pgvector` tests covering negative cross-tenant RLS, duplicate/concurrent retries, and stale-version conflicts.

## Completion Criterion
Done only when: the change touches the fewest files needed, preserves all 4-layer boundaries and invariants above, passes the real-dependency checks run (reporting any unrun check explicitly), and introduces zero legacy shims or generic boilerplate.
