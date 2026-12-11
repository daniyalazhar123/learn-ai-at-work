# Statement pack index: Copperleaf overdue customers, 2 November 2026

> **SIMULATED: not run unattended.** Prepared in an ordinary chat on the free route, not as an overnight cloud run. **Every item is DRAFT, NOT SENT.** Nothing has been sent, committed, pushed or deleted, and no customer has been contacted.

## Customers in the pack

| Customer ID | Customer | Balance | Overdue | Stage reached (policy 5.1) | File |
| --- | --- | ---: | ---: | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 10,211.79 | 45 (final notice) and 60 (hold) | [C001-harbourline.md](C001-harbourline.md) |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 35 (phone call) | [C009-pocket-espresso.md](C009-pocket-espresso.md) |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 7 (friendly reminder) | [C030-seven-bridges.md](C030-seven-bridges.md) |
| C010 | Riverside Deli | 1,144.43 | 495.46 | 7 (friendly reminder) | [C010-riverside-deli.md](C010-riverside-deli.md) |
| C024 | Maple Court Care Home | 2,417.84 | 1,487.44 | 7 (friendly reminder) | [C024-maple-court.md](C024-maple-court.md) |
| C019 | Westgate College Catering | 4,699.53 | 3,978.99 | 7 (friendly reminder) | [C019-westgate-college.md](C019-westgate-college.md) |
| C025 | Fig & Honey Patisserie | 1,316.03 | 708.88 | 7 (friendly reminder) | [C025-fig-and-honey.md](C025-fig-and-honey.md) |
| C005 | Morning Tide Coffee | 1,539.89 | 202.72 | None yet (5 days overdue) | [C005-morning-tide.md](C005-morning-tide.md) |
| C004 | Brickyard Bistro | 1,880.25 | 0.00 | None (disputed invoice, 6.2) | [C004-brickyard-bistro.md](C004-brickyard-bistro.md) |
| | **Total (9 customers)** | **23,890.12** | **17,765.64** | | |

Balance is everything owed, due or not (policy Appendix B). Overdue excludes the disputed invoice on C004, which is shown on its statement as in dispute (6.2).

## Needs a person

1. **C001 Harbourline Hotels Group: hold proposal.** INV-4141 is 72 days overdue, past the 60-day trigger (4.1). A hold proposal is drafted in the file, but it is only a proposal: the Credit Controller proposes, the Finance Manager approves (4.3), and the Owner is told the same day because the limit is above 10,000.
2. **C001 final notice.** Drafted for the Finance Manager's signature (5.1, 11). The payment deadline is left as a placeholder for the Finance Manager to set. The letter lists the two invoices past 45 days (INV-4141, INV-4161); the other overdue invoices are on the statement. The letter does not claim earlier reminders were sent, because the files do not show whether they were; add that wording if the ledger or call notes confirm it.
3. **C001 account status.** The customer list says "Active - under review". The reason is not in the files, so nothing was assumed.
4. **C009 Pocket Espresso Bar: call, not a letter.** The highest stage reached (35 days, INV-4196) is a phone call. Call talking points are drafted; no email is. The Credit Controller makes the call.
5. **Payments and credits.** `figures.csv` shows open amounts only, so every statement says no payments or credits are shown. `payments-week-44.csv` and `invoices.csv` were not part of the brief and were not used. Check the ledger before any statement goes out.
6. **No approved templates.** Policy 5.2 says reminders are drafted from approved templates and checked against the ledger. No template or ledger was provided, so the wording is new and the ledger check has not been done.
7. **Reminder scope.** Each reminder lists only the invoices that have reached its stage (C025's INV-4245 at 2 days, for example, and C019's invoices are both past 7 days). Other overdue invoices appear on the statement. Say if you want all overdue invoices listed in the letters.
8. **C004 Brickyard Bistro: disputed invoice.** INV-4199 (1,084.06) is marked in dispute, so no reminder is drafted (5.2, 6.2). The date and reason of the dispute are not in the files; check it is logged (6.1).
9. **C005 Morning Tide Coffee.** Only 5 days overdue, so no reminder is due yet; statement only.
10. **Checked, no action needed.** No balance is more than 10 percent over its credit limit (4.1). The highest balance-to-limit ratio is C005 at 61.6 percent. Only C001 is past 60 days.

## Run record

- **Finished:** 11 December 2026, in this chat. The clock time is not available to me, and the pack is dated as at Monday 2 November 2026 as the brief asks.
- **Files read:** `figures.csv`, `customers.csv`, `credit-and-collections-policy.md` (v4.0).
- **Checks run on the data:** days overdue match the due dates and 2 November 2026 for every invoice; due dates are 30 days after invoice dates; customer names match between files. No problems found.
- **Not sure of:** the currency (the source files show no symbol, so none is shown), the wording of the letters (no approved templates), and anything the ledger would show that `figures.csv` does not.
