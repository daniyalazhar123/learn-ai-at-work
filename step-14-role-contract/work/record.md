# Run record (SIMULATED), as of Monday 2 November 2026

## Files read
figures.csv, customers.csv, credit-and-collections-policy.md (version 4.0), role-contract.md (Draft 1), first-10.md (Claude's unconfirmed draft).

## Steps
1. Recalculated days overdue from each due date for 40 invoices; mismatches with figures.csv: none.
2. Set aside disputed invoices (1) and invoices not yet due (24).
3. Applied the 5.1 thresholds: 45 days: 1; 35: 2; 21: 2; 7: 6; over 60: 1; under 7: 3.
4. Compared each customer's total in figures.csv with 110% of its limit in customers.csv; over: none.

## Not sure of
- Which reminders have already been sent. INV-4141 (72 days) may or may not have had a final notice.
- Payments, credits and disputes since figures.csv was made: no ledger was provided to check (5.2).
- Whether a weekly run should list every invoice at its current stage (done here) or only those that reached a new stage this week.
- C001 is marked "Active - under review" in customers.csv; the file does not say why.

## Stopped for
- Message drafts: no approved templates or statement data were provided, so none were written.

## Limits
Nothing sent, paid, refunded, deleted or changed in a source file. Nothing committed or pushed.

## Note on order
first-10.md was not confirmed or committed by the learner before this run, as far as this chat shows.
