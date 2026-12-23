# Simplification examples

Illustrative Python and TypeScript examples; adapt to local language/version, contracts, and style. Prefer equivalent behavior; do not copy examples blindly.

## Native collections and complexity

Before (both lists, repeated membership scans):

```python
def unmatched_ids(ids: list[str], known_ids: list[str]) -> list[str]:
    result = []
    for item_id in ids:
        if item_id not in known_ids:
            result.append(item_id)
    return result
```

After:

```python
def unmatched_ids(ids: list[str], known_ids: list[str]) -> list[str]:
    known = set(known_ids)
    return [item_id for item_id in ids if item_id not in known]
```

Expected time changes from O(n*m) to O(n+m) with O(m) indexing space in addition to the result. Preserves order and duplicates of unmatched IDs. For tiny inputs or memory-constrained cases, a scan may still be appropriate.

## Guard clauses and explicit contracts

```typescript
function canEdit(user: User | null, document: Document): boolean {
  if (!user || user.tenantId !== document.tenantId) return false;
  return user.isAdmin || user.id === document.ownerId;
}
```

Use guard clauses to make tenant isolation and authorization explicit. Keep the actual policy centralized in the server; do not rely on UI checks or replace the real membership/role policy with this example. Test null user, cross-tenant admin, owner, same-tenant admin and unrelated same-tenant user.

## Function versus class

A stateless calculation needs no utility class:

```python
from decimal import Decimal

def subtotal(prices: list[Decimal]) -> Decimal:
    return sum(prices, Decimal("0"))
```

Use a class for meaningful shared state or an invariant:

```python
from dataclasses import dataclass

@dataclass
class RetryBudget:
    remaining: int

    def consume(self) -> bool:
        if self.remaining <= 0:
            return False
        self.remaining -= 1
        return True
```

The budget example is single-threaded/in-process; shared concurrent access requires atomic coordination. Use a plain integer if only one local loop needs it. Do not introduce a generic RetryBudgetFactory or abstract superclass without a genuine need.

## Comments and docstrings

Bad:

```python
# Set the timeout variable to 5.
timeout_seconds = 5
```

Better, when this is a verified constraint:

```python
# The upstream gateway terminates requests at 6 seconds.
timeout_seconds = 5
```

Document non-obvious contracts rather than narrating the implementation:

```python
def normalize_key(raw: str) -> str:
    """Strip outer whitespace and case-fold for caseless key matching."""
    return raw.strip().casefold()
```

If normalization can cause collisions, choose and document the collision policy at the owning boundary. Do not use normalization for secrets or passwords.

## Avoid N+1 and preserve data boundaries

Instead of fetching each user's orders in a loop, use a single tenant-scoped query or a bounded batch, selecting needed fields and grouping by user. Apply appropriate indexes based on the actual query plan. Preserve users with zero orders, stable sort order when required, paging semantics, and authorization. Avoid replacing N+1 with an unbounded full-table fetch.

## Less code is not always better

Prefer named steps and short-circuiting over tangled expressions when policy or side effects matter. Keep transactions, error handling, integrity checks, type information, and tests even if the resulting implementation has more lines. Measure throughput and memory where the reason for rewriting is performance.
