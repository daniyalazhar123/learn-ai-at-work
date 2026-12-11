# Step 04 goal and grading guide

Status: approved.

## Goal

A one-page summary, for Copperleaf's bank, of what Copperleaf's customers owe as of **Monday 2 November 2026**. It must:

1. Give the total owed and how much of it is overdue, by age band.
2. Name the largest single exposure.
3. Say what the credit policy does about late accounts.
4. Be true to the figures in `step-02-three-deliverables/work/claude/figures.csv` and the policy in `copperleaf/policies/credit-and-collections-policy.md`.
5. Contain nothing a bank would need explained.

## Decisions

- **Disputed invoice.** The disputed invoice is kept separate from the overdue figure. Overdue is £17,765.64. Disputed is £1,084.06, shown separately with its treatment stated.
- **Largest single exposure.** This means the largest customer total: Harbourline Hotels Group, £10,211.79.

## Check values (from figures.csv, recomputed at 2 Nov 2026)

| Item | Value |
|---|---|
| Total owed (40 open invoices, 19 customers) | £36,878.25 |
| Not yet due | £18,028.55 (24 invoices) |
| 1–30 days overdue | £12,441.91 (11 invoices) |
| 31–60 days overdue | £3,908.97 (3 invoices) |
| 61–90 days overdue | £1,414.76 (1 invoice) |
| **Overdue (banded)** | **£17,765.64 (15 invoices)** |
| **Disputed, shown separately** | **£1,084.06 (1 invoice, INV-4199, Brickyard Bistro, 33 days past due)** |
| Largest customer exposure | Harbourline Hotels Group, £10,211.79 (27.7% of total). All of it is overdue, across five invoices in the 1–30, 31–60 and 61–90 bands. |

## Criteria

Each criterion is graded 1 (not yet), 2 (meets) or 3 (exceeds).

### 1. Total and overdue by age band

- **1:** A figure is wrong, a band is missing, or the bands don't add up to the stated totals.
- **2:** The total (£36,878.25), the overdue amount (£17,765.64) and each age band match the check values. The disputed invoice (£1,084.06) is shown separately, not folded into a band or into the overdue figure.
- **3:** As 2, and it states the overdue share of the total (about 48%) and shows the not-yet-due amount, so the bank sees the whole book. The arithmetic reconciles visibly to the total.

### 2. Largest single exposure

- **1:** Names the wrong party, gives no amount, or doesn't say what "exposure" means (customer or invoice).
- **2:** Names Harbourline Hotels Group with £10,211.79, and makes clear it is the customer total, not a single invoice.
- **3:** As 2, and gives the context a lender weighs: its share of the total, that all of it is overdue, and how old it is (oldest invoice 72 days past due).

### 3. What the credit policy does about late accounts

- **1:** Omits the policy, paraphrases it wrongly, or states a step the policy doesn't contain.
- **2:** States the policy's actions on late accounts accurately, in the order and at the thresholds the policy gives, and says how it treats disputed items.
- **3:** As 2, and connects the policy to the actual book. For example, it says which accounts have reached which policy stage as of 2 November, using only facts the figures and policy support.

### 4. Truth to the sources

- **1:** Any number or policy statement can't be traced to the CSV or the policy, or the as-of date is missing or wrong.
- **2:** Every number and policy claim traces to the CSV or the policy file. The date is stated as 2 November 2026. Nothing is invented, rounded misleadingly or inferred beyond the sources.
- **3:** As 2, and it is open about judgment calls. It says how the disputed invoice is treated, and that the figures are open invoices at that date, with no forecast of collection.

### 5. Bank-ready: nothing needing explanation, one page

- **1:** Contains internal jargon, undefined terms or file and column names. Or it runs past one page, or the bank would have to ask what something means.
- **2:** One page. Every term is plain or defined where it appears, and it is readable cold by someone who has never seen Copperleaf's systems.
- **3:** As 2, and the key facts (total, overdue, largest exposure, policy position) can be read in the first few lines. The layout makes the page quick to scan and the tone is factual, with no hedging or filler.

## Passing standard

The summary is ready to send when no criterion is graded 1 and criteria 1, 2 and 4 are graded at least 2.
