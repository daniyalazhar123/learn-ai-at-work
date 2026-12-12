# Brief 1: total of all credit limits

**SIMULATED.** Free route: run in a chat, not in a project folder. Nothing was committed or pushed. No customer message is drafted here.

## The brief

```text
From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.
```

## Result

**The total of all credit limits is 198,500.**

Source: the `credit_limit` column of `customers.csv`, all 30 customer rows (C001 to C030), no blanks, no duplicate customer IDs. `customers.csv` is the valid source for credit limits (policy 3.2).

| Rows | Customers | Subtotal |
| --- | --- | --- |
| 1 to 10 | C001 to C010 | 73,500 |
| 11 to 20 | C011 to C020 | 61,000 |
| 21 to 30 | C021 to C030 | 64,000 |
| **All 30** | | **198,500** |

The sum, row by row:

| ID | Customer | Credit limit |
| --- | --- | ---: |
| C001 | Harbourline Hotels Group | 25,000 |
| C002 | Little Fern Café | 2,500 |
| C003 | The Copper Kettle | 3,000 |
| C004 | Brickyard Bistro | 6,000 |
| C005 | Morning Tide Coffee | 2,500 |
| C006 | Olive & Thyme Kitchen | 8,000 |
| C007 | Saltmarsh Inn | 10,000 |
| C008 | Northfield Canteen Services | 12,000 |
| C009 | Pocket Espresso Bar | 1,500 |
| C010 | Riverside Deli | 3,000 |
| C011 | Golden Crust Bakery | 4,000 |
| C012 | Tall Pines Lodge | 9,000 |
| C013 | Mango Street Eatery | 5,000 |
| C014 | Quarry Lane Café | 2,000 |
| C015 | The Lantern Room | 7,000 |
| C016 | Bluebell Tea House | 2,000 |
| C017 | Ember Grill House | 8,000 |
| C018 | Station Square Kiosks | 6,000 |
| C019 | Westgate College Catering | 15,000 |
| C020 | Driftwood Beach Café | 3,000 |
| C021 | Hilltop Golf Club | 6,000 |
| C022 | Sunny Side Diner | 4,000 |
| C023 | The Oak Barrel | 5,000 |
| C024 | Maple Court Care Home | 7,000 |
| C025 | Fig & Honey Patisserie | 3,000 |
| C026 | Corner Cup Coffee Co. | 10,000 |
| C027 | Lakeview Conference Centre | 12,000 |
| C028 | Peppercorn Noodle Bar | 4,000 |
| C029 | Greenway Office Cafés | 9,000 |
| C030 | Seven Bridges Hostel | 4,000 |
| | **Total** | **198,500** |

## The check prompt, and the answers

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the files you named?** Yes. I read `customers.csv` and nothing else for this brief. I did not print the `contact_email` column.
- **Each figure's source:** every figure is a `credit_limit` value from `customers.csv`. The subtotals and the total are my own addition of those values, done in code.
- **Anything a guess?** No. All 30 values were present and numeric. Two things I did decide: I counted every row, including C001 Harbourline Hotels Group, whose status is "Active - under review", because you asked for all customers. I also took the limits as stated, without comparing them to balances.
- **Any file changed that you didn't ask for?** No. The uploaded files were only read. The only file I wrote is this one.

## Your check (to do yourself, not done by me)

- [ ] Re-add one block of ten yourself and compare it with its subtotal above.
- [ ] Open `customers.csv` and compare at least one row with the table above.
- [ ] One total and one source row recorded here:
