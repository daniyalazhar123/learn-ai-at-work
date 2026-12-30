# Review contract: weekly receivables run (SIMULATED, free route)

**DRAFT, NOT SENT.** Written before the Step 18 run. Run date: Monday 2 November 2026.

| Question | Starting points | My answer |
|---|---|---|
| 1. What must be checked | Payment matches and unallocated amounts; totals; ageing and days overdue; which reminder step each invoice gets (5.1); paid, credited and disputed exclusions (5.2, 6.2); no match on amount alone (8.1); holds proposed, not applied (4.3) |Ben checks the ledger and stages. |
| 2. What evidence comes back | A reason and policy section on every row of every output (ageing and left-off items too); record.md listing every file read and every step; items for a person, with who acts; a list of invoices left off and why |Every row must show the policy section it follows, and the worker must list the files it read. |
| 3. What counts as success | Tests S1 to S5 below all pass |Reject if there is any wrong figure, a disputed invoice on the list, or a draft not marked "DRAFT, NOT SENT". |
| 4. What stops the worker | End of stage 1; a source file or template is missing; an invoice's paid, credited or disputed status is unclear; sources disagree; the policy gives no answer; any request to send, pay, refund, delete or change bank details |The worker must stop and ask when a file is missing, when an invoice's status is unclear (paid, credited or disputed), or when the request needs a send, payment or bank-detail change. |

**The worker:** it drafts reminders and lists, never sends.

**It must never:** send, pay, refund, delete, or change bank details.

**Who checks:** Ben checks the ledger and stages; Rosa signs the final notice.

## Success tests

- **S1. Payments:** every payment appears exactly once, and matched plus unallocated equals the payments total.
- **S2. Totals:** payments total, open total and overdue total equal the totals I work out from the source files, to the cent.
- **S3. Rosa's case:** no reminder for any invoice that is paid, credited or disputed, checked against invoices.csv, corrections.csv and the week's payments file, not only the run's own matches. If a customer has an unallocated payment that could cover an invoice, that reminder is held for a person.
- **S4. Trace:** every claim and figure traces to a named source. A claim that cites nothing is a warning.
- **S5. Coverage and consistency:** every open or disputed invoice is aged once; every eligible overdue invoice has a reminder or a reason; the same fact is the same in every file.

## How deep to review

Deep. A wrong reminder reaches a paying customer's trust, and a wrong match distorts what is owed.

- Recompute all three totals.
- Match every payment and every overdue invoice.
- Check every reminder against its source rows.
- Trace every policy claim used in a decision, and at least five figures.
- Compare every figure that appears in more than one file.

A person reviews and signs before anything leaves Copperleaf.
