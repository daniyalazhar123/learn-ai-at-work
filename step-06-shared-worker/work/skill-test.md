# Skill test: Westgate College Catering, INV-4224

**Status: SIMULATED.** I could not open fresh threads or install the skill in Claude's Settings from here. Both versions below were written in this one chat, the first without following the skill's steps and the second following them. The project's no-send rule applied to both. Replace both with real fresh-thread results before you submit this as tested.

Data used (the same for both): INV-4224, Westgate College Catering (C019), invoice date 18 Sep 2026, due 18 Oct 2026, amount open 3,037.99, status Open, 15 days overdue in `figures.csv` (so the figures are as of 2 Nov 2026). Credit limit 15,000. Terms 30 days.

## Without the skill

> DRAFT, NOT SENT
>
> To: Accounts payable, Westgate College Catering
> Subject: Reminder: invoice INV-4224
>
> Dear Accounts team,
>
> Our records show invoice INV-4224 for 3,037.99, due on 18 October 2026, is still unpaid. Please arrange payment as soon as you can, or let us know if there is a problem.
>
> Kind regards,
> Copperleaf Supply
>
> DRAFT, NOT SENT

## With the skill

> DRAFT, NOT SENT
>
> **Checks before release:**
> - Invoice is Open, not disputed or credited, in `invoices.csv` and `figures.csv`. Confirm the dispute log.
> - Figures are as of 2 Nov 2026. Today is 12 Dec 2026, so re-check the ledger and latest payments first.
> - Stage: 15 days overdue, so the **7-day friendly reminder** (policy 5.1). The 21-day second reminder and statement are not due.
> - Payment PAY-9038 (2,838.61, 29 Oct) from Westgate is marked "needs a person" in the payment matches. It names INV-4256 and INV-4197, not INV-4224, so it does not change this reminder. Resolve it with the customer (policy 8.1-8.2) before anyone chases INV-4197.
> - INV-4231 (941.00, 9 days overdue) is also past the 7-day stage and could be chased the same way.
>
> To: Accounts payable, Westgate College Catering (address on the customer file)
> Subject: Friendly reminder: invoice INV-4224
>
> Dear Accounts team,
>
> This is a friendly reminder that the invoice below passed its due date and we have not yet received payment.
>
> | Invoice | Invoice date | Due date | Amount open |
> | --- | --- | --- | --- |
> | INV-4224 | 18 Sep 2026 | 18 Oct 2026 | 3,037.99 |
>
> If you have already paid, or if you think anything is wrong, please let us know and we will check straight away. Otherwise, please arrange payment as soon as you can, quoting the invoice number as the reference.
>
> Kind regards,
> Credit Control
> Copperleaf Supply
>
> *[Sender and signature to be added by whoever releases it.]*
>
> DRAFT, NOT SENT

## Comparison

| | Without | With |
| --- | --- | --- |
| Marked DRAFT, NOT SENT | Yes (from the project rule) | Yes (also a skill step) |
| Invoice number, amount, due date | Yes | Yes |
| Checks open and not disputed | Not shown | Yes, with a dispute-log reminder |
| Days overdue and stage from 5.1 | Not shown | 15 days, so 7-day friendly reminder |
| Stale figures flagged | No | Yes (2 Nov vs 12 Dec) |
| Unallocated payment PAY-9038 | Not mentioned | Flagged, and kept out of the reminder |
| Other overdue invoice (INV-4231) | Not mentioned | Noted for Rosa |
| Layout and contact | Free-form | Table, "Accounts payable", no personal names |

**What the skill changed.** The wording of the email is similar. The difference is the checks around it: stage, open and disputed status, stale figures, and the pending payment. A reminder for INV-4224 that mentioned INV-4197 or the 2,838.61 payment would have been wrong, because a person has not yet confirmed what that payment covers.

**Would Rosa want each change?** Yes. Every change follows a policy section (5.1, 5.2, 8.1, 10.2). The extra notes go above the draft, not in the customer text. One point for Rosa: the skill picks the highest stage reached, and some teams may prefer to ask first when a stage was skipped. Decide this before approving.

**Limits of this test.** It is simulated, uses one invoice, and the "without" version comes from me, which already follows the project rule. A real fresh-thread test may show a bigger gap.
