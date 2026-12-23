# Tenant boundaries and duplicate effects

## BE-A · Access rules
Construct a matrix by operation and principal. Include list, count, detail, update, export, cached reads and queued execution. Resolve authenticated membership against the target organization before any role exemption. Apply row scope before ordering, limits and totals. Prove that an empty scope cannot remove the filter. Test identical object identifiers across tenants, revoked membership and mixed roles. Cache policy-sensitive results by all relevant dimensions or avoid caching them.

When two handlers have different bypass sets, identify the business owner of the difference. Extract only shared constraints until the intended visibility is established. A union can disclose data and an intersection can silently remove access.

## BE-B · Reliable create with a remote effect
1. Define a scoped operation key and payload identity. Atomically reserve it under a database uniqueness constraint. Reuse the recorded result for an authorized duplicate and reject a conflicting payload per API contract.
2. Persist business state and any outbox record in the same transaction. Dispatch after commit. If the provider supports idempotency, reuse the stable provider key.
3. If the provider accepted the operation but its response was lost, reconcile by durable reference before repeating. Represent unresolved outcomes explicitly. A local unique key alone cannot guarantee one remote effect.
4. Inject failures before commit, after commit before delivery, after provider success before local update, and after durable update before acknowledgement. Assert row counts, remote effects and recovery state at each boundary.

## BE-C · Expand and contract
Add compatible schema, deploy tolerant readers, backfill resumable batches with checkpoints, compare counts and sampled values, switch traffic, observe old clients, and remove obsolete fields only after the rollback window. Bound locks and verify recovery for a partly migrated tenant. For a 401 response retain the provider's evidence and check credential scope, environment, entitlement and endpoint independently before attributing cause.
