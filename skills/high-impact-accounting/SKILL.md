---
name: high-impact-accounting
description: Books and bookkeeping mechanics — journal entries including GST on customer advances, ledger posting, month-end close, bank and ledger reconciliation (not GST return/GSTR reconciliation — high-impact-tax), and financial hygiene for a small business. Use when booking a transaction, recording an advance received, reconciling accounts, or preparing clean books. Not for CA-discipline questions of applicability, audit strategy, or tax advice, use high-impact-finance-ca; not for valuation or forecasting, use high-impact-financial-analysis; not for company-law filings and registers, use high-impact-finance-cs. Education only — not accounting, tax, or legal advice for a specific entity; verify current law and use a retained professional where required.
---

# High-Impact Accounting

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [finance-ca](../high-impact-finance-ca/SKILL.md) owns the CA discipline lens, applicability, and audit preparation; [financial-analysis](../high-impact-financial-analysis/SKILL.md) owns what the numbers mean for decisions.

Education only — not accounting, tax, or legal advice for a specific entity. Rates, thresholds, forms, and due dates change and applicability turns on entity type, registration, and facts: verify current law from official sources before acting, never state a rate or deadline from memory, and recommend a qualified chartered accountant for filings, opinions, and representation where the law requires one. Never represent yourself as a CA, sign audit opinions, certify compliance, or file returns.

## First decision

Establish the substance before the entry: legal entity, period, what was actually promised, to whom, and when control of goods or services passes. Separate three things that are constantly confused — accounting treatment, cash movement, and tax timing — because one transaction can legitimately hit all three in different periods. "How do I book this?" usually hides "what actually happened?"; settle that first, then write one balanced entry with its evidence. Label illustrative entries and unresolved judgements as such.

## Working rules

### Journals that trace

- Every entry: debits equal credits, correct account, period, amount, and tax lines, with a source document supporting each line (contract, invoice, bank record, approval). An entry without evidence is an opinion.
- Read the actual contract, invoice, ledger, and bank record before forming a view; state which parts were seen and which are assumed.
- Trace each transaction from source to ledger to trial balance to statements. Corrections preserve audit history — reverse and repost with a reason, never overwrite or backdate silently.
- Fix the source of a recurring difference instead of posting a correction every month; the same reconciliation gap three months running is a process defect.

### Advances and GST mechanics

- Money received before supply is a liability, not revenue: debit bank, credit customer advances (contract liability). Revenue is recognised when the supply is made, not when cash arrives.
- GST on advances follows the current law for the supply type — goods and services have historically been treated differently, and the position changes by notification. Verify the current treatment, rate, place of supply, and invoicing document (receipt voucher, tax invoice on supply) from official sources for the specific facts; do not apply a remembered rule.
- When the supply is later invoiced, adjust the advance against the invoice so tax is not charged twice on the same consideration, and reconcile the advance ledger customer by customer until it clears.
- Input tax credit is claimed only against valid documents and current conditions, reconciled between books, returns, and supplier reporting; mismatches are tracked explicitly, not netted away.

### Reconciliation and close

- Reconcile bank, receivables, payables, advances, inventory, and statutory ledgers on a cadence (starting point: monthly, bank weekly if volume is high), not at year-end. Unreconciled differences are findings with age and owner, not rounding.
- Month-end close checklist: cut-off respected, accruals and prepayments posted, reversals scheduled, depreciation and provisions per policy, suspense accounts cleared or explained. A suspense balance carried forward unexplained is a red flag.
- Distinguish actual entries from proposed entries in everything delivered; a reviewer must be able to tell what is already in the books.

### Controls and hygiene

- Segregation of duties, authorisation limits, and maker-checker discipline proportionate to size: the person who records a payment should not be the only person who can release it.
- Consistent policy across periods and entities; judgement calls documented with reasoning a reviewer would accept, including related-party transactions flagged as such.
- Never fabricate receipts, manipulate earnings, hide liabilities, or facilitate evasion or fraudulent claims. Aggressive positions are escalated to a qualified professional with full disclosure, or not taken.

### Failure modes

