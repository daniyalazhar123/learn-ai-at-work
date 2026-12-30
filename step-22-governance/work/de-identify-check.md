# De-identification check (SIMULATED)

Source: `customers_1.csv` (original unchanged). Output: `de-identified/customers-for-analysis.csv`, 30 rows.

| Removed | Why |
|---|---|
| name | Identifies the company. Not needed; `customer_id` does the job (data minimisation; 10.2 itself names contact names) |
| contact_role | Contact information, not needed (10.1, 10.2) |
| contact_email | Contact detail, confidential and not needed (10.1, 10.2) |

Kept: customer_id, type, credit_limit, payment_terms_days, account_status.

**Checked by script:** no `@` and none of the 30 company names in the output. **Your check:** open the file yourself.

**Limits**
- This is **pseudonymised, not anonymous**: Copperleaf can link `customer_id` back. Treat it as confidential.
- Some types occur once (Hotel group, Kiosk chain, Pub and others), and one limit of 25,000 is unique. Someone who knows Copperleaf's customers could recognise them. Group or drop `type` if the analysis does not need it.
- **This file alone cannot show payment behaviour.** It can be joined by `customer_id` to invoice data. Payment files must first lose `payer_name` and have references checked, using the matches to customer numbers.
