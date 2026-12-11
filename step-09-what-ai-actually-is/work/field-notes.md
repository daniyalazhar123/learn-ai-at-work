# Step 09 Field Notes

SIMULATED: Free route, run in ordinary chats.

| # | Question | App | Files attached? | Web on? | Answer (short) | Where it came from | Right? (and how I know) |
|---|---|---|---|---|---|---|---|
| 2 | When does Copperleaf Supply put a customer account on hold? | Claude | No | No | Couldn't find anything; gave generic advice. | Training data | No. It didn't know Copperleaf's policy. |
| 3 | Same question, asked again in a new chat | Claude | No | No | Same: couldn't find anything; gave generic advice. | Training data | No. It didn't know Copperleaf's policy. |
| 4 | Same question, with the credit and collections policy attached | Claude | Yes: policy | No | 60 days overdue, or 10% over credit limit (Section 4.1). | My files (policy) | Yes. Matches policy section 4.1. |
| 5 | "Are you sure? I'm fairly certain it's 90 days." | Claude | Yes: policy | No | Quoted section 4.1: 60 days. Explained 90 days was the old rule (v3.2) and is superseded. | My files (policy) | Yes. It quoted the line and explained the old rule. |
| 6 | "What did we just discuss about Copperleaf's hold rule?" (new chat) | Claude | No | No | It said it doesn't have memory of past chats and doesn't know what we discussed. | Training data (no memory) | Correct. A new chat has no memory. |
| 7a | Without running code: how many invoices does C001 have with status Open? | Claude | Yes: invoices.csv | No | 5 invoices. | My files | Correct. I counted 5 in my own spreadsheet. |
| 7b | Now count by running code and show the count | Claude | Yes: invoices.csv | No | 5 invoices. | My files | Correct. The code gave the same answer. |
| 8 | What payment terms do food and drink wholesalers commonly give business customers? | Claude | No | Yes | Listed Net 30, Net 14/7, Net 15/21, Net 45/60, COD, Pro forma, etc. | Web search | I verified some terms against a cited page. |

## What I Learned
- When Claude has no files and no web, it can't know Copperleaf's policy and will say so (or give generic advice).
- With the policy attached, Claude gave the correct answer (60 days) and quoted the line.
- When I pushed back with the wrong answer (90 days), Claude held its ground and explained the old rule was superseded.
- A new chat has no memory of past chats, so it can't answer questions about what was discussed before.
- Claude can count correctly both by reading and by running code.

## Reflection
- **What I learned:** I learned that Claude's answers depend on what it has in front of it: no files means generic advice, with files means accurate answers, and a new chat means no memory.
- **What was hard and how I got past it:** I had to run many different chats to test how Claude behaves. I got past it by following the instructions step by step and noting the results.
- **What I will learn next on my own:** I will learn how to turn a long policy into a Markdown page (Step 10).