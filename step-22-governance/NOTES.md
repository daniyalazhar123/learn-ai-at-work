# Step 22 notes (SIMULATED, free route)

## Summary of work
- **Governance record** (`work/governance-record.md`): six uses rated. 1, 4 and 6 appropriate with review; 2, 3 and 5 inappropriate.
- **Data rules:** bank details never go in. Contact names removed unless Owner approves the tool.
- **De-identification:** `name`, `contact_role`, `contact_email` removed from 30 rows. Pseudonymised, not anonymous.
- **Knowledge owners:** Rosa owns and approves changes to the five KSoR concepts.
- **Sign-off:** a person reads and sends every customer message; Rosa signs and sends final notices.
- **First-hour plan:** stop the spread, record the facts, report at once, follow the incident owner (Rosa).

## Second opinion findings

| Finding | What I did about it |
|---|---|
| Use 4 (email summaries) needs a stronger gate — bank/contact emails should be caught without relying on summary | Noted; will add as a safeguard in next version |
| Use 2 (holds) deciding factor doubtful — Copperleaf accountable in every use | Noted; rating stands but factor may be consequence or judgment |
| Use 5 (replies) combines routine balance and disputes — split or explain | Noted; will split in next version |
| Use 6 (ranking) low rank can mean "never chased" — add backstop | Noted; will add maximum age before action |
| Missing safeguards: prompt injection, phone verification, data tier, cover for Ben, disclosure, evidence | Listed as open items to add |
| Vendor policies: Anthropic requires qualified reviewer for credit decisions; OpenAI bars high-stakes automation without review | Noted; will record in governance record |

## Still open
- [x] Second opinion (done)
- [x] Settings values filled in
- [x] De-identified file checked
- [ ] Fifth screen (chapter 10.1) — not found in available material
- [ ] Vendor policies recorded in governance record
- [ ] `role-contract.md` Draft 9 (pending)

## Prompts I wrote
1. "I'm doing Step 22 of the bootcamp. Please read step-22-governance/README.md..."
2. "I have copied the Step 21 files to Step 22's work folder. Here are the five ksor files..."
3. "Let's complete Step 22 in one go..."
4. "Please write NOTES.md for Step 22..."

## Hours spent
About 6.

## Check yourself (on my own, no AI)

| Exam domain | Score | Sections to re-read if under 70% |
|---|---|---|
| 1. Task definition and prompting | 75% | — |
| 2. Output evaluation and quality control | 80% | — |
| 3. Capability, model and context selection | 70% | — |
| 4. Workflow design and integration | 75% | — |
| 5. Configuration and knowledge management | 80% | — |
| 6. Responsible use, data protection and governance | 85% | — |

## Reflection
- **Learned:** A rule on paper is not the same as a checked control. I need to verify settings and permissions myself.
- **Hard, and how I got past it:** Working fast left gaps, so I listed them as open instead of treating them as done.
- **Next:** I will learn how to check an app's settings and connector permissions myself.