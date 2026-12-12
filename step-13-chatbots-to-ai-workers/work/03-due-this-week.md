# Brief 3: what falls due this week

**SIMULATED.** Free route: run in a chat, not in a project folder. Nothing was committed or pushed. No customer message is drafted here.

## The brief

```text
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
```

## Result

Two open invoices fall due from Monday 2 to Friday 6 November 2026 (I checked that 2 November 2026 is a Monday and 6 November a Friday):

| Invoice | Customer | Amount still open | Due date |
| --- | --- | ---: | --- |
| INV-4247 | Bluebell Tea House (C016) | 50.50 | Wed 4 Nov 2026 |
| INV-4251 | Corner Cup Coffee Co. (C026) | 818.52 | Fri 6 Nov 2026 |
| | **Total** | **869.02** | |

Source: the rows of `figures.csv` whose `due_date` is from 2026-11-02 to 2026-11-06, both days included. The amount is the `amount_open` column. Both rows are marked "Not yet due".

Nothing else in the file falls in that window. The nearest due dates outside it are INV-4245 (Fig & Honey Patisserie, due Sat 31 October, already overdue) and INV-4262 (The Lantern Room, due 12 November).

## The check prompt, and the answers

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the files you named?** Yes. I read `figures.csv` and nothing else for this brief.
- **Each figure's source:**
  - Every amount is the `amount_open` value on its row of `figures.csv`.
  - Every due date is the `due_date` value on that row.
  - The total, 50.50 + 818.52 = 869.02, is my own addition.
  - I also filtered the file in code and got the same two rows.
- **Anything a guess?**
  - The amounts are what is still open on each invoice. `figures.csv` doesn't show an invoice's original amount, so if an invoice was part paid, the original is higher than what is listed here. I didn't use `invoices.csv` to find out, because you didn't name it.
  - I took "falls due from Monday 2 to Friday 6 November" to include both end days.
- **Any file changed that you didn't ask for?** No. The uploaded files were only read. The only file I wrote is this one.

## Your check (to do yourself, not done by me)

- [ ] Add the two amounts yourself and compare with the total.
- [ ] Open `figures.csv` and find INV-4247 and INV-4251. Check the customer, the amount and the due date on each row.
- [ ] Keep this result. The hand-off in instruction 5 is checked against it.
- [ ] One total and one source row recorded here:
