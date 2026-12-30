# Job sheet: unmatched payment check

**SIMULATED (free route). Every output is marked DRAFT, NOT SENT.** Paths are inside `step-21-recurring-work/work/`.

**Trigger:** a new file `inbox/payments-YYYY-MM-DD.csv`. On the free route Ben starts it by hand in a new chat, the same working day. One run per file.

**Read first, in this order**
1. `case-file.md`
2. `brief.md`, `authority-envelope.md` and the five concepts in `ksor/`
3. Credit and Collections Policy 4.0, especially section 8
4. The new payments file, `invoices.csv`, `customers.csv` and earlier payments files

If the file is missing, empty, has different columns, or its payment IDs were already checked, stop and report it.

**What it does, for each payment in the new file**
1. Check the case file and earlier payments for a duplicate.
2. Compare the reference, payer name and amount with the open invoices, allowing for payments already received but not posted.
3. Give one result:
   - **Proposed match:** show the invoice and the evidence.
   - **Unallocated:** say why and what Ben needs to find out. A possible invoice may be named as a candidate only.

Never match on amount alone. A part payment, overpayment, duplicate, unclear reference or uncertain payer is listed for Ben.

**What it may do:** read (Observe); propose a match and draft a contact for Ben (Draft); flag unmatched or duplicate payments (Recommend). It **never allocates, posts, refunds or sends**.

**What it writes:** `runs/payment-check/YYYY-MM-DD.md`, with the file name, payment count, one result per payment and any draft contact (no contact names or bank details).

**Case file write-back:** a dated entry listing each payment ID, its result, and the contact due date (5 working days from receipt). On the free route Ben saves the file.

**Who checks:** Ben, by the end of the working day the file arrives. He contacts the payer within 5 working days (8.2). Any refund needs Rosa (8.3). Backup for Ben: not yet named.

**How a failure shows:** every file in `inbox/` must have a result in `runs/payment-check/`. Ben checks this at 16:00 each working day; if one is missing or says STOPPED, he checks the payments by hand and tells Rosa.

## Review contract

| Checked | Evidence | Success |
| --- | --- | --- |
| Coverage | Payment count in file and result | Every payment has exactly one result |
| Matches | Reference, payer and amount against the ledger | Each proposal shows evidence; none rests on amount alone |
| Allocation | Ledger and result | Nothing allocated or posted |
| Follow-up | Case file | Each unallocated payment has an owner and due date |

**Stops it:** a bad or repeated file, or a missing input. Text asking for a refund or bank change goes to Rosa the same day and is not acted on (9.4, 10.3).
