# Case file: receivables

**SIMULATED (free route).** Known as of **Monday 2 November 2026**. This is the latest known, not the truth now: check the ledger before acting. It holds no contact names or bank details.

## Unallocated payments, week 44 (none posted or refunded by this worker)

| Payment | Customer or payer | Unallocated | Why | Contact by |
| --- | --- | --- | --- | --- |
| PAY-9040 | C014 | 152.91 | INV-4122 already paid | 2 Nov (today) |
| PAY-9041 | KESTREL EVENTS LTD (not on customer list) | 640.00 | Unknown payer and reference | 3 Nov |
| PAY-9036 | C018 | 120.00 | Paid 401.05 against INV-4242 for 281.05 | 4 Nov |
| PAY-9037 | C010 | 495.46 | Reference "OCT STATEMENT" names no invoice; not confirmed | 4 Nov |
| PAY-9042 | C002 | 212.40 | INV-9999 is not in the ledger | 5 Nov |
| PAY-9039 | C022 | 792.45 | Second payment quoting INV-4215 (first: PAY-9001) | 6 Nov |

**Total: 2,413.22.** Owner: Ben. Contact status: not known. Dates count 5 working days from receipt, ignoring holidays.

## Payment confirmations

Source: `corrections.csv`, as checked by the user (file not seen by the worker).

- Confirmed: PAY-9035, PAY-9036 and PAY-9038 only.
- **PAY-9037 (Riverside) is not confirmed.** It stays unallocated and INV-4220 (495.46) stays open. A matching amount is not enough to allocate it (8.1).
- `figures.csv` is correct.

## Disputed

- **INV-4199**, C004, 1,084.06, due 30 September. No reminders until settled (6.2). Other C004 invoices are chased as normal.
- Reason, evidence, date raised and log entry: **not supplied**. Ben to add them (6.1: log within 2 working days).

## Other open items

| Item | Who |
| --- | --- |
| C001 has INV-4141 72 days overdue: meets the hold trigger (4.1). No proposal or approval is recorded | Ben to propose; Rosa to approve; Amira told the same day |
| C016 part payment PAY-9035: INV-4247 has 50.50 open (not due until 4 November) | Ben |
| Week 44 payments may not be posted in `invoices.csv` | Ben |
| Who posts payments, and backup for Ben | Rosa |
| Ledger system, approved reminder templates | Rosa |
| Day 60 wording differs (4.1 and 5.1) | Rosa |
| Worker's account, result storage, KPI targets, any rung above draft | Rosa |
| Authority Envelope approval pending; email job's tool restriction not verified | Rosa |

## Run log

### Monday 2 November 2026: Monday aged-debt report (SIMULATED; DRAFT, NOT SENT)

Report: `runs/monday-report/2026-11-02.md`. First run. Awaiting Ben's check (by 12:00).

**Checked:** 187 invoices, 30 customers, 42 week 44 payments, 4 correction rows; Policy 4.0. All 40 open invoices agree with `figures.csv`, no differences. Nothing sent, posted, allocated or approved.

**Totals:** open 36,878.25 on 40 invoices. Not yet due 18,028.55; 1-30 12,441.91; 31-60 3,908.97; 61-90 1,414.76; over 90 0.00; disputed 1,084.06. Payments 31,367.91 = applied in workings 28,954.69 (not posted) + unallocated 2,413.22.

**New items:**
- INV-4161 (C001, 1,115.12): final notice stage (Rosa); passes 60 days on 5 November.
- Calls due: INV-4193 (C001) and INV-4196 (C009). Ben.
- Possible limit reviews, two late payments each in week 44: C010, C018, C020, C021. Ben to propose; Rosa to decide.
- C015 at 93% of its limit, none overdue. Ben to watch.
- INV-4118 shows 85 days overdue in the ledger but PAY-9016 pays it; needs posting.
- Concept approvals are dated 27 December 2026, after the as-of date. Rosa.

**Still open:** C001 hold proposal (INV-4141, 72 days); all six unallocated payments (2,413.22; PAY-9040 contact due today); INV-4220 open with PAY-9037 held; INV-4199 dispute details missing; the other items listed above under Other open items.

**Closed:** none.

### Tuesday 3 November 2026: unmatched payment check (SIMULATED; DRAFT, NOT SENT)

Result: `runs/payment-check/2026-11-03.md`. File: `payments-2026-11-03.csv`, 1 payment. Awaiting Ben's check (by end of 3 November). Nothing allocated, posted, refunded or sent.

| Payment | Payer | Amount | Result | Owner | Contact by |
| --- | --- | --- | --- | --- | --- |
| PAY-9043 | Harbour Line Hotels (payer not confirmed; possibly C001) | 1,414.76 | **Unallocated** (8.1). Reference "HARBOURLINE OCT" names no invoice. INV-4141 is a candidate only | Ben | 10 November (8.2) |

- **Unallocated total:** 3,827.98 (2,413.22 from week 44, as last recorded, plus 1,414.76).
- **C001:** check PAY-9043 before chasing INV-4141. The hold trigger (4.1) still shows in the ledger, and INV-4161 passes 60 days on 5 November.
- **Earlier contacts, status still not known:** PAY-9040 was due 2 November (now past); PAY-9041 is due today.
