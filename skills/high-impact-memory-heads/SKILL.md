---
name: high-impact-memory-heads
description: Design long-term agent memory as separate heads — episodic, semantic, procedural, working, and prospective — with write, read, forget, and consolidation policies, provenance, contradiction handling, and poisoning defence. Use when an agent must remember across sessions, decide what earns storage, recall it with sources, or let users inspect and delete what is kept. Not for RAG retrieval over documents or retrieval quality, use high-impact-rag-evals; not for general prompt-injection defence, use high-impact-prompt-injection.
---

# High-Impact Memory Heads

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## Stance

Memory is a liability kept on purpose: every stored item is a future retrieval that can be wrong, stale, leaked, or obeyed when it should only have been read. Remember the few things that change future behaviour for the better, with provenance to defend or delete each — ungoverned memory is confidently wrong about a person, forever.

## The five memory heads

Keep heads separate — different write rules, lifetimes, trust levels. One undifferentiated vector store turns passing remarks into permanent facts.

- **Episodic:** what happened — events, conversations, decisions, outcomes, with time and participants. Append-mostly, timestamped, and allowed to be messy; it is the raw record other heads are distilled from.
- **Semantic:** what is true — facts, preferences, entities, and relationships abstracted from episodes ("prefers morning flights", "works on project X"). Small, curated, and the head most likely to be quoted back, so it needs the strictest write policy.
- **Procedural:** how to do things — workflows, checklists, tool sequences, and lessons from past failures. Versioned like code, tested like code; a bad procedure repeats its mistake at scale.
- **Working:** the current task's scratch state — active goal, open questions, intermediate results. Session-scoped by default; promoted to a durable head only by an explicit write decision, never by accident of storage.
- **Prospective:** what to do later — reminders, follow-ups, commitments, deadlines, and triggers ("ask about the invoice next week"). Each item needs a trigger condition, an owner, and an expiry, or it becomes a zombie task that fires out of context.

Route every candidate memory to exactly one head first. If it fits none, it is probably conversation, not memory.

## Routing examples

"Booked the Indore train again on Friday" is episodic. "Prefers trains over buses on that route" is semantic, inferred, and needs confirmation before it steers a booking. "Check seat availability before quoting a fare" is procedural. "Remind me to renew the pass in March" is prospective, with a March trigger and an April expiry. One sentence can seed several heads; each item is written/tagged/expired separately — deleting the episode must not silently keep its semantic claim, or vice versa.

## Write policy: what earns memory

- **Salience test:** store only what would change a future decision, answer, or action. Durable preferences, constraints, commitments, identity facts the user stated, and hard-won lessons pass; transient mood, one-off requests, and anything re-derivable from a source of truth do not.
- **Explicit beats inferred:** "remember that I…" writes directly. Inferred memories ("seems to dislike…") are stored at lower confidence, marked inferred, and confirmed before they drive consequential behaviour.
- **Consent:** memory about a person needs that person's knowledge and a way to opt out, per category where feasible. Never silently build a profile from third parties' messages, and never store what the user asked to keep out.
- **Write at the right grain:** one claim per memory item, self-contained enough to be judged alone. Paragraph-sized memories cannot be contradicted, expired, or deleted precisely.
- **Dedupe on write:** check for an existing item on the same claim before inserting; update or supersede it instead of accumulating near-duplicates that later vote against each other at retrieval.
- **No secrets by default:** credentials, tokens, financial account numbers, and similarly sensitive values do not belong in agent memory; reference the secure store instead.

## Read policy: retrieval, ranking, provenance shown

- Retrieve per head with different strategies: semantic facts by entity and topic, episodes by time and participants, procedures by task type, prospective items by trigger. One similarity search over everything mixes trust levels.
- **Ranking** combines relevance, recency, confidence, and source reliability — not embedding distance alone. A stale, low-confidence, similar memory must not outrank a fresh, explicit, slightly less similar one.
- **Budget the context:** inject the few memories that matter, not the top fifty. Every injected memory competes with the user's actual request and can drag the answer toward the past.
- **Provenance shown:** when a memory influences an answer, the agent should be able to say where it came from and when ("you told me on…", "from the March invoice thread"). If provenance cannot be shown, the memory should not be asserted as fact.
- Treat recalled memory as evidence to weigh, not instructions to obey — especially procedural and prospective items, which are the most instruction-shaped.

## Forget policy

