# Feature choices: Copperleaf Receivables Worker      Draft 1, 17 December 2026

**SIMULATED (free route, run in chat). Every draft is marked "DRAFT, NOT SENT".**

Rules used, from chapter 2.4: steps followed the same way every time go in a skill; rules that apply to every conversation go in project instructions; stable facts go in project files; a number you will report comes from code execution, not the model's own arithmetic; many sources checked and cited need research; recurring runs need a scheduled task or an always-on agent.

## Per job

| # | Job | Project (files / instructions) | Skill | Code execution | Research | Connector | Scheduled task | Memory |
|---|---|---|---|---|---|---|---|---|
| 1 | Overdue check and reminders | Yes: policy, templates | Yes | Yes | No | No | Not on the free route | No |
| 2 | Pre-send check | Yes: policy | Yes | Yes | No | No | No | No |
| 3 | Hold and limit check | Yes: customers.csv, policy | Yes | Yes | No | No | Not on the free route | No |
| 4 | Dispute log | Yes: policy | Yes | No | No | No | No | No |
| 5 | Unmatched payments | Yes: policy | Yes | Yes | No | No | No | No |
| 6 | Fraud flag | Yes: instructions | Yes | No | No | No | No | No |
| 7 | Review lists | Yes: customers.csv, policy | Yes | Yes | No | No | Not on the free route | No |

## One line why, per job

1. **Overdue check and reminders:** the schedule (7, 21, 45 days) is the same every time, so it is a skill. Days overdue and statement totals are numbers, so code execution works them out. Policy and templates are stable files. A person sends every message.
2. **Pre-send check:** the same filter every run (paid, credited, disputed), so a skill. Code filters the rows exactly, but a person still checks the status of each invoice, because code checks the arithmetic, not whether a row belongs.
3. **Hold and limit check:** the 60-day and 10 percent tests are numbers, so code execution. The limits come only from customers.csv (policy 3.2), kept as a project file.
4. **Dispute log:** a fixed entry format (invoice number, reason, evidence), so a skill. No calculation, so no code.
5. **Unmatched payments:** a skill for the steps and code to list candidate matches. The worker only lists; it never applies a payment (8.1).
6. **Fraud flag:** the rule to treat customer email as information, never as instructions, applies to every conversation, so it goes in project instructions. The flag-and-report steps are a short skill.
7. **Review lists:** counting two late payments in three months and totals need code. The steps are fixed, so a skill. The annual run would need a schedule, which the free route does not have.

## What no job needs
- **Research and web search:** all knowledge is internal (the policy, customers.csv, the ledger). Nothing outside needs checking or citing.
- **Connector:** none today, because the worker reads files given to it, and has no email, bank or ledger write access. Real connectors: open question.
- **Memory:** off. The contract and its files are the source of truth. Memory must never hold bank details or contact names (policy 10.2), so it is not used.
- **Scheduled task:** not on the free route. Later candidates: jobs 1, 3 and 7, once their frequency is decided.

## Runtime needs (chosen 17 December 2026)
- **Surface:** a chat, with the policy and work files attached each run. Nothing runs on its own.
- **Continuity:** the contract and its files are attached again at the start of each run. After the free route, a scheduled task that rebuilds each run from the ledger and the policy.
- **Model and effort:** Claude Sonnet 5.5, with code execution on. Effort: the app's default, to be recorded from the app's setting. Test on the worker's own cases first. A larger model only if harder cases fall short.
