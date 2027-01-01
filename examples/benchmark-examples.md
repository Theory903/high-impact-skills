# Benchmark Examples: Weak vs Strong Output

Worked examples for calibrating quality in this pack. They are the comparison bar in [../shared/quality-floor.md](../shared/quality-floor.md): a new output
that would lose to the strong version below is not done.

## How to read the labels

Every example carries one label, and the label is part of the example — never strip it when quoting one.

- **Real pattern** — genericised from common, recurring real work. The task
  shape, failure mode, and fix structure are real; names, clients, and figures
  are removed or replaced with `[bracketed]` placeholders. Nothing here is a
  claim about a specific client, company, or incident.
- **Illustrative** — an invented scenario showing the shape of good output.
  Any number in it is hypothetical, marked `(illustrative)`, and must never be
  quoted as a result, benchmark, or market fact.

Rules for both labels: no invented client names, logos, testimonials, or
case-study claims; no number without a source or an `(illustrative)` tag; the
weak output is the plausible rushed first draft, not a straw man; the strong
output is short — strength is decision quality, evidence, and checkability,
not length.

## Scoring dimensions used throughout

| Dimension | Question it asks |
|---|---|
| Correctness | Is it true, and would it survive checking? |
| Evidence | Are claims tied to a source, test, or measurement? |
| Specificity | Could someone act on it without follow-up questions? |
| Risk honesty | Are unknowns, blast radius, and failure modes named? |
| Reversibility | Is the cost of being wrong stated and bounded? |
| Economy | Is every line earning its place? |

## 1. Routing decision — `real pattern`

**Task:** "Our checkout is slow and sales wants a landing page for a campaign
next week. Sort both out."

**Weak output:**

> I'll use the backend skill for checkout and the marketing skill for the
> landing page, run both in parallel, and report back when done.

**Strong output:**

> Two tasks, sequenced, not parallel. **Lead 1 (now):** backend scaling on
> checkout — measure where time goes before touching code; if the bottleneck
> is a third-party call, the fix and owner change. **Lead 2 (after):**
> marketing for the landing page, because driving campaign traffic into a
> slow checkout burns the spend. Escalate to a chain if measurement shows a
> data-layer problem. Next: profile checkout and report the top bottleneck
> with evidence before any fix is proposed.

**Why strong wins:**

| Dimension | Weak | Strong |
|---|---|---|
| Correctness | Assumes independence | Spots the dependency between tasks |
| Specificity | Skill names only | Order, first step, escalation trigger |
| Risk honesty | Silent | Names the cost of wrong sequencing |
| Economy | Short but empty | Short and load-bearing |

**Quality floor checklist:**

- [ ] Exactly one lead per task; supports are bounded, not co-owners.
- [ ] Dependencies and sequencing stated before work starts.
- [ ] First step gathers evidence when the cause is unknown.
- [ ] Escalation trigger named in advance, not improvised later.

## 2. Backend fix report — `real pattern`

**Task:** Report on fixing intermittent timeouts on a list endpoint.

**Weak output:**

> Fixed the timeout. Added an index and caching, performance is much better
> now. Should be fine in production.

**Strong output:**

> **Result:** list endpoint no longer times out under the failing query shape.
> **Cause:** unindexed filter forced a full scan as the table grew;
> reproduced locally with `[row count]` seeded rows. **Change:** composite
> index on `[filter columns]`, migration `[file]`, reversible by dropping the
> index. No cache added — it would have masked the cause. **Verification:**
> query plan before (scan) vs after (index seek); test suite `[command]`:
> pass. **Not run:** load test at production volume; staging data is smaller,
> so tail latency at full scale is unproven. **Risk:** index adds write cost
> on `[table]`; watch write latency after deploy. **Next:** deploy, compare
> p95 for `[window]`, roll back by dropping the index if writes regress.

**Why strong wins:**

| Dimension | Weak | Strong |
|---|---|---|
| Evidence | "Much better", no proof | Reproduction, query plans, test command |
| Risk honesty | "Should be fine" | Untested scale and write cost named |
| Reversibility | Not mentioned | Rollback is one named step |
| Specificity | Vague changes | Cause, change, and non-change justified |

**Quality floor checklist:**

- [ ] Cause reproduced before the fix, not guessed after it.
- [ ] Verification actually run, with the command named.
- [ ] What was *not* run stated as plainly as what was.
- [ ] Rollback path written down before deploy.

## 3. Marketing asset — `illustrative`

**Task:** Headline and subhead for a tool that reconciles invoices for small
finance teams. Scenario and figures invented.

**Weak output:**

> **Revolutionise Your Finance Workflow!** Our cutting-edge, AI-powered
> platform leverages synergies to supercharge productivity and unlock 10x
> efficiency for modern teams everywhere.

**Strong output:**

> **Close the month without chasing invoices.** Upload your bank statement;
> the tool matches payments to open invoices and flags only the exceptions a
> human needs to see. Built for finance teams of `[size]` who reconcile in
> spreadsheets today. If matching takes longer than your current process in
> the first month, cancel and keep your data export. *(Any efficiency figure
> used later must be measured — "saves `[X]` hours" only with a named source;
> `10x` here would be illustrative, not a claim.)*

**Why strong wins:**

| Dimension | Weak | Strong |
|---|---|---|
| Specificity | Fits any product ever | Names user, job, input, output |
| Correctness | Unverifiable superlatives | Claims a reader can test |
| Risk honesty | Invented `10x` as fact | Figures gated on measurement |
| Economy | Buzzwords, no information | Every clause does work |

**Quality floor checklist:**

- [ ] A named reader recognises their own job in the headline.
- [ ] Mechanism stated: input, transformation, output.
- [ ] No metric, testimonial, or logo without a traceable source.
- [ ] One clear next action; no competing calls to action.

