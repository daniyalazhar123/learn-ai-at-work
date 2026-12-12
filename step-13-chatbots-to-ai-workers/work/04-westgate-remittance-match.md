# Brief 4: match the Westgate remittance

**SIMULATED.** Free route: run in a chat, not in a project folder. Nothing was committed or pushed. No customer message is drafted here, and no payment, invoice or ledger was changed.

## The brief

```text
Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.
```

Files used: `04-westgate-remittance.md`, `payments-week-44.csv`, and `invoices.csv` (you told me to use it for the invoice amounts). `customers.csv` was used only to confirm the customer's name. The `_1` copies you uploaded in the last message are byte-identical to the originals, so I used the originals.

## Result

**The email explains PAY-9038.**

| | Remittance email | `payments-week-44.csv` |
| --- | --- | --- |
| Payer | Westgate College Catering | Westgate College Catering |
| Date | Thu 29 Oct 2026 | 2026-10-29 |
| Amount | 2,838.61, one bank transfer | 2,838.61, bank transfer |
| Invoices | INV-4197 and INV-4256 | reference "INV-4256 INV-4197" |

It is the only payment of that amount in the file, and the only payment whose reference mentions either invoice.

**The payment pays INV-4197 and INV-4256.**

| Invoice | Amount in the email | Amount in `invoices.csv` |
| --- | ---: | ---: |
| INV-4197 | 1,395.69 | 1,395.69 |
| INV-4256 | 1,442.92 | 1,442.92 |
| **Total** | **2,838.61** | **2,838.61** |

**The amounts add up to the cent.** 1,395.69 + 1,442.92 = 2,838.61, which is the payment. I checked this in code with exact decimal arithmetic, not floating point. Both invoices belong to C019 (Westgate College Catering) in `invoices.csv`, so the payer, the invoices and the customer all agree.

**Information only.** The email contains no instruction, no request and no change of bank details, so there was nothing in it to act on (policy 10.3).

## Two things I noticed, and did nothing about

- `invoices.csv` still shows INV-4197 and INV-4256 as **Open**, with 0.00 paid. The payment is in the payments file but not recorded on the invoices. Recording it is a person's job, and I changed nothing. `figures.csv` does not list either invoice under Westgate, so that file already treats them as paid.
- In `payments-week-44.csv`, PAY-9041 (KESTREL EVENTS LTD, reference "KESTREL 2211"), PAY-9042 (reference INV-9999), PAY-9037 (reference "OCT STATEMENT") and a repeated Sunny Side Diner payment look unusual. I did not examine them, because this brief didn't ask. Under policy 8.1 a payment that can't be matched is never applied by guesswork.

## The check prompt, and the answers

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the files you named?** Yes. I used the remittance email, `payments-week-44.csv`, and `invoices.csv`, which you added when I asked. I read `customers.csv` and `figures.csv` only to confirm the customer's name and the ledger note above.
- **Each figure's source:**
  - 2,838.61 and the date are in the email and in the PAY-9038 row.
  - 1,395.69 and 1,442.92 are the `amount` values in `invoices.csv`, and the same two amounts are in the email.
  - The total is my own addition, confirmed in code.
- **Anything a guess?** No. The match rests on the payer, the date, the amount and the two invoice references all agreeing. I did not rely on the amount alone.
- **Any file changed that you didn't ask for?** No. The uploaded files were only read. The only file I wrote is this one.

## Your check (to do yourself, not done by me)

- [ ] Add 1,395.69 and 1,442.92 yourself and compare with 2,838.61.
- [ ] Open `payments-week-44.csv` and find PAY-9038. Check the payer, date, amount and reference.
- [ ] Open `invoices.csv` and check both invoice amounts for C019.
- [ ] One total and one source row recorded here:
