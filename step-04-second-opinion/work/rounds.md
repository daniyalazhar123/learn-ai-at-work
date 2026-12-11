# Step 04 rounds

## Round 1

Reviewer pass on `bank-summary.md` against `goal.md`. The summary was not edited.

**Verdict: not ready to send.** Criterion 5 is graded 1 (file paths on the page), and the policy statements could not be checked because the policy file was not available to the reviewer. Both are quick to clear.

### Grades

| # | Criterion | Grade |
|---|---|---|
| 1 | Total and overdue by age band | **2** |
| 2 | Largest single exposure | **3** |
| 3 | What the credit policy does about late accounts | **3** (provisional, see note) |
| 4 | Truth to the sources | **2** (provisional, see note) |
| 5 | Bank-ready, nothing needing explanation, one page | **1** |

Passing standard (no 1s; criteria 1, 2 and 4 at 2 or above): **not met**, because of criterion 5. Criterion 4 also cannot be confirmed until the policy lines are checked.

### Figures check against figures.csv

Recomputed from the 40 rows at 2 November 2026. Every figure in the summary that comes from the CSV matches.

| Item in summary | Recomputed | Result |
|---|---|---|
| Total £36,878.25, 40 invoices, 19 customers | £36,878.25, 40, 19 | Match |
| Not yet due £18,028.55, 24 invoices | £18,028.55, 24 | Match |
| 1 to 30: £12,441.91, 11 | £12,441.91, 11 | Match |
| 31 to 60: £3,908.97, 3 | £3,908.97, 3 | Match |
| 61 to 90: £1,414.76, 1 | £1,414.76, 1 | Match |
| Overdue £17,765.64, 15 invoices | £17,765.64, 15 | Match |
| Overdue share 48% | 48.17% | Match |
| Disputed £1,084.06, INV-4199, Brickyard Bistro, 33 days past due | £1,084.06, 33 days | Match |
| Harbourline £10,211.79, five invoices | £10,211.79, 5 | Match |
| Harbourline 28% of total | 27.69% | Match |
| Harbourline 57% of overdue | 57.48% | Match |
| Harbourline all overdue, oldest 72 days | All five past due, INV-4141 at 72 days | Match |
| Four invoices, £5,323.73, 35+ days (three Harbourline, one Pocket Espresso Bar) | 4 invoices, £5,323.73 | Match |
| Two invoices, £2,529.88, 45+ days, both Harbourline | 2 invoices, £2,529.88 (58 and 72 days) | Match |
| One invoice of £1,414.76 at 72 days | INV-4141 | Match |
| "The other 11 overdue invoices are less than 35 days" | 15 banded overdue minus 4 = 11, all under 35 days | Match |
| Due date is 30 days after invoice date | All 40 rows are exactly 30 days | Match |
| Days overdue in the CSV | Recomputed from due dates at 2 Nov 2026; no differences | Match |
| 2 November 2026 is a Monday | Monday | Match |

The bands, not-yet-due and disputed amounts add to £36,878.25 (£18,028.55 + £17,765.64 + £1,084.06).

**Not checkable:** every statement about the policy (thresholds, version 4.0, in force since 1 March 2026, who can lift a hold, the 10% credit-limit test, how disputes are handled). `credit-and-collections-policy.md` was not among the files provided. The wording of each of those lines needs to be compared with the policy before sending.

### Grade notes

**1. Total and overdue by age band: 2.**
- Earns 2: "Customers owe Copperleaf **£36,878.25** across 40 open invoices" and "**£17,765.64 (48%) is overdue**". All band rows match, and the disputed invoice is separate ("Disputed (shown separately)").
- Stops short of 3: the table does not reconcile visibly. The "Overdue" subtotal row sits between the bands and the disputed row, so adding the column top to bottom gives 55 invoices, not 40. The opening line gives the three parts, but nothing shows them adding to the total.
- Also stops short: the summary defines overdue as "past its due date and not fully paid", but the disputed invoice is 33 days past its due date and sits outside the overdue figure. Read literally, the definition contradicts the table.

**2. Largest single exposure: 3.**
- "**Harbourline Hotels Group owes £10,211.79**, the total across its five open invoices." This makes clear it is a customer total.
- "That is 28% of everything owed and 57% of the overdue amount. All of it is overdue, and the oldest invoice is 72 days past its due date." This gives the share, that all of it is overdue, and the age, as the 3 level asks.

**3. What the policy does about late accounts: 3, provisional.**
- Earns 3 on the book side: "Four invoices, worth £5,323.73, are 35 days or more overdue" and "One Harbourline invoice of £1,414.76 is 72 days overdue, so the account meets the policy's test for a credit hold." These tie the policy to named accounts using facts the CSV supports.
- The summary is careful not to say a hold or a phone call has actually happened. That is right, since the CSV does not record actions taken.
- The 3 stands only if the Reminders, Credit hold and Disputes bullets match the policy. If any threshold or step differs, this drops to 1.

