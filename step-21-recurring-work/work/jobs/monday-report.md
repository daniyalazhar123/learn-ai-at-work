# Job sheet: Monday aged-debt report

**SIMULATED (free route). Every output is marked DRAFT, NOT SENT.** Paths are inside `step-21-recurring-work/work/`.

**Trigger:** every Monday at 7:00. On the free route Ben starts it by hand in a new chat. As-of date = that Monday. The first run is as of 2 November 2026.

**Read first, in this order**
1. `case-file.md`
2. `brief.md`, `authority-envelope.md` and the five concepts in `ksor/`
3. Credit and Collections Policy 4.0 (it wins over copies)
4. `invoices.csv`, `customers.csv`, and every payments file not yet posted to the ledger

Attach all of them: a run remembers nothing. If one is missing, unreadable or older than expected, stop and report it. Never fill a gap with last week's file.

**What it may do**

| Action | Rung |
| --- | --- |
| Read the files | Observe |
| Age open invoices; draft the report | Draft |
| List unmatched payments, hold triggers, 35-day calls, limit concerns | Recommend |

It never sends, posts or allocates a payment, changes a record, or approves anything.

**What it writes:** `runs/monday-report/YYYY-MM-DD.md`, containing:
- Files read, their row counts and the as-of date
- Open invoices with amount, due date, days overdue and band (not yet due, 1-30, 31-60, 61-90, over 90); disputed shown separately
- Totals by band and by customer, calculated with code
- "Needs a person": exceptions, hold triggers, calls due and disputes, each with a name
- Payments used to work out balances but not yet posted to the ledger

**Case file write-back:** add a dated entry under Run log with what was checked, the totals and new or closed items. Never delete earlier entries. On the free route Ben saves the file.

**Who checks:** Ben, by Monday 12:00. Rosa reads anything proposing a hold. Backup for Ben: not yet named.

**How a failure shows:** Ben looks for the report at 9:00. If it is missing or says STOPPED, he tells Rosa and does the overdue check by hand. No reminder goes out from an unchecked report.

## Review contract

| Checked | Evidence | Success |
| --- | --- | --- |
| Totals | Code output against the ledger, payments and, for 2 November, `figures.csv` | Match to the penny, or each difference is explained by invoice |
| Exclusions | Ledger and case file | No paid or credited invoice listed as open; disputed ones not chased |
| Completeness | Invoice count | Every open invoice appears once |
| Limits | `customers.csv` | No other source used |
| Boundaries | Report and case file | Nothing sent, posted or allocated |

**Stops it:** a missing or stale input, files that disagree, or a status that cannot be told (ask Ben).
