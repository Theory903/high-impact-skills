# BPI — Concurrency, queues, distributed systems and scale

Check execution model, worker count, delivery semantics, durable ownership, bounds and failure policy. Source anchors: [Python asyncio development](https://docs.python.org/3/library/asyncio-dev.html), [RabbitMQ confirms](https://www.rabbitmq.com/docs/confirms), [RabbitMQ reliability](https://www.rabbitmq.com/docs/reliability), [Celery docs](https://docs.celeryq.dev/). Do not imply exactly-once delivery or universal ordering.

## CO — Async, threads, processes and resources

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| CO-001 | Async API freezes concurrent requests | Blocking I/O/CPU on event loop → async-compatible client or bounded thread/process execution for appropriate workload | Loop lag/latency under load; don't add async to blocking code |
| CO-002 | Coroutine never awaited / lost task exception | Unowned task → await, structured concurrency (TaskGroup if supported) or managed lifecycle | Failure propagates, no pending/unretrieved tasks |
| CO-003 | Cancellation leaks resources | Cancellation swallowed/cleanup missing → try/finally/context manager, propagate cancellation appropriately | Cancel during I/O and shutdown; no resource leak |
| CO-004 | Task fanout saturates service | Unbounded concurrency → semaphore or bounded worker pool/queue with backpressure | Peak in-flight count and queue bounds |
| CO-005 | Hung calls / slow dependency | No deadline → end-to-end budget, connect/read/timeouts appropriate to client, cancellation cleanup | Simulated slow/no response; no indefinite wait |
| CO-006 | Shared mutable state races | No ownership/synchronization → immutable message passing, scoped lock or authoritative atomic store | Real threads/processes, multi-worker correctness; thread lock not distributed |
| CO-007 | Deadlock / event loop misuse | Circular waits or incompatible loop/thread APIs → consistent lock ownership, avoid awaiting while holding inappropriate lock | Time-bounded stress and shutdown |
| CO-008 | CPU-bound work poor throughput | Wrong execution model → profile; native vectorization or process pool/compatible free-threading with bounded parallelism | Real deployment runtime, serialization/memory overhead; async not CPU speedup |
| CO-009 | Worker never exits cleanly | Lifecycle unmanaged → stop intake, drain/cancel per policy, flush, close resources | SIGTERM/rolling deploy with in-flight work |
| CO-010 | Threads/processes multiply memory/pools | Per-worker allocation and oversubscription → size worker/thread/connection budgets globally | RSS, CPU, connections under representative load |
| CO-011 | Context lost in background task | Implicit request/tenant context not propagated safely → typed job context and explicit correlation; contextvars only appropriate scope | Multi-request scheduling and tenant isolation |
| CO-012 | Parallel result ordering wrong | Completion order mistaken for input order → index/sequence and stable reconstruction where required | Out-of-order completion, partial failure and cancellation |

## MQ — RabbitMQ, Celery and event pipelines

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| MQ-001 | Same message produces repeated side effect | At-least-once/redelivery → durable idempotent consumer scoped by event/business key | Crash after effect before ack, redelivery and concurrent duplicate |
| MQ-002 | Message lost during DB update/publish | Dual-write gap → transactional outbox with publish/retry and consumer dedup | Crash after commit/before publish and after publish/before mark |
| MQ-003 | Consumer acknowledges too early | Ack precedes durable success → manual acknowledgment after required effect, failure handling per policy | Kill worker during processing, verify safe redelivery |
| MQ-004 | Publisher believes unconfirmed delivery succeeded | Missing broker confirmation/routing check → publisher confirms, handle unroutable messages and retry idempotently | Broker disconnect, nack, unroutable routing, duplicate publish |
| MQ-005 | Poison job retried forever | Permanent vs transient failure not classified → bounded attempts/backoff, DLQ/quarantine with controlled replay | Bad payload, provider outage, redrive after repair |
| MQ-006 | Worker stuck or running job claimed twice | Lease/lifecycle unclear → renewable bounded lease, fenced completion or idempotent effect, reconciliation | Worker death, expired lease, slow/paused owner |
| MQ-007 | Queue backlog consumes broker/DB resources | Producer exceeds capacity → max in-flight/prefetch, admission, backpressure, bounded fanout and scaling based on lag | Queue age/lag and service recovery under burst |
| MQ-008 | Required event order not preserved | Parallel delivery/partition/retry → sequence/version and per-key ordering only where required | Reorder, duplicates, partition hot key |
| MQ-009 | Future tasks fail with old payload | Event schema drift → versioned compatible envelopes and migration/upcasters only as necessary | Old messages on new consumer and rolling deployment |
| MQ-010 | Cancelled job still writes result | Cancellation not durable or checked → job state machine, cooperative cancellation and atomic finalization | Cancel queued/running/completing; no invalid final state |
| MQ-011 | Scheduled job runs multiple times | Multiple scheduler instances or clock drift → singleton coordination/unique logical execution key and idempotency | Scheduler restart, overlapping runs, DST calendar rules |
| MQ-012 | Fanout silently loses partial outcomes | No durable per-item progress → batch manifest/progress with retry only failed units | Partial success, restart and duplicate inputs |

## DS — Distributed and scalable design

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| DS-001 | Retry storm / cascading overload | Synchronized unbounded retries → deadline, bounded exponential backoff+jitter, retry only safe/transient effects | Sustained outage, total attempt budget, recovery |
| DS-002 | Repeated slow failures consume capacity | Unisolated dependency → timeout, circuit breaker if useful, bounded half-open probes and safe fallback only where allowed | Break/recover, no false success |
| DS-003 | Failure in one feature takes all down | Shared resource saturation → bulkhead/isolation and resource budgets if justified | Fault injection under mixed traffic |
| DS-004 | Cross-service inconsistent state | Distributed transaction assumption → local atomic changes + outbox, saga/compensation only for genuine service boundaries | Every partial-failure step, compensating action and audit |
| DS-005 | Latency worsens at peak | Saturation/hot path or fanout → measure latency/traffic/errors/saturation, remove bottleneck, then scale | Comparable peak load, p95/p99, cost |
| DS-006 | Noisy neighbor / hot tenant | Shared limits and partition skew → tenant quotas, fair scheduling, cell/shard or silo where demand/isolation justifies | High-volume tenant load plus isolation and migration |
| DS-007 | Inconsistent reads across replicas/regions | Consistency requirements unspecified → explicit read/write rules and replication lag handling | Partition/failover, read-after-write if required |
| DS-008 | Horizontal scale fails due to local state | Stateful session/work queue on one node → shared/durable state only as required, stateless processing otherwise | Restart, reschedule and multi-instance correctness |
| DS-009 | Partition uneven / hot key | Poor distribution key or skew → inspect access distribution, choose key/shard strategy and handle hotspot | Rebalance/hot tenant test, query fanout and routing |
| DS-010 | Single point of failure / disaster exposure | Missing recovery design → appropriate redundancy, backup and tested recovery according to RTO/RPO | Restore drill, failover, data reconciliation |
| DS-011 | Split brain or stale writer | Lease/leader not enough under pauses/partitions → fencing/consensus-capable coordination or conditional authoritative writes | Pause/network partition/stale leader simulation |
| DS-012 | Service calls create large dependency graph | Premature decomposition / chatty synchronous calls → modular monolith or cohesive boundary, aggregate/batch where necessary | Latency and failure blast radius; don't split by class/task count |
