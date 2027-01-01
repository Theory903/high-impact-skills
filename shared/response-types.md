# Response Types

Selector for the twelve response types: pick by the decision the
reader must make, not by the work you did, then use that type's exact
headers in order. Header definitions and universal rules are
canonical in [output-formats.md](output-formats.md) — this file does
not restate them. Reasoning: [reasoning-protocol.md](reasoning-protocol.md).
Which skill leads: [../INDEX.md](../INDEX.md). Who checks:
[agents-index.md](agents-index.md).

Mixed outputs pick the primary type and borrow a section; they do
not invent a new structure. If this file and output-formats.md ever
appear to conflict, output-formats.md wins and this file is corrected.

| Reader must… | Type | Canonical format |
|---|---|---|
| Choose between options | Decision | [Decision](output-formats.md#decision) |
| Judge existing work | Audit | [Audit](output-formats.md#audit) |
| Approve a sequence of future work | Plan | [Plan](output-formats.md#plan) |
| Accept a software change | Code change | [Code](output-formats.md#code) |
| Trust a synthesis of evidence | Research | [Research](output-formats.md#research) |
| Commit money, time, or reputation | Pitch | [Pitch](output-formats.md#pitch) (public copy: [Marketing](output-formats.md#marketing)) |
| Govern: review performance and risk | Board review | [Board review](output-formats.md#board-review) (extends [Report](output-formats.md#report)) |
| Understand and contain a failure | Incident | [Incident](output-formats.md#incident) |
| Know where things stand | Status update | [Status update](output-formats.md#status-update) ([Report](output-formats.md#report) compressed) |
| Answer frontier questions before building | Grilling round | [Grilling round](output-formats.md#grilling-round) |
| Hear distinct professional lenses | Persona review | [Persona review](output-formats.md#persona-review) |
| Trust the money picture | Finance review | [Finance review](output-formats.md#finance-review) |

## 1. Decision

*When:* choosing between options, including do-nothing.
*Length:* one screen; options table does the heavy lifting.
*Headers:* `Decision` → `Why` → `Options` → `Rejected and why` →
`Proof` → `Not run / unknown` → `Risks` → `Next`

## 2. Audit

*When:* reviewing a site, repo, funnel, design, books, or operation.
*Length:* findings table first-class; prose only for impact.
*Headers:* `Verdict` → `Findings` → `What is working` → `Proof` →
`Not checked` → `Risks` → `Next`

## 3. Plan

*When:* work sequenced over time.
*Length:* steps table plus milestones; no narrative padding.
*Headers:* `Goal` → `Steps` → `Milestones` → `Assumptions` →
`Not planned` → `Risks` → `Stop condition` → `Next`

## 4. Code change

*When:* implementation work and changes.
*Length:* result, changes table, verification — before explanation.
*Headers:* `Result` → `Changes` → `How to run` → `Verification` →
`Not run` → `Risks` → `Next`

## 5. Research

*When:* a decision needs evidence gathered before committing.
*Length:* synthesis first, evidence table second, source detail last.
*Headers:* `Answer` → `Evidence` → `Inference` → `Unknowns` →
`Not checked` → `Risks` → `Next`

## 6. Pitch

*When:* asking a buyer, partner, investor, or audience for commitment.
*Length:* short enough to read aloud; proof carries the weight.
*Headers:* `Hook` → `Offer` → `Proof` → `Why now / why this seller` →
`Risk reversal` → `Not included` → `Next`

## 7. Board review

*When:* governance review of performance, cash, and risk.
*Length:* headline numbers and decisions needed on page one;
appendices carry detail.
*Headers:* `Headline` → `Numbers` → `What drove it` →
`Risks and existential exposures` → `Decisions needed` →
`Not measured / unknown` → `Next`

## 8. Incident

*When:* production failure, security exposure, data loss, or broken
customer commitment.
*Length:* terse timestamped updates during; complete write-up after.
*Headers:* `Status` → `Impact` → `Timeline` → `Cause` →
`Fix and verification` → `Not yet known` → `Risks` → `Next`

## 9. Status update

*When:* reporting where work stands (daily/weekly, sprint, pilot).
*Length:* the shortest type; needs scrolling = split it.
*Headers:* `Headline result` → `Progress` → `What drove it` →
`What did not move` → `Blocked / at risk` → `Not measured` → `Next`

## 10. Grilling round

*When:* pressure-testing before committing (fuzzy, expensive, or
irreversible work goes here first).
*Length:* questions only.
*Headers:* `Decision under test` → `Frontier questions` →
`Kill criteria proposed` → `Unknowns that block` → `Next`

## 11. Persona review

*When:* distinct professional lenses on a pitch, plan, or decision.
*Length:* 2–3 personas by default, hard maximum 4; verdicts
comparable side by side.
*Headers:* `Decision and owner` → `Panel` → `Verdicts` →
`Disagreements` → `Missing evidence` → `Owner's call` → `Next`

## 12. Finance review

*When:* cash, books, unit economics, forecast, or governance review.
*Length:* cash first, profit second, forecast last; assumptions on
every projection.
*Headers:* `Cash verdict` → `Numbers` → `Unit economics` →
`Books and compliance` → `Forecast and scenarios` → `Not checked` →
`Risks` → `Next`
