**DRAFT, NOT SENT. SIMULATED** (free route, written in a chat; nothing was committed, pushed or sent).

# Note for Rosa: what the four briefs found

Rosa,

Here is what the four briefs found. Each figure names the file it came from, and a person checked each total.

1. **Credit limits.** The 30 customers' limits add up to **198,500** (`customers.csv`, the `credit_limit` column; policy 3.2 makes this the valid source).

2. **Overdue.** Nine customers have an overdue invoice, **18,849.70** in all (`figures.csv`, rows with days overdue above 0). One invoice, INV-4199 (Brickyard Bistro, 1,084.06), is disputed. Without it, **17,765.64** is overdue across eight customers, which is the amount to chase (policy 6.2). The days overdue are as the file gives them, which I read as being as of 2 November 2026.

3. **Due 2 to 6 November.** Two invoices fall due: INV-4247 (Bluebell Tea House, 50.50) and INV-4251 (Corner Cup Coffee Co., 818.52), **869.02** in all (`figures.csv`). The amounts are what is still open on each invoice.

4. **Westgate remittance.** The email (`04-westgate-remittance.md`) explains PAY-9038, 2,838.61 received on 29 October (`payments-week-44.csv`). It pays INV-4197 (1,395.69) and INV-4256 (1,442.92), which add up to the cent (`invoices.csv`).

**For you to decide or do** (I changed nothing):

- Harbourline's INV-4141 is 72 days overdue, past the 60-day trigger in policy 4.1. A hold is your decision to approve (4.3).
- `invoices.csv` still shows both Westgate invoices as Open. The payment needs recording by a person.
- A few other payments in the week look unusual (PAY-9037, PAY-9041, PAY-9042 and a repeated Sunny Side Diner payment). I did not look into them, and policy 8.1 says such payments are never applied by guesswork.

The brief files are in `work/briefs/`, one for each of the four briefs.
