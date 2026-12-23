# Routing a request to a verified result

## ENG-A · Match the verb
| Request | First action | Stop when |
|---|---|---|
| Explain a condition | Trace one passing and one denied input | Reader can predict the result and edge case |
| Simplify a snippet | Compare the shortest clear alternatives | Example preserves semantics or labels the intentional change |
| Review a diff | Read affected contract and caller | Prioritized findings cite location, trigger, impact, fix and verification gaps |
| Fix a defect | Reproduce from the user entry point | A regression test exercises the same path and affected integrations are checked |
| Improve the entire codebase | Inventory authored scope and classify findings | Account for each path and all consequential findings |
| Choose a dependency | Verify runtime, support, license, existing capabilities and failure behavior | State what the dependency buys and when to remove it |

## ENG-B · Trace one feature
Example symptom: a saved owner appears correctly until reload. Capture the outgoing patch, server normalization, persisted value, subsequent read and cache identity. Stop at the first divergence. If the database is correct and the GET response is stale, another write or a longer client delay will not repair the read. Test with a fresh session, a rejected edit and an organization switch. Keep provisional diagnoses separate from evidence.

## ENG-C · Keep change scope explicit
If asked to make code shorter, a helper is justified when it owns a stable rule or makes a risky boundary legible. Compare branches, hidden queries, effects and new concepts. Reject a one-liner that eagerly performs both actions. For delicate changes, summarize the old behavior, new behavior, unchanged invariant and actual checks. Omit this structure for small direct answers.

Use [OpenAI's public skills catalog](https://github.com/openai/skills) to locate specialized workflows when researching an unfamiliar task. Inspect scope and permissions before adopting any workflow. Treat external examples as references only.
