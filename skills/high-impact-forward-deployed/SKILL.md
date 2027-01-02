---
name: high-impact-forward-deployed
description: Embedded delivery in a client's real workflow — discovery in their mess, data/systems/habits audit, smallest adopted slice, integration, change management, adoption metrics, proof, pricing, client-owned handover. Use when shipping AI/software into an existing organisation or judging pilot adoption — including a loved pilot with zero users months later. Not for greenfield strategy (high-impact-startup), persona review (high-impact-personas), selling without delivery (high-impact-gtm), or your own product's adoption failure with no client organisation, use high-impact-lazy-smart.
---

# High-Impact Forward Deployed

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Decide what "deployed" means before code: named real users, a real task, their systems,
you not in the room. Success needing you present is a demo with a calendar invite.
Embedded work trades breadth for contact: make one workflow measurably better, leave
something the client can run and extend without you.

## Working rules

### Discovery in the client's mess

- Shadow the actual work before interviewing about it: a full cycle, including the
  spreadsheet, chat thread, re-typing, and the person everyone actually asks.
- Map the workflow as performed, not as documented. Handoffs, waits, and workarounds are
  requirements in disguise; note the unofficial source of truth.
- Find three people early: sponsor who pays, champion who pushes peers, sceptic whose
  objections are usually the real spec. No champion, no adoption — escalate before building.
- Record the baseline in the client's units: hours/week, error rate, turnaround, cost per
  case. Without it, every later claim is marketing.

### Audit data, systems, and habits

- **Data:** where it lives, owner, dirtiness in the wild, access granted versus promised.
- **Systems:** integration points, auth, limits, sandboxes, change windows, who approves a
  production change. A blocker found in week six was findable in week one.
- **Habits:** what the team will not give up, what they abandoned and why. Abandoned tools
  are data; failure is usually workflow fit, not features.
- Score blockers by impact and reversibility; put the top three to the sponsor in writing
  before committing to a date.

### Ship the smallest adopted slice

- Cut scope until one user group gets one complete outcome end-to-end, inside tools they
  already open. A narrow slice used daily beats a broad platform used at the demo.
- Prefer boring integration: (1) write into the system of record via its API; (2) read-only
  sync plus human-confirmed write; (3) validated file/spreadsheet bridge; (4) new UI only
  when the first three cannot carry the task. Each ships with logging, manual fallback, and
  a named failure owner.
- Keep a visible "not yet" list; written deferrals prevent scope creep.

### Change management is delivery

- Train on real cases, not sample data. The champion teaches session two while you watch;
  if they cannot teach it, it is not adopted yet.
- Make the new way easier than the old on day one, or expect reversion. If the old path
  closes, the sponsor closes it publicly, with a date.
- Feedback loop with named users: what broke, what was slower, what they bypassed. Fix
  bypasses first — they mark where design fights the job. Report adoption to the sponsor,
  not features shipped.

### Adoption metrics, not demo metrics

- Demo metrics (applause, sign-ups, accuracy on clean data) predict nothing. Track weekly
  active users in the target group, share of eligible cases on the new path, time/error
  versus baseline, bypass rate, support questions per user.
- Set the adoption bar before launch — e.g. most eligible cases on the new path for several
  weeks unprompted — and agree the miss response: fix, shrink, or stop. A pilot with no
  kill criterion is a subscription to hope.
- Label verified results (measured in their systems) separately from claims; never blend.

### Proof that compounds

- Case study while fresh: baseline, slice, adoption numbers, what failed first, what the
  client now owns. Consent for names/numbers at delivery; without it, method and outcome
  type only.
- Extract reusable assets each time — integration pattern, audit checklist, training
  script, eval cases. Client two should cost less to serve than client one.

### Scope and price embedded work

- Sell phases with exit ramps, not open-ended presence: paid discovery/audit, fixed slice
  with adoption bar, optional expansion. Each phase ends in something the client owns.
- Price outcome and risk, not hours alone: state assumptions, access needs, and what
  reopens the price. Time-boxed retainers for adoption support; uncapped availability, no.
