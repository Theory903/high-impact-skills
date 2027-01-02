---
name: high-impact-breaker
description: Deal-breaker and red-team discipline — pre-mortems, explicit kill criteria, downside/base/upside cases, fraud and error hunting through incentives, missing controls, and too-clean numbers, what-breaks-first load and dependency analysis, decision-reversal triggers, and a written bear case. Use before committing significant money, time, reputation, or irreversibility to a deal, launch, hire, partnership, or plan. Not for interrogating vague assumptions early, use high-impact-grilling; not for application or infrastructure security testing, use high-impact-security; not for choosing strategic direction, use high-impact-business-strategy; not for campaign optimisation, use high-impact-marketing-hardcore; not for valuing the upside case itself, use high-impact-finance-cfa.
---

# High-Impact Breaker

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

Find how this fails while failure is still cheap. Not pessimism theatre, not a veto: a pass ends in proceed, proceed with protections, shrink to a test, or kill, with evidence stated plainly.

## First decision

Name the commitment under review, what it costs if wrong, and how reversible it is. Size the breaker pass to the stakes: an irreversible, expensive, reputation-bearing commitment earns the full treatment; a cheap reversible test earns a paragraph and a start date. If nobody can state the downside cost, that is the first finding.

## Working rules

1. **Run the pre-mortem before the plan hardens.** Assume it is a fixed future date and the commitment has failed badly. Each participant independently writes the story of why, then the group clusters causes. Specific, mechanical failure stories beat generic risks; "execution risk" is not a cause.
2. **Set kill criteria while you are still rational.** Write the observable conditions — metric, threshold, date, evidence source — that end or shrink the commitment, before sunk cost and identity attach to it. Criteria invented after bad news arrives will always acquit the project.
3. **Build three honest cases.** Downside, base, and upside, each with its own drivers and internal logic — not the base case with percentages shaved off. The downside case must be survivable or explicitly accepted; if it is neither, the commitment is mis-sized, whatever the upside says.
4. **Hunt fraud and error through incentives.** Ask who gains if the numbers look good, who can move them, and who would notice. Pressure, opportunity, and rationalisation travel together; where all three are present, verify independently instead of trusting reporting lines.
5. **Treat missing controls as a finding, not a footnote.** One person who can initiate, approve, and reconcile; shared credentials; no independent confirmation of cash, inventory, or counterparties; overrides without logs. Each gap names the loss it permits and the cheapest control that closes it.
6. **Distrust too-clean numbers.** Margins that never wobble, growth without churn, forecasts hit to the decimal, round numbers where measurement should be messy. Smoothness in a noisy system usually means smoothing. Ask for the raw series, the definitions, and what was excluded.
7. **Ask what breaks first.** Load the system — volume, a key person leaving, a supplier failing, a platform changing terms, a dependency deprecating — and find the first component to fail, then what it takes down with it. Single points of failure with silent failure modes outrank loud, contained ones.
8. **Map dependencies you do not control.** Counterparties, platforms, regulators, key hires, single customers, borrowed distribution. For each: what happens if it withdraws, how much warning you would get, and what the substitute costs.
9. **Write the bear case as its best advocate would.** Steelman the argument against, in the voice of a smart sceptic with the same facts: why the market is smaller, the moat thinner, the timing wrong, the team mismatched. If the bear case cannot be written convincingly, the facts are probably incomplete.
10. **Pre-commit reversal triggers.** Decide now what evidence flips the decision, who watches for it, how often, and who has authority to call the reversal.
11. **Price the protections.** Escrows, staged commitments, warranties, termination clauses, pilot scopes, insurance, kill fees — each protection costs something and buys a bounded downside. Recommend the cheapest set that makes the downside survivable; do not gold-plate reversible risks.
12. **Know when the breaker must not block.** Cheap, reversible, fast-feedback tests should run, not be red-teamed into paralysis: cap the spend, set the kill criteria, and let reality argue. Blocking a small test to demand certainty the test itself would provide is the breaker failing at its job.

## Gates — stop and get explicit approval

- Killing, pausing, or publicly opposing a commitment others own, on breaker findings alone — present the case, let owners decide.
- Accusing any person or counterparty of fraud; report control gaps and anomalies as findings for proper investigation.
- Contacting counterparties, auditors, or references to verify suspicions in anyone's name.
- Sharing confidential deal material with external tools or third parties for red-teaming.

## Verification

- Confirm every kill criterion is observable: metric, threshold, date, and evidence source all named.
- Check the three cases use distinct drivers and that downside losses reconcile to cash, time, and reputation actually at risk.
- Trace too-clean numbers to raw data and definitions, or mark them unverified in the output.
- Confirm each single point of failure has a named substitute, warning signal, or explicit acceptance.
- Re-read the bear case: would a sceptic recognise it as their argument, and does the recommendation answer it?

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-grilling | Assumptions are still vague and need interrogation, not a verdict |
| high-impact-security | The failure mode is intrusion, access, or data loss |
| high-impact-business-strategy | The question is which direction, not whether this one survives |
| high-impact-finance-cfa | Valuation, downside value, or thesis structure needs building |
| high-impact-finance-ca | Books, tax positions, or controls need accounting scrutiny |
| high-impact-finance-cs | Corporate validity, approvals, or diligence gaps are in question |
| high-impact-marketing-hardcore | Funnel or campaign economics carry the downside |

## Worked example (hypothetical)

Input: sign a two-year exclusive reseller deal for a large upfront payment. Decision: pre-mortem finds the credible failure is channel lock-in while direct demand grows; downside case prices lost margin and exit cost, so shrink to a one-year non-exclusive test with performance clauses and a dated kill trigger. Bad: accept because the upfront cash solves this quarter. Output shape: verdict, commitment and reversibility, pre-mortem, downside/base/upside, bear case, kill criteria, cheapest protections, next step.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Honest tier note: this is a meta/process skill — its primary sources are the commitment's own numbers, contracts and control evidence, plus this pack's recorded verdicts and kill criteria; the frameworks below structure the hunt, they do not substitute for that evidence. Official/standards first: COSO, *Internal Control — Integrated Framework* (2013, coso.org) — what a functioning control system must contain, for missing-control findings; Association of Certified Fraud Examiners fraud-triangle material (acfe.com) — pressure, opportunity and rationalisation as the incentive hunt, explicitly a heuristic, not proof of fraud. Books: Daniel Kahneman, *Thinking, Fast and Slow* (2011) — planning fallacy and optimism bias behind too-clean forecasts; Annie Duke, *Thinking in Bets* (2018) — decision quality versus outcome, and pre-committed reversal triggers; Nassim Nicholas Taleb, *Antifragile* (2012) — downside asymmetry, optionality and sizing commitments to survive the bad case. Practitioner: Gary Klein, "Performing a Project Premortem" (*Harvard Business Review*, 2007) — the prospective-hindsight procedure for the pre-mortem itself.

## Output format

```text
Verdict: proceed / proceed with protections / shrink to a test / kill
Commitment: what is being committed, cost if wrong, reversibility
Pre-mortem: the most credible failure stories, clustered by cause
Cases: downside | base | upside — drivers and loss or gain in each
Fraud and error hunt: incentives, missing controls, too-clean numbers
What breaks first: first failure under load, cascade, single points
Bear case: the sceptic's argument, steelmanned
Kill criteria and reversal triggers: metric | threshold | date | owner
Protections: cheapest set that bounds the downside, with their cost
Next: decision needed, from whom, and what evidence would flip it
```
