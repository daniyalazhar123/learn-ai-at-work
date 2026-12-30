# Delegation map: weekly receivables work

**SIMULATED (free route). DRAFT, NOT SENT.** As of Monday 2 November 2026. Method: lesson 9.1. Policy: Credit and Collections Policy 4.0.

## Three gates for the recurring job

| Gate | Answer |
| --- | --- |
| 1. Does an ordinary tool already do it? | Partly. A spreadsheet or code can do the totals and ageing, and should. The exceptions (part, over, duplicate and unclear payments, disputes) need judgement. |
| 2. Once, or every week? | Every week, with the same files. The payoff is time saved and fewer wrong reminders. |
| 3. Can we check "finished"? | Yes. Every payment in the file is listed once, as a proposed match or an exception, and no listed reminder is for a paid, credited or disputed invoice. |

## The map

Marks: **AI-executed** (worker does it, a person checks a sample), **Human-reviewed** (worker drafts, a named person checks before use), **Human-retained** (a person does it).

"Today" is assumed to be Ben for every step the policy does not give to someone else. Times in the last column are proposals.

| # | Step | Who does it from now | May it go to the worker? | Why this owner | Support, check and time | Policy |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Receive payments and export the file, without bank details | Ben: human-retained | No: bank access | Confidential data | Payments file, by Mon 7:00 | 10.2 |
| 2 | Read the ledger, payments and customer list | Worker: AI-executed | Yes, these files | Changes nothing | Ben spot-checks 5 rows | 3.2, 10 |
| 3 | Match payments to invoices | Worker: human-reviewed | Yes | A wrong match leads to a wrong chase | Reference and amount as evidence; Ben, Mon 10:00 | 8.1 |
| 4 | List unmatched, duplicate, part and overpayments | Worker: human-reviewed | Yes | Ben decides what each one is | Exception list; Ben, Mon 10:00 | 8.1 |
| 5 | Contact the payer about an exception | Worker drafts, Ben sends: human-reviewed | Draft only | Speaks for Copperleaf | Ben, within 5 working days of receipt | 8.2, 5.3 |
| 6 | Post confirmed payments to the ledger | Ben: human-retained | No: no write access | Changes the record | Ben's checked matches, Mon 11:00 | 8.1 |
| 7 | Log new disputes | Worker drafts, Ben logs: human-reviewed | Yes, without contact names | Status affects chasing | Evidence; within 2 working days | 6.1, 10.2 |
| 8 | Age the open invoices | Worker: human-reviewed | Yes | Errors flow into reminders | Computed by code from the posted ledger; Ben | 2.1 |
| 9 | Remove paid, credited and disputed invoices | Worker: human-reviewed | Yes | A wrong reminder harms the relationship | Ledger and dispute log; Ben | 5.2, 6.2 |
| 10 | Draft 7-day and 21-day reminders | Worker: human-reviewed | Yes | Customer message | Approved templates; Ben, Mon 12:00 | 5.1, 5.2 |
| 11 | List 35-day calls, then call | Worker lists, Ben calls: human-retained call | List only | Needs a relationship | Ben, by Tuesday | 5.1 |
| 12 | Draft 45-day final notice | Worker drafts, Rosa signs and sends: human-reviewed | Draft only | Rosa is accountable | Template; Rosa, Mon 15:00 | 5.1, 11 |
| 13 | Flag hold triggers and over-limit orders | Worker flags, Ben checks and proposes: human-reviewed | Flag only | Affects the customer's supply | Limits from customers.csv; over-limit check also needs the orders | 3.5, 4.1, 4.3 |
| 14 | Approve a hold or an over-limit order | Rosa: human-retained | No | Her decision; Amira is told the same day of a hold where the limit is above 10,000 | Ben's proposal | 3.5, 4.3, 11 |
| 15 | Read and send reminders | Ben: human-retained | No | A person sends every message | Checked drafts, Mon 14:00 | 5.3 |

## Always with people (outside the weekly path)

| Decision | Who | Policy |
| --- | --- | --- |
| Lift a hold | Rosa | 4.4 |
| Set a credit limit | Rosa up to 10,000; Amira above | 3.3 |
| Approve a credit note | Ben up to 500; Rosa up to 2,500; Amira above | 6.3 |
| Approve a write-off | Rosa up to 250; Amira above | 7.2 |
| Approve a refund, to the account on file only | Rosa | 8.3 |
| Call back on a bank or contact change, then approve it | Ben calls, Rosa approves | 9.2, 9.3 |

## Three mapping errors to avoid

| Error | Where it could happen | Control |
| --- | --- | --- |
| Halo delegation | Good matching (step 3) leads to the worker posting payments (step 6) | Ben posts |
| Over-delegation | Good drafts (steps 10, 12) or flags (step 13) lead to sending or approving | Steps 14 and 15 stay with people |
| Unstaffed gate | Ben is away on Monday, so checks are skipped | **Open:** Rosa to name a backup. Until then, nothing is sent without a check. |

## Order matters: post before chasing

On the supplied files, 39 open invoices look overdue on 2 November. For 21 of them, the week 44 payments file has a payment quoting that invoice for the exact amount. Chasing before steps 3 to 6 are done could send reminders to customers who have paid.

## Baseline (ESTIMATE, not measured)

| Work by hand, one week | Minutes |
| --- | --- |
| Match 35 payments with a clear reference and amount | 35 |
| Work through 7 other payments | 55 |
| Age invoices and check what is paid or disputed | 30 |
| Draft and check reminders (assumes about 10) | 60 |
| Hold and limit checks | 20 |
| **Total** | **200 (about 3.3 hours)** |

The 35 include two payments quoting the same invoice (PAY-9001 and PAY-9039), which need a duplicate check. Time the first two or three weeks old and new side by side, and also count corrections and errors.

## Open points

- The policy does not say who posts payments. This map assumes Ben. Rosa to confirm.
- Section 4.1 says more than 60 days overdue; section 5.1 puts the hold at 60. An invoice at exactly 60 days goes to Rosa.
- Familiarity is not verified in the Authority Envelope, so unproven tasks drop one rung until a checked run.