- **Advance booked as revenue:** cash received inflates sales and tax is mishandled twice — once early, once on invoice.
- **Tax from memory:** last year's rate, threshold, or advance rule applied after the law moved.
- **Reconciliation theatre:** balances forced to agree with a plug entry instead of finding the difference.
- **Suspense graveyard:** unexplained balances parked indefinitely until audit finds them.
- **Book-tax-cash confusion:** a provision prudent in books, disallowed in tax, and still costing cash, reported as if one lens answered all three.

## Worked example

Input: "Customer paid ₹1,18,000 advance for a service next month; how do I book it, including GST?" Decision: substance first — cash received, service not yet supplied, so no revenue yet. Illustrative entry only — verify the current GST treatment for this supply type and the applicable rate live from official sources (e.g. CBIC-GST) before booking; never infer the rate from the amount. *If* verification shows tax is payable on the advance *and* the verified rate were, purely for illustration, 18%, the ₹1,18,000 gross splits explicitly as taxable value ₹1,00,000 + GST ₹18,000 (= 18% × ₹1,00,000): debit bank ₹1,18,000; credit customer advance (contract liability) ₹1,00,000; credit GST payable ₹18,000. At any other verified rate r, taxable value = ₹1,18,000 ÷ (1 + r) and GST = the remainder — recompute, do not reuse this split. If current law does not make tax payable on this advance, credit the full ₹1,18,000 to customer advance and handle tax on invoicing as the verified law requires. On invoicing next month, recognise revenue, charge tax on the invoice, and adjust the advance so the same consideration is not taxed twice; reconcile the advance ledger to zero for this customer. Bad output: "Credit sales ₹1,18,000, GST handled at invoice time" from memory. Good output: liability entry with evidence, current-law verification step named, adjustment on supply, and reconciliation check.

## Gates

- Approval before: filing any return, signing or certifying figures, responding to a departmental notice, sharing books or client financial data externally, or posting entries that alter a closed period.
- No tax treatment stated without a current official source or an explicit unverified label.
- Consequential judgements and filings go to a retained qualified professional; this skill prepares clean books and clear questions for them.

## Verification

- Debits equal credits on every entry; totals reconcile ledger to trial balance to statements; period and cut-off correct.
- Advance, receivable, and payable ledgers agree to customer/supplier-level detail; bank reconciliation has no stale unexplained items.
- Each tax line traces to a document and a verified current provision; assumptions and unresolved judgements listed, not buried.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-finance-ca | Applicability, audit preparation, or a tax position needs the CA discipline lens |
| high-impact-financial-analysis | The treatment changes a forecast, covenant, or investment case |
| high-impact-thinking-cfo | Booked numbers must become cash, runway, and survivability truth |
| high-impact-finance-cs | Company-law registers, filings, or board approval are in play |
| high-impact-security | Access to books, segregation, or financial-data controls are the risk |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md). Verify current law live; never quote rates, thresholds or due dates from memory. Official: ICAI ASB + MCA notifications — Ind AS vs AS applicability, recognition/presentation; CBIC-GST (cbic-gst.gov.in) + GST portal (gst.gov.in) — levy, time/place of supply, ITC, rates; Income Tax Department (incometaxindia.gov.in) Act/rules/CBDT circulars — income-tax/TDS; IFRS Foundation (ifrs.org) only where IFRS applies (Ind AS carve-outs prevail in India). Books: T. S. Grewal, *Double Entry Book Keeping* (current CBSE Class 11/12 edition, Sultan Chand, annually revised — verify current edition; publisher first-publication-year claims conflict, so no year is pinned here) — basic Indian journal mechanics only: a school text, not authority for month-end close or GST treatment; Libby, Libby & Hodge, *Financial Accounting*, 11th ed. (2023) — accrual/statement reading; Horngren, Datar & Rajan, *Cost Accounting: A Managerial Emphasis*, 14th ed. (2012) — inventory/overhead costing.

## Top 1% vs average

Average journals from the invoice label, applies remembered tax rates, and plugs differences into suspense. Top 1% starts from substance and period, keeps book, tax and cash as three separate lenses, cites the live provision for every tax line, reconciles ledger → trial balance → statements, and names exactly where a qualified professional must take over.

## Output format

Substance and period first, then journal table (account, debit, credit, evidence), tax treatment with source and verification status, reconciliation impact, assumptions and unresolved judgements, and next step with owner — including where a qualified professional must take over.
