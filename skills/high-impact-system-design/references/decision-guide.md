# Capacity, isolation and recovery decisions

## SYS-A · Translate a workload
Use consistent units and distinguish peak arrivals from averages. In a hypothetical queue with 12 jobs/s and 2 s mean service time, 24 slots would be busy on average in a stable system. At an illustrative 75% utilization target, start the load test at 32 slots. Account for retries, memory, connection pool, provider quotas and skew. A 600-job backlog with 16 completions/s and 12 arrivals/s takes about 150 s to drain if rates hold. At zero or negative surplus, scaling the queue alone cannot catch up. Validate tail latency under bursts and a failed worker.

## SYS-B · Pick a tenant boundary
| Evidence | Candidate | Revisit when |
|---|---|---|
| Shared release and light stable traffic | Modular application with enforced tenant scope | Blast radius or resource contention breaches a target |
| Independent data restoration with shared compute | Tenant databases in bounded cells | Pool fan-out, migrations or noisy tenants overload the cell |
| Dedicated isolation obligation or sustained dominant workload | Dedicated stack | Compare measured idle cost and operational staffing |

For moves, establish a single write owner, record routing version, copy and reconcile, fence obsolete writers, drain old jobs and invalidate scoped caches. Verify negative access and restore tests. After new writes, switching a pointer back can lose data. Reconcile first.

## SYS-C · Operational evidence
[AWS S3, 2017](https://aws.amazon.com/message/41926/) describes an incorrect command input removing more servers than intended. A transferable control is to preview scope, limit the batch and check minimum remaining capacity. Simulate recovery with the primary dependency unavailable. Record a decision as workload, options, constraint, chosen trade-off, failure mode, measurement, reversal trigger and owner.
