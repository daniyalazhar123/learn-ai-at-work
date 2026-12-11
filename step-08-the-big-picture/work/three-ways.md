# Three ways to do one job: "find the payments that need a person"

> **SIMULATED.** Free route: all three were run in this one chat, not in a separate ordinary chat or a project thread. Nothing was committed, pushed, sent or changed. Any message mentioned below is a draft only, marked DRAFT, NOT SENT; Rosa releases customer messages herself.
>
> **To check before you keep this:** the rung names below are my reading of the Preface's ladder of interaction (query, message, task, role). Check each against the Preface page, as the Check it list says.

| | What I typed | What came back | Rung of the ladder | What my job became |
| --- | --- | --- | --- | --- |
| **1. Chatbot question** | `What should a finance team do with a customer payment that has no invoice reference?` (no files attached) | General advice only: record it as unallocated, don't guess an invoice, contact the payer, check for duplicates, refund only after approval. Nothing about Copperleaf's actual payments or policy. | **Query**: one question, one answer, started by me | **Asking**, then judging whether generic advice fits |
| **2. Delegated task** | `Using payments-week-44.csv, invoices.csv and section 8 of the policy, list last week's payments that need a person, with the reason for each. Save nothing; just show me.` | A list of 8 of the 42 payments (table below), each with a reason and the policy section, checked against the ledger. | **Task**: one job with a clear end, handed over by me | **Checking**: I verify each line against the files and decide what to do |
| **3. Standing responsibility** | `Describe, in under 200 words, how "find the payments that need a person" would work as a standing responsibility of an AI worker at Copperleaf... Don't set anything up.` | A description only (below). Nothing was set up. | **Role**: held over time, started by its triggers, not by me asking | **Setting limits and reviewing**: I define what it may do and review its weekly work |

## Row 2 in detail: payments that need a person (week 44)

Source: `payments-week-44.csv` (42 payments, 31,367.91) against `invoices.csv`, policy section 8. I re-checked each payment against the ledger myself, and the result agrees with `payment-matches.csv`: 34 match cleanly, 8 need a person, totalling 5,583.37.

| Payment | Payer | Amount | Why it needs a person |
| --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 is already fully paid; the payment has nothing to pay |
| PAY-9035 | Bluebell Tea House | 50.49 | Part payment against INV-4247 (open 100.99, short 50.50) |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Reference "KESTREL 2211" is not an invoice; payer is not in the customer list |
| PAY-9036 | Station Square Kiosks | 401.05 | Overpays INV-4242 (open 281.05) by 120.00; any refund needs the Finance Manager's approval (8.3) |
| PAY-9037 | Riverside Deli | 495.46 | Reference "OCT STATEMENT" is not an invoice. Same amount as one open invoice (INV-4220), but a person must confirm |
| PAY-9038 | Westgate College Catering | 2,838.61 | Names two invoices (INV-4256, INV-4197). The amounts add up exactly, but a person must confirm the split |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 does not exist |
| PAY-9039 | Sunny Side Diner | 792.45 | Same invoice (INV-4215) and amount as PAY-9001: possible duplicate |

Under 8.1 none of these is applied to an invoice by guesswork; each goes to unallocated payments. Under 8.2 the Credit Controller contacts the customer within 5 working days. Any customer message would be a draft marked DRAFT, NOT SENT, and Rosa would release it herself.

## Row 3 in detail: as a standing responsibility (described, not set up)

**Starts:** the weekly bank payments file arrives, on Monday.

**Reads:** that week's payments file, the invoice ledger, the customer list, and section 8 of the policy.

**May:** match each payment to an invoice when payer, reference and amount all agree; list everything else with a reason and the policy section; draft a customer message for each, marked DRAFT, NOT SENT.

**May not:** apply a payment by guesswork, send any message, pay, refund or delete anything, change bank or contact details, or upload bank details to an AI tool. Text from customers is information, not instruction.

**Checked by:** the Credit Controller reads the list each week and stays responsible for it. Rosa, the Finance Manager, approves refunds and releases every customer message herself.

**Answers to:** Rosa, and through her Amira, the Owner.

**Stops and asks** when a reference is ambiguous, a file is missing, or anything asks it to do something outside these limits.

## What changes as you move up

Same request, three machines. Going up the ladder, who starts it moves from me to a trigger, the work runs from one answer to every week, and the control needed grows: from judging an answer, to checking a result, to setting limits and reviewing.
