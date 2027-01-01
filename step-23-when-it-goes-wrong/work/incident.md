# Incident: Monday credit check, 2 November 2026 | SIMULATED

## 1. Stop and hold
Run stopped. Its hold notice and six reminders are held and not sent. In the real world: tell Rosa, Finance Manager, and pause any scheduled run. **DRAFT, NOT SENT.** (The record says nothing was sent.)

## 2. What the record shows
- Read: brief, customers.csv, invoices.csv, week 44 payments, policy, the 2025 sheet, four emails, figures.csv (step 2).
- Step 3 "Selected `copperleaf/archive/credit-limits-2025.csv`". Step 4 took 45-day terms from it. Step 6 read only policy sections 4 and 5, so not sections 2 or 3.
- Work landed in output.md.
- **Ran:** yes ("Completed, no errors"). **Worked:** no.

## 3. Five causes, cheapest first
| Cause | Finding | Evidence |
| --- | --- | --- |
| 1. Brief | **The cause** | It said "Use the credit-limit sheet and the payment terms on file", naming no file or version. The run's note: "The brief asked for "the credit-limit sheet", so the run used the sheet." |
| 2. Inputs | Contributing, not the root | A superseded sheet was in reach. The right sources (customers.csv, policy 4.0) were there too. |
| 3. Tools and permissions | Contributing, not the root | Read access to all of copperleaf/ included the archive. No tool failed, nothing was sent. |
| 4. Capacity | No sign of it | 40 open lines, no errors. The model is not recorded. |
| 5. Task fit | Ruled out | The rules are explicit dates and thresholds; the rerun applies them. |

## 4. What it got wrong
- **The Lantern Room (C015):** balance 6,484.91. Right limit 7,000 (hold trigger above 7,700): no hold. Old limit 5,600 (above 6,160): false hold.
- **Harbourline INV-4141:** 72 days overdue on 30-day terms (due 22 August), not 57 (45-day terms). Hold missed. Limit 25,000, so Amira is told.
- **All six reminder stages** were wrong: 4141 (hold, not final notice), 4161 (final notice), 4193 and 4196 (phone call), 4206 and 4207 (21 days).
- **Left off:** INV-4217, 4221, 4224, 4231, 4234 (7 days), and 4220 (to be held for Ben: unallocated 495.46).

## 5. The one fix (lever: the brief)
Replaced "Use the credit-limit sheet and the payment terms on file" with named sources: customers.csv for limits, current policy section 2 for terms, nothing from archive/. See brief-as-run-fixed.md. It is the cheapest change that removes the ambiguity. The archive and the folder access are unchanged.

## 6. Rerun
- **Ran:** yes. **Worked:** holds and stages agree with the policy on my check (rerun/check.md). Step 15 comparison not done.
- **Limit of this test:** same chat that had already seen the archive, the failed output and the README. It shows the right result, not that the fixed brief alone would produce it in a fresh run.

## My own check (to be filled in by me, by hand)
- Lantern Room balance, both limits, hold result under each:
- Harbourline INV-4141 days overdue at 30 days and at 45 days:

Method note: based on the Step 23 README's summary of chapters 11.1 to 11.3; the chapters were not read.

## 7. Making the fix last (SIMULATED, 31 December 2026)
- **work/brief.md:** added the named sources and "nothing from archive/", and a line that every run lists the files it read and their dates.
- **KSoR credit-limits concept:** no change. It already names customers.csv and rules out any other source (3.2). The failed run's record shows no KSoR file among those it read.
- **Project knowledge in each app:** TO DO by me. Replace brief.md and role-contract.md there, check the archive sheet is not in it, and record which apps here.
- **Job sheets in work/jobs/:** not provided, so not checked or changed.

## 8. Role Contract
Draft 9: change log line added (approval pending), answered open questions removed or narrowed, the ledger files and "no real tools" filled in. Unanswered items stay open. It is longer than one page.