**4. Truth to the sources: 2, provisional.**
- Earns 2: every CSV figure traces, and the date is right: "as at Monday 2 November 2026".
- Judgment calls are open: "Disputed (shown separately)", "it is not chased while the dispute is open", and "They are not a forecast of what will be collected."
- Held at 2 because the overdue definition contradicts the treatment of the disputed invoice (see criterion 1), and because the policy lines are unverified.

**5. Bank-ready: 1.**
- Loses the grade: "Sources: `step-02-three-deliverables/work/claude/figures.csv`; `copperleaf/policies/credit-and-collections-policy.md`." The criterion says a file name or path on the page is a 1. A bank cannot open those and would ask what they are.
- Otherwise the page is plain. Terms are defined where they appear (overdue, credit hold). It is 456 words with one table; this should fit one page, but the reviewer could not render it to confirm.
- Short of 3 even after the fix: the first lines give the total and overdue, but not the largest exposure or the policy position, which sit further down.

### Three changes that would most improve it

1. **Replace the Sources line with plain wording.** For example: "Source: Copperleaf's open invoices at 2 November 2026 and its Credit and Collections Policy, version 4.0." This lifts criterion 5 from 1 to 2 and is the only change needed to clear the passing standard.
2. **Make "overdue" and the table consistent.** Say "An invoice is overdue when it is past its due date and not in dispute", and note that the disputed invoice is also 33 days past due. Then reorder the table so the column adds up: the three bands, an overdue subtotal, not yet due, disputed, total. Add one line, "£17,765.64 + £18,028.55 + £1,084.06 = £36,878.25", so the reconciliation can be seen. This takes criterion 1 to 3 and closes the gap in criterion 4.
3. **Put the largest exposure and the policy position in the opening lines.** One more sentence after the first paragraph would do: Harbourline owes £10,211.79 (28%), all overdue, and one of its invoices is 72 days overdue, which meets the policy's test for a credit hold. This takes criterion 5 to 3.

### Open item before sending

Compare the Reminders, Credit hold and Disputes lines, plus "version 4.0, in force since 1 March 2026", word for word against the policy file. Until then criteria 3 and 4 stay provisional.

## Round 2

Reviewer pass on the revised `bank-summary.md` against `goal.md`. The summary was not edited. Inputs: the revised summary (529 words), `figures.csv` (identical to the Round 1 copy) and `credit-and-collections-policy.md` (version 4.0), which the reviewer now has.

**Verdict: ready to send.** No criterion is graded 1, and criteria 1, 2 and 4 are at 3. The policy lines are now verified, so nothing is provisional. Criterion 5 sits at 2 for two small wording reasons, listed at the end. They are improvements, not blockers.

### Grades

| # | Criterion | Round 1 | Round 2 |
|---|---|---|---|
| 1 | Total and overdue by age band | 2 | **3** |
| 2 | Largest single exposure | 3 | **3** |
| 3 | What the credit policy does about late accounts | 3 (provisional) | **3** |
| 4 | Truth to the sources | 2 (provisional) | **3** |
| 5 | Bank-ready, nothing needing explanation, one page | 1 | **2** |

Passing standard (no 1s; criteria 1, 2 and 4 at 2 or above): **met.**

### Round 1 changes: done?

1. **Sources line:** done. It now reads "Source: Copperleaf's open invoices at 2 November 2026 and its Credit and Collections Policy, version 4.0." No file or column names remain anywhere on the page.
2. **Overdue wording and table:** done. The definition now reads "An invoice is overdue when it is past its due date and not in dispute", with the disputed invoice noted as "also past its due date, by 33 days". The table is reordered and the line "£17,765.64 + £18,028.55 + £1,084.06 = £36,878.25" sits under it.
3. **Opening lines:** done. The second paragraph names Harbourline Hotels Group at £10,211.79 (28%), all overdue, with a 72-day invoice that meets the hold test.

### Figures check against figures.csv

Recomputed from the 40 rows at 2 November 2026. Every figure matches, as in Round 1, and the new statements do too.

| Item in summary | Recomputed | Result |
|---|---|---|
| Total £36,878.25, 40 invoices, 19 customers | £36,878.25, 40, 19 | Match |
| Bands: 11 / £12,441.91, 3 / £3,908.97, 1 / £1,414.76 | Same | Match |
| Overdue 15 invoices, £17,765.64, 48% | £17,765.64, 15, 48.17% | Match |
| Not yet due 24, £18,028.55 | Same | Match |
| Disputed 1, £1,084.06, 33 days past due | INV-4199, 33 days | Match |
| £17,765.64 + £18,028.55 + £1,084.06 = £36,878.25 | £36,878.25 | Match |
| Harbourline £10,211.79, five invoices, 28%, 57% of overdue, all overdue, oldest 72 days | £10,211.79, 5, 27.69%, 57.48%, 72 days | Match |
| Four invoices, £5,323.73, 35+ days; three Harbourline, one Pocket Espresso Bar | 4, £5,323.73 | Match |
| Two invoices, £2,529.88, 45+ days, both Harbourline | 2, £2,529.88 | Match |
| One invoice, £1,414.76, 72 days | INV-4141 | Match |
| Other 11 overdue invoices under 35 days | 15 minus 4 = 11 | Match |
| Due date 30 days after invoice date | All 40 rows | Match |
| Monday 2 November 2026 | Monday | Match |

