# Test and approval: Copperleaf month-end setup

**DRAFT, NOT SENT. Simulated run (free route).** Run date 2026-11-02, policy version 4.0.

## 1. Test by results: report vs step 2 (`figures.csv`)

| Figure | Step 2 | October report (no corrections) | Difference |
| --- | ---: | ---: | ---: |
| Total open | 36,878.25 | 40,048.40 | +3,170.15 |
| Not yet due | 18,028.55 | 19,521.96 | +1,493.41 |
| 1-30 | 12,441.91 | 12,722.96 | +281.05 |
| 31-60 | 3,908.97 | 5,304.66 | +1,395.69 |
| 61-90 | 1,414.76 | 1,414.76 | 0.00 |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | 0.00 |

**The figures do not all agree, and the cause is known.** Step 2's figures treat three payments as applied that the strict policy 8.1 rule leaves unallocated, because nobody has confirmed them on record:

| Payment | What step 2 did | Effect on open total |
| --- | --- | ---: |
| PAY-9035 (Bluebell) | Applied 50.49 as a part payment to INV-4247 | 50.49 |
| PAY-9036 (Station Square) | Cleared INV-4242 (281.05); 120.00 excess left over | 281.05 |
| PAY-9038 (Westgate) | Split across INV-4256 (1,442.92) and INV-4197 (1,395.69) | 2,838.61 |
| **Total** | | **3,170.15** |

`my-checks.md` marks PAY-9035 and PAY-9036 "Needs a person" and does not mention PAY-9038; it holds no "Rosa's decisions" section. So `corrections.csv` is header-only. These three are for Rosa to decide. Rosa has since confirmed all three; see 1b.

Everything else agrees to the cent: 61-90, disputed, and each band difference equals the invoices above.

Also noted: step 2 left 120.00 of PAY-9036 unallocated but cleared the invoice. The report holds the whole 401.05 until someone confirms.

## 1b. Rerun with Rosa's three confirmations (run date 2026-11-02)
Four rows added to `corrections.csv` (PAY-9035; PAY-9036; PAY-9038 on two invoices), confirmed_by Rosa, 2026-11-02. Rosa's confirmation was relayed in chat; the worker has not seen her own record, so she should check these rows.

| Figure | Step 2 | Rerun | Difference |
| --- | ---: | ---: | ---: |
| Total open | 36,878.25 | 36,878.25 | 0.00 |
| Not yet due | 18,028.55 | 18,028.55 | 0.00 |
| 1-30 | 12,441.91 | 12,441.91 | 0.00 |
| 31-60 | 3,908.97 | 3,908.97 | 0.00 |
| 61-90 | 1,414.76 | 1,414.76 | 0.00 |
| Disputed | 1,084.06 | 1,084.06 | 0.00 |

Unallocated payments fall from 5,583.37 to 2,413.22 (PAY-9040, 9041, 9037, 9042, 9039 in full, plus the 120.00 excess of PAY-9036). The hold list and final-notice list are unchanged. PAY-9037 is deliberately not corrected: Ben has not confirmed it with Riverside Deli.

## 2. Hold list check (policy 4.1)
- More than 60 days overdue (non-disputed): INV-4141, Harbourline Hotels Group, 72 days. No other invoice is over 60 days, and the "Over 90" band is 0.00.
- More than 10 percent over limit: none. Highest use of limit is The Lantern Room at 92.6%.
- The report lists Harbourline only, so it matches 4.1. Limit is above 10,000, so the Owner is told the same day a hold is approved.

## 3. Not yet done
- Correction rerun (README instruction 6, PAY-9037 pays INV-4220): not run. It needs Ben's phone confirmation recorded; ask for it explicitly when confirmed.
- Fresh-thread test with the installed skill (instruction 7).

## 4. Approval
Not yet approved. Rosa to record here: her name, the date, and the files covered (instructions.md, SKILL.md, build_report.py, corrections.csv).

Approved by: ______________ (still blank: Rosa signs this herself)  Date: ______________
