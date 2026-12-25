# Brief: weekly payment reminder list (SIMULATED, free route)

## Outcome
A list for the run date (the Monday I name) showing which reminder step under policy 5.1 each overdue invoice has reached. It is a list only: no customer messages are written.

**Done when:** every row of `figures.csv` appears exactly once, in a stage, the hold section or "Left off"; section totals add up to the file's total open amount; and each stage and exclusion cites its policy section.

## Context
- For Ben, Copperleaf's credit controller, who runs this when I am on leave. Rosa, Finance Manager, decides final notices and holds.
- Use only two files: `figures.csv` (invoices, open amounts, due dates, disputes) and the Credit and Collections Policy 4.0 (every rule; it wins over older documents, 1.3).
- Do not use the old rules in the policy's Appendix A, the 2025 credit-limit sheet, earlier reminder lists or any other file.
- Days overdue = run date minus due date. If this differs from `days_overdue` for any overdue invoice, the file is for another date: stop and tell Ben.

## Format
One file, `reminder-list-YYYY-MM-DD.md`, in the folder the run request names (otherwise `work/runs/`).
- Sections: 45 days and over (final notice), 35 (phone call), 21 (second reminder with statement), 7 (friendly reminder), hold to propose, left off (disputed, under 7 days, not yet due, nothing open).
- Columns: invoice, account, customer, due date, days overdue, open amount, who acts, policy section, reached this week (yes/no: did it reach this step in the last seven days?).
- Each section has a count and a total. End with "For a person to check".

## Constraints
**Content**
- Amounts exactly as recorded. Nothing guessed. Use the highest step reached.
- Leave off disputed, paid and credited invoices (5.2, 6.2).
- An invoice more than 60 days overdue goes under "hold to propose" (4.1), not under a reminder stage. The Credit Controller proposes and the Finance Manager approves (4.3).
- A final notice is signed and sent by the Finance Manager (5.1, 11).

**Autonomy**
- Draft only. Mark the file **DRAFT, NOT SENT** and **SIMULATED**.
- Never send any message to a customer, bank or anyone outside Copperleaf (5.3). Never pay, refund or delete anything.
- If the policy does not answer, or a status is unclear, do not decide: list it under "For a person to check".

**Always listed for a person**
- Check each invoice against the ledger before any reminder is sent (5.2): these two files may not show recent payments or credits, or what was already sent.
- The over-limit hold trigger (4.1) is not checked, because credit limits are valid only from `customers.csv` (3.2), which this run does not use. For the same reason, check whether the Owner must be told of a hold (4.3).
- Whether an invoice in "hold to propose" also needs a final notice.
- Any invoice exactly 60 days overdue: 5.1 says hold at 60 days, 4.1 says more than 60.
