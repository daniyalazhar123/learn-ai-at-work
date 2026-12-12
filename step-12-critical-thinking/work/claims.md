> **SIMULATED. Prepared in chat, not by a saved worker run. DRAFT, NOT SENT.**
> The Checked? column is left empty for you to fill in yourself.

# Claims in the first draft on Harbourline (C001)

| # | Claim | Type | Evidence | Checked? |
| --- | --- | --- | --- | --- |
| 1 | Harbourline (C001) should be put on hold now. | Inference | Follows from claims 8 to 10 and policy 4.1 | |
| 2 | A hold means no new orders are delivered on credit. | Fact from a file | Policy 4.2 | |
| 3 | A hold does not necessarily mean no deliveries at all. | Assumption | Policy 4.2 says "on credit" only. The files say nothing about prepaid deliveries to a customer on hold. | |
| 4 | Harbourline has five open invoices totalling 10,211.79. | Fact from a file | `figures.csv`, C001 rows: INV-4141, INV-4161, INV-4193, INV-4207, INV-4238 | |
| 5 | All five invoices are overdue. | Fact from a file | `figures.csv`, `days_overdue` column, C001 rows | |
| 6 | The ledger is as of 2 November 2026. | Assumption | The step README says so, but the file has no date. Taken as complete and current. | |
| 7 | INV-4141 was due on 22 August 2026. | Fact from a file | `figures.csv`, INV-4141 row, `due_date` | |
| 8 | INV-4141 is 72 days overdue. | Fact from a file | `figures.csv`, INV-4141 row, `days_overdue`, and the date count from 22 Aug to 2 Nov | |
| 9 | Policy 4.1 triggers a hold when any invoice is more than 60 days overdue. | Fact from a file | Policy 4.1, first bullet | |
| 10 | The balance is under the 25,000 limit, so the limit trigger does not apply. | Fact from a file | `customers.csv`, C001 `credit_limit`, and policy 4.1 second bullet ("10 percent over") | |
| 11 | The account status is "Active - under review". | Fact from a file | `customers.csv`, C001 `account_status` | |
| 12 | The hold has not yet been applied. | Inference | Drawn from the status label in claim 11. No file says whether a hold was proposed or approved. | |
| 13 | The limit is above 10,000, so Amira is told the same day. | Fact from a file | Policy 4.3 last sentence, and the section 11 table | |
| 14 | The Credit Controller proposes the hold and Rosa approves it. | Fact from a file | Policy 4.3 and the section 11 table | |
| 15 | Only Rosa may lift a hold, and only when the cause is cleared or a written payment plan is agreed. | Fact from a file | Policy 4.4 | |
| 16 | Harbourline says the delay is due to a new finance system. | Assumption | Email of 29 Oct, paragraph 1. This is Harbourline's statement and nothing in the files confirms it. | |
| 17 | Harbourline expects to pay by the end of November, or to agree a two-part plan, half in November and half in December. | Assumption | Email of 29 Oct, paragraph 2. This is a stated intention, not a payment. | |
| 18 | The email is an offer, not an agreed plan. | Inference | The email proposes a plan, and policy 4.4 requires one to be "agreed". There is no reply from Copperleaf in the files. | |
| 19 | The email does not lift the hold. | Inference | Follows from claims 15 and 18 | |
| 20 | A person, not a tool, sends any reply to Harbourline. | Fact from a file | Policy 5.3 and 1.2 | |
| 21 | No account other than Harbourline is more than 60 days overdue. | Fact from a file | `figures.csv`: the only invoice over 60 days is INV-4141 (C001) | |
| 22 | Station Square Kiosks' older invoice INV-4118 was cleared by payment PAY-9016 on 29 October (511.09), so Station Square has no hold trigger. | Fact from a file | `payments-week-44.csv`, PAY-9016; INV-4118 is absent from `figures.csv`. Its days overdue before payment are not in the files. | |
