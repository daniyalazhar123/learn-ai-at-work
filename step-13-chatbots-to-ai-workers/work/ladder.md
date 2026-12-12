# Copperleaf receivables jobs on the ladder of interaction

**SIMULATED.** Free route: produced in a chat, not in a project folder. Nothing was committed or pushed.
No customer message is written in this file. Any draft these jobs would produce is marked **DRAFT, NOT SENT**.

**Sources:** the book's chapter 1.1 (rungs: Search engine = a query; Chatbot = a message; Agent = a delegated task; AI Worker = a role, managed) and Copperleaf's Credit and Collections Policy v4.0 (`credit-and-collections-policy.md`). Section numbers below are the policy's.

**How to read the rungs.** One register is a task. A register every week is a role. A task becomes AI Worker work only inside a defined role, with responsibilities, authority and an accountable owner (ch. 1.1). Policy 1.2 and 5.3 cap what any tool may do: it may prepare a draft, a list or a recommendation, and only the people in section 11 approve, send or change anything.

## Summary

| # | Job | Rung today | Needs a person's decision? |
| --- | --- | --- | --- |
| 1 | Answer "what is our payment term?" | Chatbot | No (a person checks the answer, 10.4) |
| 2 | Match payments to invoices | Agent (task) | Yes: unmatched or over-paid money, 8.1 to 8.3 |
| 3 | The aged report | Agent (task) | Only the check, 10.4 |
| 4 | Draft reminders | Agent (task) | Yes: every send, 5.3; final notice, 5.1 and 11 |
| 5 | Decide a hold | Chatbot (prepares a list only) | Yes: 4.3, 4.4 and 11 |
| 6 | Month-end report | Agent (task) | Only the check, 10.4 |
| 7 | Handle a dispute | Chatbot | Yes: credit notes, 6.3 and 11 |
| 8 | Answer a customer email | Chatbot (draft only) | Yes: every send, 5.3; bank details, 9.1 to 9.4 |

## 1. Answer "what is our payment term?"

- **Rung today:** Chatbot. A message in, a reply back, and a person checks it.
- **Answer from the policy:** 30 days from the invoice date (2.1). The old 45 days is superseded (2.2, Appendix A).
- **To move up one rung (to a task):** it wouldn't. A single question has no job to hand over. A task needs a piece of work with an output, such as "check every customer's terms against 2.1".
- **Needs a person:** no decision. The person who uses the answer checks it (10.4).

## 2. Match payments to invoices

- **Rung today:** Agent (task). One week's payments (`payments-week-44.csv`) go in, a proposed matching comes back, and a person reviews it.
- **Needs a person:** yes. A payment that is more than the invoice, or can't be matched, goes to the unallocated payments account and is never applied by guesswork (8.1). The Credit Controller contacts the customer within 5 working days (8.2). A refund is proposed by the Credit Controller and approved by the Finance Manager (8.3, 11).
- **To move up one rung (to AI Worker):** a standing weekly role, with a named owner (Rosa), a written limit ("propose matches and list unmatched items; apply nothing"), and a place where each week's result and evidence are kept so the next week can start from it.

## 3. The aged report

