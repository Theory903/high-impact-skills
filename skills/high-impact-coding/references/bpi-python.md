# BPI — Python, type safety and algorithms

Use the row as a hypothesis: confirm the actual input/contract/runtime and select the remedy only under its stated conditions. Test the failure described in the last column. Source anchors: [Python tutorial errors](https://docs.python.org/3/tutorial/errors.html), [language reference](https://docs.python.org/3/reference/), [typing spec](https://typing.python.org/en/latest/spec/). Follow the project's supported interpreter and [Python standards](python-standards.md).

## PY — Language semantics and Python runtime

| ID | Problem / signal | Owning cause → preferred pattern | Prove / avoid |
|---|---|---|---|
| PY-001 | Mutable default accumulates state | Shared default object → None sentinel and allocate per call; default_factory for fields | Call twice with no argument; avoid resetting shared default |
| PY-002 | Callback uses last loop value | Late-bound closure → bind the intended value or use partial | Invoke after iteration; preserve intended capture |
| PY-003 | Shallow copy changes original nested data | Shared references → explicit ownership, immutable model or targeted copy | Nested mutation test; avoid blanket deepcopy of resources |
| PY-004 | Iterator consumed twice / missing records | Single-pass iterable → choose one pass, materialize only bounded data or recreate iterator | Test generators and empty input; don't consume to inspect then reuse |
| PY-005 | KeyError, IndexError, AttributeError, None crash | Unvalidated shape/absence → precise schema, explicit missing-state handling | Absent vs false/zero/null; no blanket get/default that hides corruption |
| PY-006 | Unexpected equality/identity or truthiness | Conflated identity, value or absence → explicit None identity, equality for values, deliberate truth test | 0, False, empty and None; distinguish sentinels |
| PY-007 | Exceptions swallowed / false success | Wrong error boundary → narrow exception translation, preserve cause, return error when operation failed | Inject dependency failure; avoid catch-all success |
| PY-008 | File/socket/DB session leaked | Unclear lifetime → context manager, explicit cleanup, async context manager when applicable | Failure/cancellation path releases resources |
| PY-009 | Circular import / partially initialized module | Cyclic dependency → move shared contract or pure logic to lower boundary, split ownership | Import fresh process; avoid scattering late imports as a cure |
| PY-010 | SyntaxError / import fails after deployment | Runtime or dependency mismatch → verify minimum supported grammar/API and locked environment | Test deployed minor/version matrix; no arbitrary upgrade |
| PY-011 | Float money mismatch / rounding error | Binary floating point or premature rounding → Decimal from canonical string, explicit precision/rounding/currency | Fractional edge cases; avoid Decimal(float) as exact source |
| PY-012 | Wrong times near DST / missed scheduled runs | Naive time or mixed timezone/clock → aware instants, UTC storage, explicit local calendar and monotonic durations | DST folds/gaps, leap/date boundaries and clock adjustment |
| PY-013 | RSS grows after processing huge inputs | Full materialization/retained references → streaming or bounded batches; profile allocation ownership | Peak memory at representative size; avoid generator claim if downstream materializes |
| PY-014 | Custom equality/hash breaks sets/maps | Mutable hash keys or inconsistent equality/hash → immutable stable key, matching semantics | Equal-key lookup and mutation behavior |
| PY-015 | Decorator breaks signature / async behavior | Wrapper loses metadata or contract → functools.wraps and accurate ParamSpec, appropriate async wrapper | Signature/introspection, cancellation and exception tests |
| PY-016 | Unbounded recursion / RecursionError | Depth not bounded by contract → iterative stack/queue or bounded recursion | Deepest/worst permitted shape; don't raise recursion limit blindly |

## TY — Typing and validation

| ID | Problem / signal | Owning cause → preferred pattern | Prove / avoid |
|---|---|---|---|
| TY-001 | Any everywhere / missing annotations | Undefined domain shape → narrow annotations, records, enums or existing schemas | Strict checker on affected code; no casting everything |
| TY-002 | Optional value treated as non-null | Absence not represented → union, guard or state-specific type | Absent and valid paths; no unsafe assert/cast |
| TY-003 | Static types pass but payload fails | Runtime boundary lacks validation → parse schema and return explicit error | Real malformed JSON/SDK result; type hints alone don't validate |
| TY-004 | Serializer and model disagree | Multiple contract sources → canonical schema and generated/typed client | Round trip IDs, money, enum, datetime, null vs missing |
| TY-005 | Contradictory state boolean combinations | Implicit sum type → enum/state object or discriminated union | Impossible states rejected; no duplicate combinations |
| TY-006 | Repeated generics make logic unreadable | Overabstraction → concrete types first, generic only for actual type relationship | Type-check consumer and wrong type; avoid needless TypeVar/Protocol |
| TY-007 | Interface substitution crashes | Violated method/domain contract → narrow protocol/interface, composition, correct covariance rules | Contract tests across implementations; avoid isinstance pyramids |
| TY-008 | Annotation introspection fails across versions | Version-specific evaluation → documented introspection, supported idioms/backports | Supported interpreter tests; no private typing internals |
| TY-009 | External SDK untyped/casts scattered | Untrusted dependency interface → isolate adapter, validate narrow returned schema | Mock malformed responses plus integration; document necessary escape hatch |
| TY-010 | Decorator/overload loses return relationships | Incorrect annotation of callable → ParamSpec/TypeVar or precise overload where useful | Static reveal/check for supported calls plus runtime behavior |

## AL — Algorithms and data structures

| ID | Problem / signal | Preferred pattern and applicability | Prove / avoid |
|---|---|---|---|
| AL-001 | Repeated list membership or nested join | Hash map/set indexing, expected O(n+m), when hash/equality and memory fit | Preserve original order/duplicates; compare worst-size data |
| AL-002 | Lookup in sorted sequence | Binary search/bisect O(log n) for random-access sorted data | Boundary/duplicates; don't sort solely for one cheap scan |
| AL-003 | Need top k or priority ordering | Bounded heap O(n log k) for k>=2, O(k) storage; sort when simpler at small scale | Ties, k=0/1, k>n, stable ranking requirement |
| AL-004 | FIFO/front removal costs | deque O(1) end operations; heap only for priority | Order and workload benchmark; no list.pop(0) in hot path |
| AL-005 | Repeated contiguous range computation | Sliding window/two pointers when invariants permit, otherwise prefix sums/range structure | Negative numbers, window edges, monotonicity assumption |
| AL-006 | Repeated static range sums | Prefix sums O(n) prep, O(1) range; dynamic updates may need Fenwick/segment tree | Index bounds and update behavior |
| AL-007 | Graph reachability / dependency ordering | BFS/DFS O(V+E) adjacency list; topological sort for DAG | Cycles, disconnected vertices, deterministic order when required |
| AL-008 | Repeated overlapping subproblems | Memoization/dynamic programming with proven recurrence and bounded state | Base cases and worst memory; avoid arbitrary cache |
| AL-009 | Shortest path weighted graph | Dijkstra only nonnegative weights; BFS for unit edges, choose negative-edge algorithm otherwise | Unreachable nodes, negative weights, overflow where applicable |
| AL-010 | Overlapping intervals / scheduling | Sort and sweep/merge; greedy only with valid optimality argument | Touching endpoints, nesting, timezone semantics |
| AL-011 | Connected components with incremental union | Disjoint set union (path compression + union by rank) for suitable merges | Repeated unions, disconnected sets; deletions require another approach |
| AL-012 | Prefix/text lookup | Trie for repeated prefix work if memory justified; native search/database indexes first | Unicode normalization, case sensitivity, memory |
| AL-013 | Unique records needing original order | Seen set + ordered output, canonical key; exact vs fuzzy semantics explicit | Duplicate collisions, first/last preference, unhashable data |
| AL-014 | Huge stream approximate counts | Bounded streaming aggregate; sketch only when accepted error bound and merge behavior known | Compare exact sample, error bounds and resource usage |
| AL-015 | Need combinatorial solutions | Backtracking with pruning; DP or greedy only after establishing correctness | Adversarial input, bounds, impossible cases |
| AL-016 | Nested traversal repeatedly sorts/scans | Build indexes/aggregate once; analyze data distribution; preserve semantics | Baseline vs representative input, peak memory and complexity |
