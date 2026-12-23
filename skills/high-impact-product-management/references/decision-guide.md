# Outcome, scope and launch decisions

## PM-A · One decision per spec
Write the customer, observed problem, current alternative and source. Define a measurable outcome with denominator, time window, baseline status, target rationale and guardrail. Include the smallest complete journey, non-goals, operational owner, dependency, acceptance evidence and rollback trigger. Unknown numbers stay unknown. Use a simple impact and effort comparison when inputs are rough. If using RICE, align reach windows and effort units and show which uncertain assumption reverses the ordering.

## PM-B · Worked milestone review
A vendor shows a demo and an API collection. Engineering reports a merged endpoint. QA has exercised only the happy path in staging. Record separate states for contract available, implemented, integrated, tested, accepted and released. Evidence for one state cannot establish the others. Provide the frontend team with endpoints, schema version, missing decisions and safe parallel work. State the milestone risk and the next decision owner, without inventing an ETA.

## PM-C · Release gate
For changes to owner assignment, measure eligible leads successfully reassigned within the defined window divided by all eligible attempted reassignments, deduplicated by intended operation. Pair with unauthorized changes, reversal rate and support load. If a pilot fails an access check, stop expansion, contain affected data, recover state and require independent retest. A rise in clicks alone cannot establish value.

For a schedule, map prerequisites and critical path, check actual owner availability and separate elapsed time from effort. Present a range conditional on dependencies. Benchmark structure against this public [feature specification skill](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/write-spec/SKILL.md).
