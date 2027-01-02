---
name: high-impact-control-flow
source: ../skills/high-impact-control-flow/SKILL.md
---
# high-impact-control-flow (compact; full wins)
PURPOSE: untangle branching/state/execution paths: if/else, guards, predicates, dispatch/transition tables, validation order, patch fields, RBAC/state rules; local behaviour-preserving rewrite|explicit rule change; usually support, lead single function.
NOT-FOR: repo-wide cleanup/dup across modules->high-impact-codebase-refactor; algorithm/concurrency/hot-path->high-impact-hardcore-coding; API/access-policy/transaction design guarded->high-impact-backend.
SHARED: reasoning-protocol, output-formats, anti-rework, fast-cheap-routing gates (../shared/).
LIM: complexity removed != lines removed/moved; 2 clear branches > indirection table.
PF: [ ] snippet => smallest rewrite+changeable cases; edit => callers/auth/validation-order/mutation/side-effects inspected FIRST. Tangle = missing concept unnamed state|unnormalised value|2 policies mixed => name it, branches collapse.
PATH: remove proved-impossible -> normalise once edge -> early guards -> name remainder; table/class/dispatch earns place. Threshold starting-point: nesting >~3|same condition 3+ in function => restructure; below rename/guard may suffice.
PATTERNS: aliases/equality->dict/set+canonical normalise; nested invalid->guards, hoist truly-shared only; permissions->named positive predicates+set intersect, test role combos; repeated fields->schema normalise+explicit allowlist+typed loop justified; decision->result lookup table; state transition->validated table+domain guards; variants->branch>dispatch>Strategy substantial only; repeated lookup->local binding; optional->explicit None/missing, `or` ONLY all falsy=absent; filter/aggregate->comprehension/any/all/native; shared rule->pure predicate owning boundary; unreachable->prove caller+control-flow first; redundant derived->1 representation, persisted migrate deliberate; nested try->narrow/context manager, never swallow.
EQUIVALENCE !WARN preserve exact unless deliberate+stated: missing vs null vs 0/False/empty, validation order+error precedence/messages, tenant/object auth, state invariants, transaction/lock order, idempotency, audit/effect sequence, ORM dirty tracking, merge semantics, cancellation. Look-alike branches may differ policy: never unify endpoints by syntax. Never mass-assign sensitive fields; allowlist explicit+typed.
REFUSE: nested ternaries, hiding helpers/lambdas/decorators, rule engines/reflection ordinary code suffices, catch-all validators, eager branch queries/effects building table, clever side-effect one-liners.
PROVE: hotspots actual code, counts diagnostics != quotas -> capture behaviour tests/truth table incl empty/zero/null/denied -> implement source, dead removed, callers updated -> table-driven/truth/differential tests, real DB/API consequential -> deliberate fixes separate from equivalence; formatting != completion.
BAR: junior reachable/named/tested empty-zero-null; senior error order/falsy/side-effects-in-conditions/look-alike policy; staff decision here at all, better state model deletes branches?
FAIL: falsy collapse `or default` kills 0/False; error-order flip multi-fault; policy merge loosens tenant rule; eager table evaluates all effects; indirection theatre table+framework.
EX: 60-line update_order nested patch status/discount/note, discount=0 ignored, cancelled re-shippable: truth table status x requested x discount missing/0/positive, backend support stored state; BAD dispatch+`discount or existing` keeps zero bug+eager sends; GOOD transition table cancelled terminal+allowlist typed patch+`is not None`+guards original error order, re-ship fix deliberate+reported.
GATES !WARN G/APPR deliberate behaviour change|loosen auth branch|error contract change. No unreachable removal w/o evidence; no generic loop sensitive fields.
CHK: [ ] truth/table tests preserved pass, deliberate fail-then-pass; role combos if permissions
     [ ] before/after behaviour+total complexity; dead/stale helpers gone
SUP: high-impact-backend (access/transactions/stored state); high-impact-quality (truth table/regression); high-impact-codebase-refactor (rule repeats modules); high-impact-security (auth/exposure branch).
OUT: missing concept -> pattern+why simpler fails -> before/after -> preserved vs changed cases -> proof -> gates/risks.
SRC: SKILL.md Source map (language docs/XState docs > Gamma et al./Kerievsky/Abelson-Sussman/McConnell > Dijkstra/Böhm-Jacopini/Harel/McCabe); hierarchy shared/source-of-truth.md — verify live, cite in output.
TOP1: name missing concept (state/table/dispatch) + truth-table equivalence + path count, vs average another if/flag/boolean.
