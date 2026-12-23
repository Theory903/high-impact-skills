# Engineering decisions

Use this when choosing a nontrivial algorithm, system boundary, design pattern, optimization, or review strategy. Do not force architecture work on a small change.

## 1. Algorithm selection

Translate the requirement into operations, input bounds, constraints, and expected distribution. Include duplicates, order, equality semantics, and mutability. Choose the simplest qualifying algorithm, document actual complexity (including auxiliary space and amortization where relevant), distinguish expected from worst-case, and test adversarial inputs.

| Need | Starting point | Trade-off |
|---|---|---|
| Single pass/filter/aggregate | Linear iteration or streaming fold | O(n) traversal; O(1) extra space only if accumulator is bounded |
| Repeated membership/lookup | Set or hash map | Expected O(1) lookup, O(n) indexing space; hash collisions, equality and ordering matter |
| Repeated range queries | Sorted structure, prefix sums, or range index | Preprocess/update cost; prefix sums suit static ranges |
| Search sorted random-access data | Binary search | O(log n); don't sort first for a single cheap lookup unless needed |
| Top k / rolling priority | Bounded heap | O(n log k) time for k >= 2; O(k) auxiliary space; full sort may suffice for small inputs |
| FIFO / sliding window | Deque, two pointers, or suitable window structure | Validate ordering/monotonicity assumptions |
| Unweighted graph shortest paths | BFS | O(V+E), adjacency-list representation; memory depends on frontier |
| Weighted graph shortest paths | Dijkstra with nonnegative edges | Negative edges require a different method |
| Dependency ordering | Topological sort | Detect cycles; stable order when required |
| Repeated overlapping subproblems | Memoization or dynamic programming | Prove recurrence and bounds; prefer iterative or bounded state if recursion is risky |
| Large datasets | Database operations, indexed retrieval, streaming/chunks | Include network, serialization, I/O, transactions, memory and latency |
| Ordered unique data | Native ordered set/map or stable deduplication | Preserve first/last occurrence semantics explicitly |

Do not select a specialized algorithm solely because it has better asymptotic complexity. Assess constants, implementation complexity, typical input size, memory limits, native implementations and actual bottlenecks. Avoid reinventing mature sorting, hashing, cryptographic or numerical primitives.

## 2. Systems thinking

Before proposing infrastructure, establish current requirements and known growth constraints: throughput/peak traffic, read/write mix, data volume and retention, tenant distribution, latency percentiles, availability, consistency, privacy, security, failure and recovery targets, cost budget and operational ownership. If unknown, state assumptions or ask when consequential. Map request paths, ownership of state, expensive calls, and failure boundaries.

Choose the minimum architecture that meets these constraints:

- **Application:** start with cohesive modules and an explicit business boundary. Separate deployables only for independent scaling, failure isolation, compliance, or deployment ownership required now.
- **Database:** select based on transactional needs, query/access patterns, relationships, consistency, and operations. Model invariants with keys, constraints, tenant-scoped authorization and appropriate transactions. Use realistic query plans to justify indexes; measure write amplification. Prevent N+1, full scans where harmful, and unbounded result sets; prefer stable keyset pagination where suitable.
- **Cache:** use only for measured/expected expensive repeated work. Define source of truth, scope/key (including tenant and permissions when relevant), TTL/invalidation, stampede control, and behavior on cache miss/failure. Never cache authorization-sensitive results without safe scoping and invalidation.
- **Jobs and messages:** use queues when decoupling or background work is needed. Define delivery semantics, durable acknowledgment, idempotency/deduplication, bounded attempts with jitter, timeouts, dead-letter handling for unrecoverable work, cancellation, visibility/lease expiry and recovery. Use a transactional outbox when a database mutation and durable event must stay consistent. Do not claim exactly-once just because a queue supports deduplication.
- **Concurrency:** bound worker pools and in-flight requests, apply backpressure, avoid blocking event loops, and use atomic operations/constraints for cross-request invariants. Consider locks, deadlocks, isolation level, cancellation, and race conditions. Use parallelism only where it improves the workload.
- **Distribution:** evaluate partition keys, hot tenants, noisy neighbors, replication lag, consistent routing, data ownership, failover, regional/compliance needs, migration and rollback. Add cells, shards or isolated tenant deployments when evidence or requirements justify them; prefer simple routing and fail-closed authorization.
- **External integrations/AI:** bound calls, retries, tokens and spending; validate responses including malformed/null data, timeout, throttling and partial failure. Use deadlines and idempotency for side effects. Avoid sending secrets or cross-tenant data. Cache only safe, versioned, reusable results.
- **Frontend/API:** use explicit contracts, stable pagination, accessibility and responsive layouts. Avoid needless requests, rendering work, global state, and abstraction layers. Track loading/error/empty states. Add versioning and compatible migrations where public consumers depend on them.

For failures, identify which requirements need retries versus immediate errors, atomicity, eventual consistency, compensating actions, and recovery. Avoid retrying permanent failures or non-idempotent effects blindly. Design logs, metrics, tracing, redaction, health checks, and backups proportional to operational risk. Validate capacity with representative load; do not equate architectural complexity with scalability.

## 3. Pattern selection without ceremony

- Plain functions/modules: default for stateless, deterministic logic. Use a small pure core with explicit I/O boundaries when this improves testability.
- Concrete class: stateful resource, lifecycle, invariant, or cohesive behavior. Composition before inheritance.
- Strategy/protocol: actual interchangeable behavior or an external dependency boundary, not a guessed future variant.
- Adapter: isolate meaningful third-party mismatches or unstable APIs, not an automatic extra layer.
- Repository: centralize real data access rules and domain queries, not a generic CRUD wrapper around an ORM with no added value.
- Factory: resolve materially complex construction or genuine runtime selection; direct construction for simple objects.
- State machine: multiple explicit states and transition invariants; enum and straightforward checks for simple lifecycles.
- Event/outbox: use for genuine asynchronous or durable cross-boundary work; direct function call for simple synchronous behavior.

Prefer the ecosystem's established constructs. Do not introduce patterns solely to make a design diagram look sophisticated.

## 4. Measurement and verification

For each material optimization, identify the baseline, target metric, representative input sizes, environment, and cost trade-off. Measure both implementations under comparable conditions. Review time complexity, memory, DB queries, allocation, I/O, and network overhead relevant to the bottleneck; use percentiles for latency when feasible. Label theoretical estimates separately from measurements.

Choose relevant checks: unit tests for domain behavior; integration tests for DB, cache, auth, queues and adapters; end-to-end tests for essential flows; property/invariant tests for complex algorithms; load/concurrency/fault tests for operational risks. Include regression tests for fixed bugs. Test tenant isolation and authorization negatively when relevant. Do not claim coverage from an invented or unrun test.

For reviews, prioritize correctness/security/data loss and contract breaks, then scaling/reliability, then design and stylistic complexity. Give actionable findings with location, evidence, consequences, and minimal suitable fix. Avoid forcing unrelated style changes or broad rewrites.
