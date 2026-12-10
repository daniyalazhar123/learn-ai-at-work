# Week 44 payments: matching summary for Rosa

**Source:** `payments-week-44.csv` matched against `invoices.csv` (the ledger before this week's payments) and `customers.csv`. Nothing was applied by guesswork (policy 8.1). Full detail is in `payment-matches.csv`.

## Totals

| | Payments | Amount |
| --- | --- | --- |
| All payments | 42 | 31,367.91 |
| Matched (payer, reference and amount all agree) | 34 | 25,784.54 |
| Needs a person | 8 | 5,583.37 |

A payment is "matched" only when the payer is the invoice's customer, the reference is the invoice number, and the amount equals what is still open. Payments were taken in date order, so a second payment against an invoice already covered this week is not matched.

## Payments that need a person

| Payment | Payer | Amount | What I think it is | What Rosa should do |
| --- | --- | --- | --- | --- |
| PAY-9035 | Bluebell Tea House | 50.49 | Part payment on INV-4247 (open 100.99, short by 50.50). | Leave INV-4247 open for the 50.50 balance and ask the customer (8.2). Do not apply it as full payment (8.1). |
| PAY-9036 | Station Square Kiosks | 401.05 | Overpayment on INV-4242 (open 281.05, over by 120.00). | Record 120.00 as unallocated (8.1). Credit Controller contacts customer within 5 working days (8.2). Any refund goes only to the bank account on file, with your approval (8.3). |
| PAY-9039 | Sunny Side Diner | 792.45 | Likely duplicate of PAY-9001 (same amount, same invoice INV-4215, which PAY-9001 already pays in full). | Hold as unallocated (8.1). Credit Controller confirms with the customer (8.2). Refund only to the bank account on file, with your approval (8.3). |
| PAY-9040 | Quarry Lane Café | 152.91 | Paid against INV-4122, which is already fully paid. Amount equals that invoice, so it may be a second payment of it. | Hold as unallocated (8.1). Credit Controller checks with the customer what it is for (8.2). |
| PAY-9042 | Little Fern Café | 212.40 | Reference INV-9999 does not exist. No open Little Fern invoice is 212.40. | Hold as unallocated (8.1). Credit Controller asks the customer which invoice it is for (8.2). |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer is not a customer, and "KESTREL 2211" is not an invoice number. No invoice has 640.00 open. | Hold as unallocated (8.1). Credit Controller finds out who this is and what it is for (8.2). |
| PAY-9037 | Riverside Deli | 495.46 | Reference is "OCT STATEMENT", not an invoice. The amount equals the open amount on INV-4220 (Riverside Deli), which is a likely but unconfirmed fit. | Hold as unallocated (8.1). Confirm with the customer before applying to INV-4220 (8.2). |
| PAY-9038 | Westgate College Catering | 2,838.61 | One payment naming two invoices, INV-4256 and INV-4197. Their open amounts (1,442.92 + 1,395.69) add up to 2,838.61 exactly. | Hold as unallocated until the customer confirms the split (8.1, 8.2). If confirmed, apply to both. |

## Notes

- These eight are the same five I expected from your own checks (PAY-9035, 9036, 9039, 9040, 9042), plus three you did not list: PAY-9037, PAY-9038 and PAY-9041.
- No customer emails were read, so any explanation they hold (for example from Kestrel Events) is not reflected here.
- No customer has been contacted and no files in `copperleaf` were changed.
