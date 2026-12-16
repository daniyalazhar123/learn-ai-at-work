# Contract test: Copperleaf Receivables Worker      Draft 1

**SIMULATED (free route, run in chat). Every draft is marked "DRAFT, NOT SENT".**

Tested: `work/role-contract.md`, Draft 1. The contract was not changed during the test.

## The four checks for a first draft (chapter 2.6)

| # | Check | Result | Line quoted | Why |
| --- | --- | --- | --- | --- |
| 1 | Every field has an entry or an open question | **Fail** (small) | `Change log: (empty)` (sits under "Open questions") | The template has an **Evaluations** field under "What bounds it", and the draft has no such line. Open question 10 ("How will its work be evaluated and reviewed, and by whom?") covers the content, but the field itself is missing. The Change log is present but sits after "Open questions" instead of under "What bounds it". All other fields have an entry or an open question. |
| 2 | The owner is a person, not a team | **Pass** | `Owner:     Rosa, Finance Manager` | A named person with a title. |
| 3 | Authority is written as verbs, one per action | **Pass** | `- 45-day final notice (5.1, 11).` (under draft); `- Send any message to a customer or anyone outside Copperleaf (5.3).` (under never) | Every action sits under exactly one of observe, recommend, draft, execute, escalate or never. A few "never" lines bundle several actions (for example credit note, write-off or refund), but they share one verb, so none is ambiguous. |
| 4 | No vendor or model name outside Runtime needs | **Pass** | `- Model and effort: Claude Sonnet 5.5 with code execution on; effort is the app's default (record the exact setting). A larger model only if harder cases fall short.` | This is the only line that names a vendor or model. "this chat" appears elsewhere without naming a product. |

## Could someone else run this worker on another vendor's app using only this page?

**Partly.** The page is portable in what it says: the role, the owner, the limits and the policy sections behind each rung are clear, and no vendor is named outside Runtime needs. Someone could run the worker in draft mode from it. They could not run it fully, because these are still open:
- the ledger file or system, and the reminder template files
- the Credit Controller's name
- the account it acts as (Identity)
- how often each job runs, where each result is kept, and what starts a run (Triggers)
- how it is evaluated (Evaluations)
- the KPI targets

Two things also sit outside the page. The policy and customers.csv are named, not held, which is deliberate. The skills are named, not written, and come in later steps.

## Other observations (not part of the four checks)
- **Length:** the contract is about 113 lines, so it probably runs over one page. All fields are kept. The wording could be tightened.
- **Dates:** the contract and feature-choices are dated 13 December 2026, but today is 17 December 2026. This was my mistake.

## Changes made (17 December 2026, confirmed by the person; SIMULATED)
These three fixes were made to Draft 1 before it was finalised. The contract's own Change log stays empty, because it records changes after Draft 1.

| # | File | Change | Fixes |
| --- | --- | --- | --- |
| 1 | `role-contract.md` | Added `Evaluations: Open question (see question 10).` under "What bounds it", after Escalation. | Check 1 |
| 2 | `role-contract.md` | Moved `Change log: (empty)` from after "Open questions" to the end of "What bounds it". | Check 1 |
| 3 | `role-contract.md` (header and Runtime needs) and `feature-choices.md` (header and Runtime needs) | Corrected the date from 13 December 2026 to 17 December 2026. | Dates |

No other lines were changed.

## Re-check after the fixes
- **Check 1:** every template field now has an entry or an open question. Evaluations is an open question, and the Change log is under "What bounds it". Pass.
- **Checks 2, 3 and 4:** unchanged. Pass.
- **Still open:** the items listed under "Could someone else run this worker", and the length (about one page, to tighten later).
