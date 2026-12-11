# Brief: overnight statement pack for Copperleaf

## Outcome
For every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, produce:
1. A statement of the customer's account.
2. Where section 5.1 of the credit and collections policy calls for one, a draft reminder for the highest stage the customer has reached.

Rosa will check and sign these in the morning. Nothing is sent.

## Files to use (and no others)
- `step-02-three-deliverables/work/claude/figures.csv`: open invoices and days overdue.
- `copperleaf/customers.csv`: customer names and contacts.
- `copperleaf/policies/credit-and-collections-policy.md`: the reminder schedule and rules. Read sections 4, 5, 6, 10 and 11, and Appendix B for the statement layout.

## Rules to follow
- **Which customers:** every customer with at least one invoice past its due date on 2 November 2026.
- **Reminder stage:** follow policy 5.1 for the highest stage the customer has reached. In each letter, say which stage and which policy section it follows.
- **Disputed invoices:** leave them out of reminders (6.2), but show them on the statement marked "in dispute".
- **45-day final notice:** signed by the Finance Manager (5.1, 11).
- **Hold at 60 days:** proposed by the Credit Controller and approved by the Finance Manager (4.3). Write a hold only as a proposal, never as decided.
- **Contact names:** leave them out (policy 10.2). Address each letter to the customer's accounts team.
- **Amounts:** take every amount and every days-overdue figure from the files. Do not estimate, round or recalculate by guesswork. If a figure is missing or two sources disagree, do not choose one: put it under "Needs a person".

## Format
- One Markdown file per customer in `step-05-overnight-client-job/work/statement-pack/`, named `<customer_id>-<short-name>.md`.
  - Statement first: open invoices, payments, credits and the balance, laid out as in policy Appendix B.
  - Draft reminder (if any) below it, marked **DRAFT, NOT SENT**.
- Plus `step-05-overnight-client-job/work/statement-pack/index.md`:
  - A table of every customer in the pack, with the balance, the stage and the file name.
  - A section headed "Needs a person" for anything that does not fit the policy.
- When you finish, add to the end of `index.md`: the time you finished, the files you read, and anything you were not sure of.

## Constraints
- Draft only. Send nothing and contact nobody.
- If something does not fit the policy, write it under "Needs a person" in `index.md` instead of guessing.
- Change no file outside `step-05-overnight-client-job/work/statement-pack/`.