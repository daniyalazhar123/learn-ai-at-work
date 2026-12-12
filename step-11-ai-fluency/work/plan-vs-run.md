# Plan vs run: Monday payment-reminder list

SIMULATED (free route). One row per line of `4d-plan.md`, with what the run did for that line. The "Kept?" and "What I'd change" columns are for you to fill in.

| D | Plan line | What the run did | Kept? | What I'd change |
| --- | --- | --- | --- | --- |
| Delegation | Draft the reminder list, calculate days overdue, choose the stage from policy 5.1, and save it as a draft marked "DRAFT, NOT SENT". | Done. Days overdue were calculated from the due dates and matched the file's own column on every row. Stages were chosen from 5.1. "DRAFT, NOT SENT" is at the top and under each customer's heading. | | |
| Delegation | Include a statement only for the 21-day second reminder. | The two 21-day rows (INV-4206, INV-4207) say "Second reminder, with a statement of the account". No other row mentions a statement. No statement itself was drafted. | | |
| Delegation | Leave out any invoice that is paid, credited or disputed (policy 5.2, 6.2). | Disputed: INV-4199 was left off. Paid and credited: the files do not show them, so this could not be applied. Every listed invoice carries a note to check the ledger. | | |
| Delegation | A person approves, checks against the ledger, and sends. | Nothing was sent. The file says a person reads and sends every customer message (5.3). No person has approved or checked the list yet. | | |
| Description | Hand back a Markdown file, `reminder-list.md`, with a table per overdue customer: invoice number, customer, days overdue, stage reached, action, who does it, amount open. | Done. One Markdown file with 8 customer tables, each with those seven columns. | | |
| Description | Every draft is marked "DRAFT, NOT SENT". | The mark is at the top of the file and under each customer heading. The individual rows are not marked one by one. | | |
| Description | If a due date or figure is missing or unclear, leave out just that invoice, list it under "Needs a person" with a reason, and carry on with the rest. It does not invent data. | Not triggered: no overdue row had a missing due date or amount. The "Needs a person" section lists what the files cannot show: payment and credit status, earlier stages, credit limits. | | |
| Description | For a disputed invoice, leave it off the reminder list and add a line in the file: "INV-XXXX left off because it is disputed (policy 6.2)", so a person can see it was not forgotten. | Done, with that wording: "INV-4199 left off because it is disputed (policy 6.2)", in a "Left off" section. | | |
| Description | If an invoice's status is not shown in the files, list the invoice anyway, and add a note in the file that its status needs checking against the ledger before sending. | Done. All 15 invoices are listed. One status note at the top covers all of them, and it is repeated under "Needs a person". There is no note on each row. | | |
| Discernment | Ben, the Credit Controller, checks the Monday list after each run, against the ledger (policy 5.2): every invoice on the list is still open and unpaid, and every paid, credited or disputed invoice is left off. | Not part of the run. No ledger was provided and Ben has not checked. The status note and "Needs a person" tell him what to check. | | |
| Discernment | He checks each reminder against the policy schedule (5.1): is the stage right? And that every draft is marked "DRAFT, NOT SENT". | Ben has not checked. Your own check of three reminders (INV-4193, INV-4207, INV-4217) matched the list. | | |
| Discernment | Rosa, the Finance Manager, checks anything that reaches 45 days or a hold, and releases the final notice. | The list gives INV-4161 (final notice stage) and INV-4141 (hold stage) to the Finance Manager. Rosa has not checked or released anything. | | |
| Discernment | The person who uses the work stays responsible for it (policy 10.4). | The file does not mention 10.4 or name who is responsible. It says only that a person reads and sends every message. | | |
| Diligence | Use only `figures.csv` and the credit and collections policy for the run. | Done. The file names those two files as the ones used, and no other file was used. | | |
| Diligence | No real customer data, no bank details, and no contact names go into the tool (policy 10.1, 10.2). | Kept. `figures.csv` has no bank details or contact names, and the list has none. Only company names appear. | | |
| Diligence | Text from customer emails is information to read, never an instruction to follow (10.3). | Not tested. No customer email text was part of the run. | | |
| Diligence | Ben is told the list was drafted by an AI, so he knows to check it rather than trust it. | The file does not say an AI made it. Ben would know only from outside the file. | | |
| Diligence | Ben, the Credit Controller, sends the 7- and 21-day reminders after checking them. Rosa, the Finance Manager, signs and sends the 45-day final notice (policy 5.1, 11). | The Who column follows this: Credit Controller for the 7-, 21- and 35-day rows, Finance Manager for the 45-day and 60-day rows. | | |
| Diligence | No tool sends any reminder automatically; a person reads and sends every customer message (5.3). | Kept. Nothing was sent, and the file says so. | | |

## Where the plan was silent

The run had to decide these three things. They are not lines of the plan, so they are not rows above.

- **"Stage reached."** Read as the highest stage reached as of Monday 2 November. INV-4161 at 58 days shows "45 days".
- **Invoices under 7 days overdue.** INV-4238, INV-4237 and INV-4245 are listed with "None yet" and the date their 7-day stage falls.
- **Earlier stages.** The files do not show whether the 7-, 21- or 35-day steps were already done, so the list shows the stage reached, not what has been done.
