# Brief 2: overdue sheet for Ben

**SIMULATED.** Free route: run in a chat, not in a project folder. Nothing was committed or pushed. No customer message is drafted here.

## The brief

```text
From step-02-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.
```

I used the `figures.csv` you uploaded to this chat, not a copy from your step-02 folder.

## Result: `02-overdue.xlsx`

Two sheets: **Overdue** (the list for Ben) and **figures (source)** (`figures.csv` copied unchanged). The totals are formulas that read the source sheet, so they update if the source rows change. Recalculated with 42 formulas and 0 errors.

| ID | Customer | Balance | Overdue | Oldest days | Disputed |
| --- | --- | ---: | ---: | ---: | ---: |
| C001 | Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 | |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 | |
| C004 | Brickyard Bistro | 1,880.25 | 1,084.06 | 33 | 1,084.06 |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 | |
| C010 | Riverside Deli | 1,144.43 | 495.46 | 17 | |
| C024 | Maple Court Care Home | 2,417.84 | 1,487.44 | 16 | |
| C019 | Westgate College Catering | 4,699.53 | 3,978.99 | 15 | |
| C025 | Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 | |
| C005 | Morning Tide Coffee | 1,539.89 | 202.72 | 5 | |
| | **Total, nine customers** | **23,890.12** | **18,849.70** | | **1,084.06** |
| | **Overdue excluding disputed** | | **17,765.64** | | |

**One decision for you.** The sheet lists nine customers, because Brickyard Bistro's INV-4199 (1,084.06) is past due but marked Disputed in `figures.csv`. You asked for every customer with an overdue invoice, so I kept it in and showed it in its own column, with a second total that leaves it out. That second total covers eight customers. Reminders stop on a disputed invoice (policy 6.2), so use that line for chasing. If step 02 listed eight customers, compare it with that line and not with the nine-customer total. I don't have your step-02 sheet, so I could not compare them.

## The check prompt, and the answers

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the files you named?** Yes. I read `figures.csv` and nothing else for this brief. I did not use `invoices.csv`, and `figures.csv` has no contact details.
- **Each figure's source:**
  - Balance = the sum of `amount_open` for that customer across all its rows in `figures.csv`.
  - Overdue amount = the same sum, for rows where `days_overdue` is above 0.
  - Oldest days overdue = the largest `days_overdue` for that customer.
  - The totals add up the columns above them.
  - I also recomputed every figure from the CSV in code and they match the workbook.
- **Anything a guess?**
  - Balance covers only the invoices `figures.csv` lists. If the file leaves out something the customer owes, the balance is short by that amount.
  - The file doesn't say what date its days overdue are measured on. INV-4245 is due 31 October and shows 2 days overdue, so I read the date as 2 November 2026. I didn't recalculate any days.
  - Treating the disputed invoice as overdue and showing it separately is my decision, explained above.
- **Any file changed that you didn't ask for?** No. The uploaded files were only read. I wrote `02-overdue.xlsx` and this notes file.

## Your check (to do yourself, not done by me)

- [ ] Re-add one column or one customer's invoices from `figures.csv` and compare with the sheet.
- [ ] Open `figures.csv` and compare at least one customer's row with the sheet.
- [ ] Compare with your step-02 sheet.
- [ ] One total and one source row recorded here:
