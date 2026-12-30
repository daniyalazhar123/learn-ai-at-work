# Receivables worker: note for Rosa and Ben

**SIMULATED. DRAFT, NOT SENT.** The worker is an AI assistant that prepares reports and drafts. People decide, post and send.

**1. What runs, and when** (on the free route a person starts each one)

| Job | Ben starts it | Result |
| --- | --- | --- |
| Monday report | Mondays 7:00 | `runs/monday-report/` |
| Payment check | The day a payments file lands in `inbox/` | `runs/payment-check/` |

**To run one:** open a new chat, attach the job sheet and every file under "Read first", and ask it to do that job exactly as written. Save the result and the updated case file.

**2. What it reads:** the case file, brief, Authority Envelope, the five `ksor` rules, policy 4.0, ledger, customer list and payments files. It knows only what is attached.

**3. What it never does:** send a message, pay, refund, delete, post or allocate a payment, change a record, or approve anything.

**4. What a person still checks**

| Who | What | By when |
| --- | --- | --- |
| Ben | Monday report | Monday 12:00 |
| Ben | Payment check | End of the day the file arrives |
| Ben | Contact about an unmatched payment | Within 5 working days |
| Rosa | Holds, orders over limit, final notices, refunds | Holds and orders: same day Ben raises them (proposed) |
| Amira | Decisions above Rosa's limits (policy 11) | When Rosa sends them |

No backup for Ben is named yet.

**5. How we will know it failed:** Ben looks for the Monday report at 9:00, and checks at 16:00 that every inbox file has a result. If one is missing or says STOPPED, he does the check by hand and tells Rosa. A tidy report can still be wrong, so the checks above stay.

**6. What it is worth:** time saved is **not measured**. The hand-work figure of about 200 minutes a week is an estimate. In one simulated run each: the report's 40 open invoices matched the checked figures, and the new payment was held for Ben, not allocated.

**Who may ask it for what**

| Request | Who may ask | Who checks or decides |
| --- | --- | --- |
| Look something up | Ben, Rosa, Amira | The person asking checks the source |
| Draft a reminder or reply | Ben, Rosa | Ben before sending; Rosa for final notices, disputes and payment plans |
| Propose a hold | Ben | Rosa approves |
| Approve, send, pay or change | Nobody can ask it | The person named in policy 11 |

The worker acts for Rosa. If two requests clash, it does the one that changes less and tells Rosa.
