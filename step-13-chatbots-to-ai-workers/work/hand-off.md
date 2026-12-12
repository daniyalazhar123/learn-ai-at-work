# Hand-off: brief 3, what falls due this week

**SIMULATED: not run unattended.** Free route: no cloud project, no scheduled task, no commit or push. I was present while it ran, so this tests whether the instruction is complete on its own, not whether it runs without anyone watching.

## How I handed it off

I gave the complete instruction below to a fresh, ordinary chat with no other context, and attached only `figures.csv`. I then saved its result myself as `work/hand-off-result.md`.

```text
This is a receivables job for Copperleaf Supply, a fictional company. I have attached figures.csv, a list of invoices that are still open. Its columns are invoice_no, customer_id, customer, invoice_date, due_date, amount_open, days_overdue and age_band.

Task: list every open invoice that falls due from Monday 2 November 2026 to Friday 6 November 2026, with both days included. For each invoice give the invoice number, the customer, the amount still open (the amount_open column) and the due date. Then give the total of those amounts.

Rules:
- Use only the attached figures.csv. If the file is missing, or a column I named is not there, say so and stop. Do not guess.
- Send nothing to anyone: no email, no message, no customer contact. Do not pay, refund, change or delete anything.
- Do not commit or push anything.
- Write the result as a file called hand-off-result.md that I can download. Its first line must be: SIMULATED: not run unattended. Then give the list and the total. At the end, say which file and which columns you used, and whether anything was a guess.
- Also show the same result in the chat.
```

## Where it ran, and how long it took

- App and chat: a fresh, ordinary chat with no other context, with `figures.csv` attached. This is not a scheduled task and not a cloud run.
- Date and time started, and how long until the result: (to fill in: I was not told)
- Anything it asked me or got wrong on the way: (to fill in)

## What came back

As you reported it, the fresh chat listed two invoices:

| Invoice | Amount still open |
| --- | ---: |
| INV-4247 | 50.50 |
| INV-4251 | 818.52 |
| **Total** | **869.02** |

## Did its result match my brief 3?

My brief 3 result is in `work/briefs/03-due-this-week.md`: INV-4247 (Bluebell Tea House, 50.50, due Wed 4 Nov), INV-4251 (Corner Cup Coffee Co., 818.52, due Fri 6 Nov), total 869.02.

**Yes, on what was reported to me: the same two invoices, the same two amounts and the same total, and no other invoices.** 50.50 + 818.52 = 869.02 in both.

I have not seen `hand-off-result.md` itself. I was told the invoice numbers, amounts and total, so these points are still to be checked against the file:

- [x] The same invoices, and no others (as reported)
- [ ] The same customer and due date on each row (not reported to me)
- [x] The same total (as reported)
- [ ] The first line of the file is "SIMULATED: not run unattended"
- [ ] It said which file and columns it used, and whether anything was a guess
- [ ] It sent, changed and deleted nothing. Check this in the chat: it should have written only the result file.
- Verdict, in my own words: 

**What this shows, and what it doesn't.** The instruction was complete on its own: a chat with no other context, given only the file, got the same answer. It does not show unattended running. I was present, nothing was scheduled, and nothing ran while I was away.
