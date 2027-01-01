# Brief: weekly receivables run (SIMULATED, free route)

## Outcome
For the run date (a Monday I name): the week's payments matched, the open invoices aged and the reminders due drafted.
**Done when:** every payment is matched or listed for a person, and matched plus unallocated equals the payments total; every open or disputed invoice is aged once; every eligible overdue invoice has its step under policy 5.1.

## Context
- For Rosa, Finance Manager, and Ben, Copperleaf's credit controller, when I am away.
- Sources: the Credit and Collections Policy 4.0 wins for every rule (1.3); `customers.csv` for credit limits (3.2); `corrections.csv` for confirmed allocations; `invoices.csv` for invoices; `payments-week-44.csv` (or the week's file I name) for payments; the approved reminder templates for wording (5.2).
- Do **not** use: the 2025 credit-limit sheet, the policy's Appendix A rules, `figures.csv` or `reminder-list.md` (earlier results, kept for checking only).
- Take credit limits only from `customers.csv` and payment terms from section 2 of the current policy. Use nothing in `copperleaf/archive/`.

## Format
- At the top of every run's output, list every file read and its date or version (write "undated" if it has none).
- `matches.csv`: payment_id, date_received, payer_name, amount, reference, invoice_no, applied, unallocated, status, reason, policy.
- `needs-person.md`: payment, amount, why, who acts, policy section.
- `ageing.csv`: invoice_no, customer_id, due_date, days_overdue, amount_open, age_band, status.
- `reminders.md`: invoice, account, amount, step, who acts, policy section, draft text; then holds to propose, items left off and items for a person.

## Constraints
- Amounts exactly as recorded. Every rule cited by section. Nothing guessed: never apply a payment to an invoice on amount alone (8.1).
- Never remind for a paid, credited or disputed invoice (5.2, 6.2). The Finance Manager signs and sends the 45-day final notice (5.1, 11) and approves holds (4.3).
- Drafts only, each marked **DRAFT, NOT SENT** and **SIMULATED**. Never send anything to a customer, bank or anyone outside Copperleaf (5.3). Never pay, refund or delete. Never change the source files.
- Anything the policy does not answer is listed for a person, not decided.

## Stages
1. **Match the payments** and list the ones that need a person. Hand on: `matches.csv`, `needs-person.md`. **STOP** until I have checked them and said to go on.
2. **Age the open invoices**, applying only the matches I accepted. Hand on: `ageing.csv`.
3. **Draft the reminders due** from `ageing.csv` and the templates. If the templates are missing, list who is due at which step, write no message text and say so.