## 4. Research synthesis — `real pattern`

**Task:** "Should we build on vendor A's API or vendor B's? Summarise what
you found."

**Weak output:**

> Both are good options with pros and cons. Vendor A is popular and well
> documented; vendor B is newer and cheaper. It depends on your priorities,
> so either could work.

**Strong output:**

> **Recommendation:** build on A; revisit if pricing changes. **Deciding
> evidence:** A's rate limits and error semantics are documented and
> versioned `[source, date]`; B's are undocumented, and two independent
> integration reports describe silent behaviour changes `[sources]`. B is
> cheaper at expected volume `[estimate, assumptions stated]`, but the saving
> is smaller than one incident of silent breakage. **Unknowns:** neither
> vendor publishes a verifiable uptime history; A's support response time is
> untested. **What would change this:** B publishing a versioned changelog
> and deprecation policy. **Next:** spike A's auth and webhook flow for
> `[timebox]` before committing.

**Why strong wins:**

| Dimension | Weak | Strong |
|---|---|---|
| Correctness | Balanced, therefore useless | Commits, with reasons that decide |
| Evidence | Adjectives | Dated sources, named gaps in evidence |
| Reversibility | No exit thinking | Revisit trigger stated up front |
| Specificity | "It depends" | Depends on what, quantified where possible |

**Quality floor checklist:**

- [ ] A recommendation is made; "both are fine" is a failure.
- [ ] Deciding evidence separated from background detail.
- [ ] Sources dated; stale or unverifiable claims flagged.
- [ ] The fact that would flip the conclusion is named.

## 5. Subagent brief — `illustrative`

**Task:** Delegate an audit of error handling across a codebase. Scenario
invented; paths are placeholders.

**Weak output:**

> Look through the codebase for error-handling problems and report anything
> bad you find. Be thorough.

**Strong output:**

> **Goal:** list every place errors are swallowed silently. **Scope:**
> `[src/]` only; ignore tests and generated code. **Method:** search for
> empty catch blocks, ignored return values, and log-and-continue on payment
> paths. **Return format:** table of `file:line | pattern | user-visible
> effect | severity`, plus a count by severity. **Constraints:** read-only;
> do not edit, do not run the full test suite. **Done when:** every match is
> classified or marked unclassified with a reason. **Escalate if:** a failed
> payment reports success — stop and report that first.

**Why strong wins:**

| Dimension | Weak | Strong |
|---|---|---|
| Specificity | "Anything bad" | Patterns, scope, exclusions named |
| Evidence | Free-form impressions | `file:line` for every claim |
| Risk honesty | No stop condition | Escalation trigger for the worst case |
| Economy | Unbounded thoroughness | Done-condition caps the work |

**Quality floor checklist:**

- [ ] Goal, scope, and exclusions in the brief, not in chat lore.
- [ ] Return format specified before work starts.
- [ ] Read/write permissions and forbidden actions explicit.
- [ ] A done-condition and an escalation trigger both exist.

## 6. Grilling round — `illustrative`

**Task:** Pressure-test a plan to launch a paid newsletter. Scenario and
figures invented.

**Weak output:**

> Sounds exciting! Have you thought about marketing? What platform will you
> use? Who is your audience? Pricing is important too. Let me know if you
> need help with the launch plan.

**Strong output:**

> Three questions decide whether this works; answer in order. **1. Who pays,
> for what outcome?** "People interested in `[topic]`" is not an answer —
> name the job they hire it for and what they use instead today. **2. What is
> your unfair supply?** If a competent writer could produce the same issue
> from public sources, the moat is zero; what do you know or access that they
> cannot? **3. What number kills it?** Pick now, before launch: if paid
> subscribers are below `[threshold]` (illustrative) after `[period]`, you
> stop or pivot — write the threshold down. Weak answers to 1 and 2 mean fix
> positioning before building anything.

**Why strong wins:**

| Dimension | Weak | Strong |
|---|---|---|
| Correctness | Questions anyone could ask | Questions that can kill the plan |
| Specificity | Topics, not tests | Each question has a pass/fail shape |
| Risk honesty | Encouragement as analysis | Pre-committed kill criterion |
| Economy | Five shallow prompts | Three load-bearing ones, ordered |

**Quality floor checklist:**

- [ ] Questions target assumptions the plan cannot survive losing.
- [ ] Each question states what a weak answer looks like.
- [ ] A kill/pivot threshold is set before effort is sunk.
- [ ] No praise padding; encouragement is not a finding.

## No-compromise gates

These gates apply to every example above and to any output compared against
them. Failing one gate fails the output, however polished it looks. Speed,
cost, and deadline pressure do not waive a gate; they change scope,
sequencing, or routing instead (see
[../shared/quality-floor.md](../shared/quality-floor.md)).

1. **No invented facts.** Names, numbers, quotes, testimonials, and results trace to a source or carry an `(illustrative)` label.
2. **No unrun verification claimed.** Tests, checks, and measurements are reported as run, failed, or not run — never implied.
3. **No silent scope change.** Doing less than asked is declared, with what was cut and why, before sign-off.
4. **No hidden irreversibility.** Deploys, sends, deletes, spends, and public claims name their rollback or state there is none.
5. **No borrowed confidence.** Certainty matches evidence; sampled, assumed, and measured claims are labelled as what they are.
6. **No unowned next step.** Every output ends with a next action, an owner, and the trigger that would reopen the decision.
7. **No checker weaker than the stakes.** Money, security, legal, and public-facing claims are verified at or above builder strength.
8. **No averaging away disagreement.** Conflicting evidence is shown as conflict, with the deciding test named — not blended into a middle.

An output that clears all eight gates and matches the strong example on its deciding dimensions is shippable. Anything else is a draft, labelled one.