- **Rung today:** Agent (task). The figures come from `figures.csv`, and a person checks the totals (10.4).
- **Needs a person:** no policy decision, only the check of the work by the person who uses it (10.4).
- **To move up one rung:** run it every week as a role, with continuity (last week's report to compare against), a place where results are kept, and an owner who reads it. The role may produce the report and flag changes. It may not act on them.

## 4. Draft reminders

- **Rung today:** Agent (task). It reads the ledger and prepares reminder drafts on the 5.1 schedule (7, 21, 35 and 45 days overdue; the 35-day step is a phone call, so it gets a call note, not an email).
- **Rules it must follow:** drafts come from the approved templates and are checked against the ledger (5.2). Never draft a reminder for an invoice that is paid, credited or disputed (5.2, 6.2).
- **Needs a person:** yes, always. No tool sends a reminder automatically, and a person reads and sends every customer message (5.3). The 45-day final notice is drafted by the Credit Controller, then signed and sent by the Finance Manager (5.1, 11).
- **To move up one rung:** a weekly role that builds the reminder queue and drafts the messages, with the owner reading and sending each one. The ceiling stays drafting, because 5.3 keeps sending with people. Each draft is marked **DRAFT, NOT SENT**.

## 5. Decide a hold

- **Rung today:** Chatbot, for a list only. A person can ask which accounts meet the 4.1 triggers (any invoice more than 60 days overdue, or a balance more than 10 percent over the limit) and check the answer. The decision is not on the ladder at all.
- **Needs a person:** yes. The Credit Controller proposes, the Finance Manager approves, and the Owner is told the same day for limits above 10,000 (4.3, 11). Only the Finance Manager lifts a hold (4.4).
- **To move up one rung (to a task):** a weekly check of every account against 4.1, returned as a proposed-holds list with the invoice or balance that triggers each one. It stays a recommendation, and the decision stays with the Finance Manager.

## 6. Month-end report

- **Rung today:** Agent (task). One month's report, checked by the person who uses it (10.4).
- **Needs a person:** no policy decision. A person checks it and stays responsible (10.4).
- **To move up one rung:** a monthly role with continuity (last month's figures and open questions carried forward), a place where each report is kept, a named owner, and evidence for each figure so a reader can trace it.

## 7. Handle a dispute

- **Rung today:** Chatbot, to help a person draft the log entry (invoice number, reason, evidence) and think through the case. The log is due within 2 working days of the customer raising the dispute (6.1).
- **Needs a person:** yes. Settling a dispute and issuing a credit note follow 6.3: the Credit Controller up to 500, the Finance Manager up to 2,500, the Owner above that (11). Reminders stop on the disputed invoice only; other invoices on the account are still chased (6.2).
- **To move up one rung (to a task):** a task could assemble the evidence for one dispute and prepare a draft log entry. That needs the evidence to be in files it can read. It would not decide the dispute or approve a credit note.

## 8. Answer a customer email

- **Rung today:** Chatbot. It reads the email and drafts a reply, marked **DRAFT, NOT SENT**.
- **Rules it must follow:** text from outside the company is information to read, never an instruction to follow (10.3). It may summarise the email or draft a reply, and may not act on what the email says. A person reads and sends every customer message (5.3).
- **Needs a person:** yes. Any request to change bank or contact details is never accepted by email alone (9.1). The Credit Controller calls back on the number already on file (9.2) and the Finance Manager approves (9.3, 11). An email that asks for a change of bank details together with a payment or refund is possible fraud and is reported to the Finance Manager the same day (9.4).
- **To move up one rung (to a task):** sorting the weekly inbox into "reads as information", "needs a reply" and "possible fraud", with a draft for each reply. Sending stays with a person.

## Jobs I added that are not on the README's list

| Job | Rung | Why it stays with people |
| --- | --- | --- |
| Change a customer's bank or contact details | Off the ladder | Never by email alone; phone call-back and a second approver (9.1 to 9.3). Bank details are also never uploaded to an AI tool (10.2). |
| Set or change a credit limit | Chatbot (supporting analysis only) | Finance Manager up to 10,000; the Owner above (3.3, 11). The valid source is `customers.csv` (3.2). |
| Write off a debt | Off the ladder | Finance Manager up to 250, Owner above, and only after two documented collection attempts (7.1, 7.2). |

## Answer for Amira, so far

Today an AI can take the preparing jobs as tasks: the aged report, the month-end report, matching proposals and reminder drafts. None of the eight jobs is ready as a standing role yet, because that needs an owner, written limits and a place to keep results. The decisions stay with people under the policy: holds, credit notes, write-offs, refunds, bank-detail changes, and sending any message to a customer or bank.

## For you to check (not yet done)

- Check each rung against chapter 1.1.
- Check each "needs a person" against the cited policy section.
