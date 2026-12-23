# Branch equivalence and policy conflicts

## CF-A · Choose by semantics
* For identical comparisons against a closed set of hashable values, use membership. Keep ordered guards when predicates overlap. Preserve whether an unknown key raises, denies or falls back.
* For constant results, map keys to values. For expensive actions, select a callable first and invoke only the winner. In Python, d.get(key, expensive()) always constructs the default. Pass a callable or use an explicit branch. In JS, use Map for external keys, or an own-property check on a trusted object.
* For patches, distinguish omission, allowed null, false, zero and empty string. Use a missing sentinel in Python and an own-key test in JS. Use ?? only when null and undefined have identical meaning. Preserve framework validation and field-level permissions.
* For a two-way outcome, keep a direct condition. Preserve short-circuit order, exceptions and return type. An empty collection makes all(...) true. Verify what an empty permission set should mean.

## CF-B · Worked role decision
Assume the contract requires the same tenant for everyone and allows either an administrator or the assigned owner. Missing identity must deny.

```python
def can_view(actor, job):
    if actor.org_id is None or actor.org_id != job.org_id:
        return False
    return actor.is_admin or (actor.id is not None and actor.id == job.owner_id)
```

This example assumes a boolean admin flag and an authenticated actor. Test cross-tenant admin, unassigned job with missing user ID, owner, same-tenant nonowner and absent organization. If the list and detail endpoints disagree, record both results and the authorized rule. Avoid expanding privileges to merge the code.

## CF-C · Equivalence check
Run both implementations against independent copies of the same fixtures. Compare output, exact error and order, writes, query count when relevant and external calls. A denied request must leave no business side effects. For an intentional behavior change, name the single counterexample and add the corrected expectation. Avoid running live mutations twice.
