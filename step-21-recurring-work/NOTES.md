# Step 21 notes: recurring work

**SIMULATED (free route).**

## What the runs showed

- **Monday report (as of 2 November):** 40 open invoices, 36,878.25, agreeing with my step 2 figures. 17,765.64 overdue and not disputed. C001 meets the hold trigger. Nothing sent, posted or allocated.
- **Payment check (3 November):** PAY-9043 (1,414.76) held as unallocated, INV-4141 named only as a candidate, listed for Ben.
- **Gap found:** the Monday run used `corrections.csv`, which its job sheet does not list.
- **Reviews:** Claude's pre-checks pass. Ben's check is pending. The case-file write-back was not checked by the reviewer.

## The three new documents

- `initiative.md`: what the worker may do unasked. Nothing is executed on initiative.
- `note-for-the-team.md`: one page for Rosa and Ben on what runs, who checks and how a failure shows.
- `get-paid-faster-plan.md`: three actions for Amira. Her agreement to the question is pending.

## How the runs started

Both by hand (free route). The payment check used `inbox/payments-2026-11-03.csv`. There is no scheduled task to keep on or pause. I did not do the optional ChatGPT part.

## Prompts

Prompts I sent in the working chat, main wording:

1. "Please read step-21-recurring-work/README.md and tell me what I need to do first. Don't change anything yet."
2. "Please proceed with instruction 2: write the delegation map."
3. "Please proceed with instruction 3: write the two job sheets (`jobs/monday-report.md` and `jobs/payment-check.md`) and the case file."
4. "Please update the case file to remove the assumption that PAY-9037 is confirmed."
5. "I have committed the job sheets and case file. Please proceed with the Monday run and payment check run."
6. "Please check them against the review contracts and proceed with instruction 7 (initiative.md), instruction 8 (note-for-the-team.md), and instruction 9 (get-paid-faster-plan.md)."
7. "Please update `role-contract.md` to Draft 8 with the new recurring work (Monday report and payment check), the initiative rules, and the change log line."
8. "Please write `NOTES.md` for Step 21."

## Prompts and outputs I changed

- Prompt 4 corrected the case file: `corrections.csv` confirms PAY-9035, PAY-9036 and PAY-9038, not PAY-9037, so INV-4220 stays open.
- Prompt 3 used `payment-check.md`; the README name is `unmatched-payment-check.md`.

## Time

About 8 hours.

## Check yourself

| Exam domain | Score | Sections to re-read (if under 70%) |
| --- | --- | --- |
| 1. Task definition and prompting | 75% | — |
| 2. Output evaluation and quality control | 80% | — |
| 3. Capability, model and context selection | 70% | — |
| 4. Workflow design and integration | 75% | — |
| 5. Configuration and knowledge management | 80% | — |
| 6. Responsible use, data protection and governance | 85% | — |

## Reflection

- **Learned:** recurring work needs a named checker and a way to notice a run that never happened.
- **Hard, and how I got past it:** telling a matching amount from a confirmed payment; I checked `corrections.csv` and left PAY-9037 unallocated.
- **Next:** time the work by hand and with the worker, to replace the estimated baseline with a measured one.