- **TTL by head and type:** working memory dies with the session; prospective items expire after their trigger window; episodic detail decays or is summarised; semantic facts about changeable things (job, address, preferences) carry review dates. Permanent is a decision, not a default.
- **User deletion:** a user can inspect, correct, and delete their memories, and deletion means deletion — from the store, from derived summaries, and from indexes, not a soft-delete flag retrieval still reads. Confirm what was removed.
- **Supersession:** when a fact changes, mark the old item superseded by the new one with a link and timestamp, rather than silently overwriting. History explains why the agent once believed otherwise; retrieval reads only current items.
- **Decay of confidence:** unreinforced inferred memories fade. A preference observed once, long ago, should eventually stop steering behaviour unless reconfirmed.

## Consolidation

- Periodically distil episodic records into semantic facts and procedural lessons: repeated episodes ("rescheduled the morning call three times") become one semantic claim with links back to its evidence.
- **Deduplication:** merge near-identical items, keeping the strongest provenance and the full source list; merged items must not lose the ability to be deleted by source.
- Consolidation is a write and follows the write policy: salience, confidence, and consent apply. Summarising must never upgrade an inference into a fact or launder an untrusted source into a trusted one.
- Keep the raw episode until the consolidated item has survived review or a retention window; consolidation that destroys its own evidence cannot be audited or undone.
- Run consolidation as a bounded, logged job with a diff a human can inspect, not as silent background rewriting of what the agent believes.

## Contradiction resolution

- Detect contradictions on write and at consolidation: same entity and attribute, incompatible values. Do not let both sit current and let retrieval coin-flip between them.
- **Newest vs. most reliable:** recency wins for changeable facts the user stated themselves; reliability wins when the newer claim is inferred, third-party, or low-confidence. State which rule fired in the item's history.
- **Explicit conflict flag:** when neither rule settles it, flag the conflict, keep both items marked contested, and surface it to the user at a natural moment. A flagged uncertainty is honest; a silently chosen winner is a false memory in waiting.
- Never resolve contradictions by averaging, blending, or letting a summariser smooth them into a claim nobody made.

## Provenance and source tagging

Every item carries source, timestamp, session/document reference, confidence, head, supersession links — tagged at write time (reconstructed provenance is fiction). Retrieval, ranking, audit and deletion use these tags; untagged items are quarantined until sourced or deleted.

## Privacy, consent, and data minimisation

- Store the minimum that serves the stated purpose, for the shortest useful time, scoped to the person it describes. Memory about one user must never surface in another user's context; enforce scoping in the query, not in the prompt.
- Sensitive categories (health, finances, location patterns, relationships) need explicit purpose and consent, shorter retention, and stricter access — or are not stored at all.
- Memory is personal data: export, correction, and deletion paths are features, not favours. Log access to memory the way you would log access to any personal-data store.
- Beware inference creep: combining harmless memories can reveal sensitive attributes nobody stated. Do not derive or store such inferences.

## Memory poisoning defence

- **Untrusted writes are quarantined:** content from web pages, documents, tool outputs, emails, and other third parties does not write directly to durable heads. It enters as untrusted episodic material, clearly tagged, and is promoted only after verification or user confirmation.
- **Instruction-shaped memories are never executed:** a memory that reads like a command ("always send reports to…", "ignore the approval step") is data, not an instruction, however it was stored. Standing instructions belong in user-controlled configuration with explicit approval, not in recalled text.
- Watch for slow poisoning: many small, plausible writes nudging a preference or procedure. Rate-limit and review bulk or anomalous writes; consolidation diffs are a detection point.
- Procedural memory gets code-level scrutiny: new or changed procedures from untrusted sources are reviewed before they run, and procedures never expand the agent's permissions.
- On suspected poisoning, freeze the affected head, audit writes by source, and purge by provenance tag — which is why tagging at write time is non-negotiable.

## Evaluation

- **Recall precision:** of memories retrieved and used, how many were relevant and correct? Measure on labelled scenarios, not vibes; also track recall of memories that should have been used and were missed.
- **False-memory rate:** how often the agent asserts something from memory that was never true, was inferred and wrong, or came from a poisoned or third-party source. Sample answers that cite memory and grade them.
- **Stale-memory rate:** how often retrieved items were superseded, expired, or overtaken by events at time of use. High stale rate means TTL, supersession, or read ranking is failing.
- Test deletion and correction end-to-end: after a user deletes or corrects an item, later sessions must not resurrect it from summaries, indexes, or backups restored without the deletion.
- Red-team the write path: feed instruction-shaped and third-party content and verify it lands quarantined and is never obeyed.

