---
name: high-impact-hardcore-coding
source: ../skills/high-impact-hardcore-coding/SKILL.md
---
# high-impact-hardcore-coding (compact)
>NOTE full prose wins: [source](../skills/high-impact-hardcore-coding/SKILL.md); shared: [reasoning-protocol](../shared/reasoning-protocol.md) [output-formats](../shared/output-formats.md) [fast-cheap-routing](../shared/fast-cheap-routing.md)
PURPOSE: algorithms|data-structures|performance-critical correctness under adversarial inputs.
USE: hard part=algorithm|hot-path|correctness proof.
NOT-FOR: unprofiled make-it-faster->high-impact-lazy-smart (profile first); day-to-day features->high-impact-coding; architecture->high-impact-system-design; capacity scaling->high-impact-backend-scaling; restructuring->high-impact-codebase-refactor.
LIM: constraints pick algorithm class (n=100 elegant != n=10^7 safe; overkill at small n=wasted complexity); simple-meets-constraints+margin -> ship simple.
PF: [ ] input size+shape EXPECT stated; [ ] time|memory|latency limits EXPECT numbers; [ ] allowed wrongness EXPECT stated; [ ] target complexity EXPECT stated; constraints UNK -> measure|ask BEFORE optimising.
## NORMAL
1. complexity+constants: Big-O=family; constants|allocation|cache=winner at real n; O(n log n)+heavy-alloc can lose O(n^2) small-n; state expected-n|worst-n|regime optimised.
2. brute-force=oracle: obviously-correct slow version first|in tests; clever version MUST match on generated inputs.
3. invariants before code: state invariant (sortedness|heap|balance|queue=exactly-unvisited) + where established|preserved; bugs=boundary violations: empty|single|all-equal|sorted|max|overflow.
4. edge cases=spec, enumerate pre-code: empty|duplicates|negatives|overflow/underflow|Unicode|huge|adversarial-order; each: handle|reject|document; never discover in prod.
5. profile before optimising: profiler+realistic data; fix named hotspot, not suspected; re-measure each change; keep ONLY IF number moved; report before/after same workload+machine; invented speedups banned.
6. memory|cache: contiguous layouts; no pointer-chasing hot loops; count allocations (GC|cache-misses dominate arithmetic); working-set vs cache known; stream what does not fit, no thrash.
7. concurrency=design: name shared state+owner; race=unsynchronised read/write; deadlock: lock order total+documented; every queue bounded+full-policy (block|drop|shed); unbounded queue=memory leak; prefer immutability|message-passing.
8. correctness: property tests (round-trip|idempotence|ordering|conservation, generated inputs) + fuzz (crashes|hangs, malformed) + differential vs oracle|reference; example-tests alone insufficient.
9. numerics: float!=real; tolerance compares; beware cancellation|accumulation-order; exactness (money|counts)->integer|fixed-point; check language overflow; silent wraparound=correctness bug.
10. contest discipline (constraints|pattern|complexity-budget|adversarial self-test) + production (readable|named invariants|CI tests|observability|fallback if clever path misbehaves).
11. stop rule: requirement met+margin -> ship; past-requirement optimisation trades correctness|maintainability for unasked numbers.
## GATES
!CAUT replace correct-working with faster-subtler in critical path -> G/APPR:owner.
lock-free|unsafe|hand-rolled concurrency|memory where standard primitive exists -> G/APPR:owner.
approximate|probabilistic results (sketches|sampling|lossy) where exactness assumed -> G/APPR:owner.
## CHK
CHK: [ ] differential|property|fuzz EXPECT pass incl boundary|adversarial, failures shrunk minimal; [ ] benchmarks realistic+worst-case EXPECT before/after, same machine|workload, variance noted, not single runs; [ ] concurrency EXPECT race-detector|stress CLR, lock-order written, queue bounds+full-policy tested; [ ] complexity EXPECT timing across doubling n matches stated class.
SUP: high-impact-coding=feature code around core; high-impact-system-design=architectural choice; high-impact-backend-scaling=capacity|throughput|infra limit; high-impact-codebase-refactor=restructure, behaviour unchanged; high-impact-security=adversarial input=attack surface.
OUT: Problem(constraints n|time|memory|latency, target complexity); Approach(algorithm|structure, invariants, why alternatives lost); Correctness(oracle, property|fuzz|differential, edge cases); Performance(hotspot, before->after named workload); Concurrency(shared state, lock order, queue bounds, backpressure); Memory(working set, allocation, cache); Not run(regimes|sizes|races untested); Risks(cleverness bite, fallback).
SRC: SKILL.md Source map (language/runtime docs/IEEE 754-2019 > Cormen-et-al/Bentley/Herlihy-Shavit > Claessen-Hughes/Goldberg/Hoare > Drepper); hierarchy shared/source-of-truth.md — verify live, cite in output.
EX: dedupe 2M events timing out -> profile first: repeated payload hashing hotspot; hash once, brute-force oracle in tests, property tests duplicates/empty/adversarial; BAD guess-tune loops. OUT constraints/complexity|approach/invariants|correctness|before-after|memory|not-run|risks.
