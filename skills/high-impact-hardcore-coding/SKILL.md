---
name: high-impact-hardcore-coding
description: Algorithms, data structures, and performance-critical correctness — complexity with real constants, concurrency hazards, memory and cache behaviour, profiling before optimising, and property/fuzz/differential testing. Use when the hard part is the algorithm, the hot path, or proving correctness under adversarial inputs. Not for unprofiled 'make it faster' requests, use high-impact-lazy-smart (profile first); not for day-to-day feature code, use high-impact-coding; not for architecture choice, use high-impact-system-design; not for capacity scaling, use high-impact-backend-scaling; not for restructuring existing code, use high-impact-codebase-refactor.
---

# High-Impact Hardcore Coding

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Read the constraints before choosing anything: input size and shape, time and memory limits, latency budget, and how wrong an answer may be. Constraints pick the algorithm class — what is elegant at n=100 is an outage at n=10^7, and what is overkill at n=100 is wasted complexity. State the constraints and the target complexity first; if they are unknown, measure or ask before optimising in the dark.

## Working rules

1. **Complexity with real constants.** Big-O picks the family; constants, allocation, and cache behaviour pick the winner at real sizes. An O(n log n) with heavy allocation can lose to O(n^2) on small n. State expected n, worst-case n, and which regime you optimised for.
2. **Brute force is the oracle.** Write the obviously-correct slow version first, or keep it in tests. Every clever version must match it on generated inputs.
3. **Invariants before code.** State what stays true (sortedness, heap property, balance, "queue holds exactly the unvisited nodes") and where it is established and preserved. Most algorithm bugs are invariant violations at boundaries: empty, single element, all equal, already sorted, maximum size, overflow.
4. **Edge cases are the spec.** Enumerate them before coding: empty, duplicates, negatives, overflow/underflow, Unicode, huge input, adversarial ordering. Decide behaviour for each — handle, reject, or document — never discover it in production.
5. **Profile before optimising.** Measure with a profiler on realistic data; fix the hotspot it names, not the one you suspect. Re-measure after each change and keep it only if the number moved. No invented speedups: report before/after on the same workload and machine.
6. **Memory and cache behaviour.** Prefer contiguous layouts, avoid pointer-chasing in hot loops, and count allocations — GC pressure and cache misses routinely dominate arithmetic. Know your working set size relative to cache; stream what does not fit instead of thrashing.
7. **Concurrency hazards are design bugs.** Name shared state and who owns it. Races: unsynchronised read/write. Deadlocks: lock ordering must be total and documented. Backpressure: every queue is bounded, with a stated policy when full (block, drop, shed load) — an unbounded queue is a memory leak with good intentions. Prefer immutability and message passing where they remove sharing entirely.
8. **Correctness via property, fuzz, and differential tests.** Property tests state laws (round-trip, idempotence, ordering, conservation) over generated inputs; fuzzers hunt crashes and hangs on malformed input; differential tests compare against the brute-force oracle or a reference implementation. Example-based tests alone cannot cover an input space.
9. **Numerical care.** Floating point is not real arithmetic: compare with tolerances, beware catastrophic cancellation and accumulation order, and use integer/fixed-point where exactness matters (money, counts). Check overflow behaviour in the target language — silent wraparound is a correctness bug, not a detail.
10. **Competitive-grade solving, production-grade shipping.** Borrow the contest discipline — constraints first, pattern recognition, complexity budget, adversarial self-testing — then add what contests skip: readable code, named invariants, tests in CI, observability, and a fallback if the clever path misbehaves.
11. **Know when to stop.** If the simple version meets constraints with margin, ship it. Optimising past the requirement trades correctness and maintainability for numbers nobody asked for.

## Gates — stop and get explicit approval

- Replacing a correct, working implementation with a faster but subtler one in a critical path.
- Introducing lock-free, unsafe, or hand-rolled concurrency/memory code where a standard primitive exists.
- Accepting approximate or probabilistic results (sketches, sampling, lossy structures) where exactness was previously assumed.

## Verification / proof

- Differential/property/fuzz suites pass, including boundary and adversarial cases; failures shrunk to minimal reproducers.
- Benchmarks on realistic and worst-case inputs, before vs after, same machine and workload, with variance noted — not single runs.
- Concurrency: race detector / stress test clean, deadlock argument (lock order) written down, queue bounds and full-policy tested.
- Complexity claim checked empirically: timing across doubling input sizes matches the stated class.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-coding | Ordinary feature implementation around the hard core |
| high-impact-system-design | The choice is architectural, not algorithmic |
| high-impact-backend-scaling | Capacity, throughput, or infrastructure is the limit |
| high-impact-codebase-refactor | Restructuring code without changing behaviour |
| high-impact-security | Adversarial input is an attack surface, not just a test case |

## Worked example (hypothetical)

Input: deduplication over two million events is the hot path and timing out. Decision: profile before optimising; the hotspot is repeated hashing of large payloads, so hash once, keep a brute-force oracle in tests, and prove equivalence with property tests over duplicates, empties, and adversarial ordering. Bad: micro-tune loops by guesswork. Output shape: constraints and target complexity, approach with invariants, correctness coverage, profiled before/after, memory behaviour, not-run regimes, risks.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official
first: the target language/runtime specification and documentation for the
version in use — memory model, overflow behaviour, concurrency primitives,
profiler and race-detector semantics; IEEE 754-2019, *IEEE Standard for
Floating-Point Arithmetic* — formats and rounding when numerics are
load-bearing. Books: Thomas H. Cormen, Charles E. Leiserson, Ronald L.
Rivest & Clifford Stein, *Introduction to Algorithms* (2022) — complexity
and data-structure choice; Jon Bentley, *Programming Pearls* (1986) —
problem framing, constants, and measured tuning; Maurice Herlihy & Nir
Shavit, *The Art of Multiprocessor Programming* (2012) — shared-state
correctness and progress conditions. Papers: Koen Claessen & John Hughes,
"QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs"
(ICFP, 2000) — property-based testing; David Goldberg, "What Every Computer
Scientist Should Know About Floating-Point Arithmetic" (*ACM Computing
Surveys*, 1991) — floating-point error and tolerances; C. A. R. Hoare,
"Communicating Sequential Processes" (*Communications of the ACM*, 1978) —
message passing over shared state. Practitioner: Ulrich Drepper, "What Every
Programmer Should Know About Memory" (2007) — cache behaviour, layout, and
working sets (hardware detail is dated; re-verify).

## Output format

```text
Problem: constraints (n, time, memory, latency), target complexity
Approach: algorithm/structure chosen, invariants, why alternatives lost
Correctness: oracle, property/fuzz/differential coverage, edge cases
Performance: profile hotspot, before → after on named workload
Concurrency: shared state, lock order, queue bounds, backpressure
Memory: working set, allocation behaviour, cache considerations
Not run: input regimes, sizes, or races not yet tested
Risks: where cleverness could bite, fallback if it does
```