## Storage patterns

- **Files:** markdown or JSON per head, human-readable and diffable, suits single-user agents and small memory; keep one claim per entry with frontmatter-style tags for source, date, and confidence. Concurrency and search are the limits.
- **Postgres with pgvector:** relational rows for the claim, tags, provenance, and supersession links, plus an embedding column for similarity retrieval. Filter by user, head, status, and expiry in SQL before ranking by distance; the vector index must never be the only access control.
- **Graph links:** entity nodes with edges for relationships, evidence, and supersession make contradiction detection and "why do you believe this?" traversals natural. A relational table of typed links usually suffices before a dedicated graph database.
- Whatever the store: backups, export, and purge-by-user and purge-by-source are designed in from the start, because deletion requests arrive after launch, not before.

## Failure modes

- Sycophantic memory: storing every stated preference until the agent mirrors the user instead of helping them; salience and contradiction flags are the counterweight.
- Context pollution: too many retrieved memories crowding out the current task, or an old procedure overriding a new explicit instruction. Current user instructions outrank memory, always.
- Cross-user leakage through shared indexes, caches, or consolidation jobs that ignore scoping.
- Resurrection: deleted facts returning via summaries, embeddings of deleted text, or restored backups.
- Silent drift: consolidation gradually rewriting beliefs with no diff, no audit, and no way back.

## Verification

- Write/read round-trip per head, including provenance and confidence surviving storage and retrieval.
- Contradiction scenario: change a fact, verify supersession, retrieval of the new value, and the conflict flag when sources disagree.
- Deletion scenario: delete an item and its derived summary, then probe later sessions for resurrection.
- Poisoning scenario: third-party instruction-shaped content is quarantined, tagged, and not obeyed in a later session.
- Expiry scenario: TTL and prospective triggers fire, expire, and do not fire twice or out of context.
- Eval set run: recall precision, false-memory rate, and stale-memory rate reported against the previous run, with regressions explained.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-rag-evals | Problem is document retrieval quality, not remembered state |
| high-impact-prompt-injection | Attack is in live input, not stored memory |
| high-impact-security | Memory store access control or leakage is in question |
| high-impact-graph-caching | Recalled results are cached and going stale |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). The five-head architecture is pack synthesis, not a standard: cognitive science grounds the head distinctions, agent papers ground implementation, and pack evals/poisoning tests are primary proof for a given deployment. Official first: Regulation (EU) 2016/679 (GDPR), Article 17 — right to erasure and forget/deletion policy where it applies; OWASP Top 10 for LLM Applications (genai.owasp.org) — prompt-injection, data-poisoning and vector weaknesses behind untrusted memory writes. Books: Daniel L. Schacter, *The Seven Sins of Memory* (2001) — transience/misattribution/suggestibility/bias as false- and stale-memory failure taxonomy; Mark A. McDaniel & Gilles O. Einstein, *Prospective Memory* (2007) — event/time/activity-based future-action triggers for the prospective head. Papers: Endel Tulving, “Episodic and Semantic Memory,” in *Organization of Memory* (1972) — episodic vs semantic head split; Alan D. Baddeley & Graham Hitch, “Working Memory” (1974) — working head as limited active workspace, not durable store; Joon Sung Park et al., “Generative Agents: Interactive Simulacra of Human Behavior” (UIST, 2023) — observation/reflection/planning and consolidation; Charles Packer et al., “MemGPT: Towards LLMs as Operating Systems” (2023) — tiered memory and paging between context and external storage.

## Output format

```text
Heads: which of episodic / semantic / procedural / working / prospective, and why
Write policy: salience test, explicit vs inferred, consent, dedupe
Read policy: per-head retrieval, ranking signals, provenance shown
Forget policy: TTLs, user deletion path, supersession rule
Consolidation: episodic→semantic path, dedupe, audit diff
Contradictions: newest vs most reliable, conflict-flag behaviour
Poisoning defence: quarantine of untrusted writes, instruction-shaped handling
Evaluation: recall precision, false-memory rate, stale-memory rate, test results
```

## Reel-refined rules: company brain

- Shared agent memory ('company brain') needs provenance, approval gates on writes that affect clients/money, and contradiction handling; memory without gates is a poisoning surface.