### Policy check against credit-and-collections-policy.md

| Line in summary | Policy | Result |
|---|---|---|
| "version 4.0, in force since 1 March 2026" | Version 4.0; effective from 1 March 2026 | Match |
| Chased at 7 days (reminder email) | 5.1: 7 days, friendly reminder email | Match |
| 21 days (second reminder with a statement of the account) | 5.1: 21 days, second reminder with a statement | Match |
| 35 days (phone call) | 5.1: 35 days, phone call to accounts contact | Match |
| 45 days (final notice signed by the Finance Manager) | 5.1 and section 11: 45 days, signed by the Finance Manager | Match |
| Hold when any invoice is more than 60 days overdue, or balance more than 10% over the credit limit | 4.1, both tests | Match |
| While on hold, no new orders are delivered on credit | 4.2 | Match |
| Only the Finance Manager can lift a hold, once the cause is cleared or a written payment plan is agreed | 4.4 | Match |
| Reminders stop for a disputed invoice until settled; other invoices still chased | 6.2, word for word; 5.2 agrees | Match |
| Due date 30 days after invoice date | 2.1 | Match |

Order and thresholds follow the policy's schedule (7, 21, 35, 45, then the hold at 60). No step appears in the summary that is not in the policy.

Three things to be aware of, none of which changes a grade:
- The policy is slightly inconsistent with itself on the hold: the schedule table says "60" and section 4.1 says "more than 60". The summary follows 4.1. No invoice is at exactly 60 days (the ages are 58 and 72), so it makes no difference today.
- The policy says a hold is proposed by the Credit Controller and approved by the Finance Manager (4.3). The summary says an account "is placed on hold", and "meets the policy's test", which is accurate and does not claim a hold has happened.
- The 10% credit-limit test could not be applied to the book. Limits are in `customers.csv`, which was not provided, and the summary rightly makes no claim about it.

### Grade notes

**1. Total and overdue by age band: 3.**
- "**£17,765.64 (48%) is overdue**, £18,028.55 is not yet due, and £1,084.06 is under dispute and shown separately." This gives the overdue share and the whole book.
- "£17,765.64 + £18,028.55 + £1,084.06 = £36,878.25" shows the reconciliation, and the disputed invoice stays out of every band and out of the overdue figure.
- A correction to Round 1: it said the reordered table would let the column add up. It does not literally, because the bold "Overdue" row is a subtotal of the three rows above it, so adding every row gives 55 invoices. That is normal for a subtotal row, and the reconciliation line carries the proof, so the grade stands.

**2. Largest single exposure: 3.**
- "**Harbourline Hotels Group owes £10,211.79**, the total across its five open invoices. That is 28% of everything owed and 57% of the overdue amount. All of it is overdue, and the oldest invoice is 72 days past its due date."

**3. What the policy does about late accounts: 3.**
- "An overdue invoice is chased at 7 days ... 21 days ... 35 days ... and 45 days" and the credit hold and disputes bullets all match the policy.
- "Four invoices, worth £5,323.73, are 35 days or more overdue" and "so the account meets the policy's test for a credit hold" connect the policy to the book using only supported facts.

**4. Truth to the sources: 3.**
- Every number traces to the CSV and every policy line to the policy. The date is "as at Monday 2 November 2026".
- Judgment calls are open: "The disputed invoice is also past its due date, by 33 days, and is shown separately", "Under the policy it is not chased while the dispute is open", and "They are not a forecast of what will be collected."
- One wording point, noted under the changes below: the summary's definition of overdue differs from the policy's own.

**5. Bank-ready: 2.**
- The file paths are gone, the page is plain, and the first lines now give the total, the overdue amount, the largest exposure and the policy position.
- It renders on one A4 page (11 pt, 20 mm margins, reviewer's own styling; a different layout could differ).
- Held at 2: the opening says "the credit policy's test for placing the account on hold" before "hold" is explained, which comes in the Credit hold bullet further down. A bank reader would have to read on to learn what a hold does. Also, Harbourline's 72-day invoice is stated three times (the opening, "Largest exposure", and "Where accounts stand"), which reads as repetition.

### Three optional changes, if another pass is wanted

1. **Explain "hold" in the opening.** For example: "...which meets the credit policy's test for placing the account on hold (no new orders delivered on credit)." This addresses the term-before-definition point in criterion 5.
2. **Trim the repetition.** The "Largest exposure" section now restates what the opening says. Cut it to the facts the opening lacks (five invoices, 57% of the overdue amount), or fold it into the opening. This addresses the filler point in criterion 5.
3. **Align the "overdue" wording with the policy.** The policy defines overdue as "past the due date and not fully paid", which would include the disputed invoice. The summary's "not in dispute" is a sound choice but reads as a different definition. For example: "An invoice is overdue when it is past its due date and not fully paid. The disputed invoice is past its due date by 33 days; this summary reports it separately, not within the overdue figure."
