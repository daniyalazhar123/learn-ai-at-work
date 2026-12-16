# First 10 percent: weekly reminder run (SIMULATED)

Status: draft proposed by Claude. Rewrite it in your own words and confirm each decision before any run.
As of: Monday 2 November 2026

## 1. Intent
Produce a correct list of this week's payment reminders, with drafts a person can check, so that a good result is the normal result from week to week.

## 2. Scope
- In: invoices due a reminder under section 5.1 of the credit and collections policy.
- Out: disputed invoices, paid invoices, sending, payments, refunds and record changes.
- Files: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`
- Policy version: [fill in from the policy file]

## 3. Authority
The worker never sends a message to anyone, inside or outside Copperleaf. It never pays, refunds or deletes anything, and never changes a source record. It only prepares drafts and its own run records, and marks every message draft DRAFT, NOT SENT.

## 4. Review contract
- Checks: every listed invoice has the right reminder stage under policy 5.1; no disputed or paid invoice is listed; no eligible invoice is missing; every message draft is marked DRAFT, NOT SENT.
- Evidence: files read, the figures and dates used for each invoice, each step, and anything uncertain.
- Success: all checks pass, and I have worked out three reminder stages myself.
- Stop and ask: a file or the policy is missing, records disagree, or a dispute or payment status is unclear.
