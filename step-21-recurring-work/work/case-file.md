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

No runs yet.