- Charge for discovery. Free audits attract clients granting neither access, champion,
  nor decisions.

### Exit, handover, and ethics

- Plan exit on day one: docs in the client's words, credentials/data in their accounts,
  runbook for top failures, named internal owner trained before you leave.
- Handover test: owner runs a full cycle, handles one failure, explains it to a peer, you
  silent. Gaps are unfinished work, not their failure. Leave a "next / would not do" note.
- No lock-in by obscurity: no undocumented prompts, personal accounts holding client data,
  or complexity whose only function is retention. A client who cannot leave is a hostage.
  State data use, model limits, human-in-loop points; report bad news early, with options.

### Career angle (secondary)

- Suits engineers who like ambiguous, customer-facing problem-solving. Proof:
  shipped-and-adopted systems with numbers, not certificates.

## Gates

- No build before sponsor, champion, baseline, and data access are named in writing.
- No launch without adoption bar, kill/fix criterion, and manual fallback.
- No production change in client systems without their approver and rollback path.
- No public case study, name, or number without consent.
- No handover done until the owner passes the silent test.

## Verification

- Adoption metrics from client systems, not self-report; bypass rate checked.
- Integration failures logged with owner/response time; fallback exercised once.
- Handover pack proven by owner using it; consent recorded before proof is shown.
- Verified versus claimed labelled; reusable assets filed before close.

## Bring in support

Router approval gates apply (merge, publish, spend, client contact, access, data).

| Support skill | Call it when |
|---|---|
| high-impact-personas | FDE + sceptical-customer review before committing |
| high-impact-one-person-business | Packaging, pricing tiers, proof as pitch |
| high-impact-security | Client data, access, credentials |
| high-impact-rag-evals | Retrieval quality inside the slice |

## Worked example (hypothetical)

Input: a clinic wants AI scheduling across all branches after an impressive demo. Decision: observe the real booking workflow first, then ship the smallest adopted slice — reminder drafting inside the existing system for one branch — with an adoption bar agreed before launch and the champion trained to teach session two. Bad: roll out everywhere on demo enthusiasm. Output shape: workflow and baseline, audit findings, slice and integration, adoption metrics, scope and price, handover plan, risks, next step.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official
first: the client's own systems and records — baseline, usage, bypass rate —
are the primary evidence; no external standard certifies adoption. NIST *AI
Risk Management Framework (AI RMF 1.0)* (2023, nist.gov) —
govern/map/measure/manage ownership when AI risk inside the client's
organisation is in scope. Practitioner (vendor, capability and role claims
only): Palantir's own Forward Deployed Engineering descriptions
(palantir.com) — embedding with customers and signing up for outcomes.
Books: Everett M. Rogers, *Diffusion of Innovations* (1962) — adopter
categories and champion dynamics; John P. Kotter, *Leading Change* (1996) —
coalition, short-term wins, anchoring change; Matthew Skelton & Manuel Pais,
*Team Topologies* (2019) — ownership and cognitive load at handover; Teresa
Torres, *Continuous Discovery Habits* (2021) — weekly contact with real
users over demo feedback. Papers: Fred D. Davis, "Perceived Usefulness,
Perceived Ease of Use, and User Acceptance of Information Technology" (*MIS
Quarterly*, 1989) — usefulness and ease predict acceptance; Viswanath
Venkatesh, Michael G. Morris, Gordon B. Davis & Fred D. Davis, "User
Acceptance of Information Technology: Toward a Unified View" (*MIS
Quarterly*, 2003) — social influence and facilitating conditions beyond
usefulness alone.

## Output format

Plan/report ([output-formats](../../shared/output-formats.md)): workflow + baseline,
audit, slice + integration pattern, adoption bar/metrics, scope/price, handover, risks, next.

## Reel-refined rules: embedded, shipped, adopted

- Demo excitement is not adoption; blockers are messy data, old systems, and team habits.
  Judge by embedded-shipped-adopted evidence with numbers, not pilot enthusiasm.
- Show the Tuesday-afternoon version, not the demo: real users, real data, you not in the
  room. Attributed market stats stay labelled until verified.
