# Step 07: Month-End Setup - Notes

## Route
Free route (simulated run)

## Model Used
Claude Sonnet (default on free plan)

## What I Built
- `instructions.md`: The standing instructions for the month-end report.
- `build_report.py`: The script that builds the report from `figures.csv` and `corrections.csv`.
- `copperleaf-month-end/SKILL.md`: The skill that runs the report with the standing instructions.
- `corrections.csv`: Rosa's confirmed payment corrections (PAY-9035, PAY-9036, PAY-9038).
- `october-report.md`: The October report for 2026-11-02.
- `test-and-approval.md`: The test log and approval block.

## What I Checked
- The report total is **£36,878.25**, which matches Step 02 exactly.
- All age bands match Step 02: Not yet due 18,028.55; 1-30 days 12,441.91; 31-60 days 3,908.97; 61-90 days 1,414.76; Over 90 days 0.00; Disputed 1,084.06.
- The unallocated total is **2,413.22**, which matches the bootcamp's answer key.
- PAY-9037 was left out because Ben has not confirmed it with Riverside Deli.
- The 120.00 excess from PAY-9036 is still unallocated and needs the Credit Controller to contact Station Square Kiosks.

## What the Simulated Run Remembered and Didn't
- **Remembered:** The standing instructions, the corrections file, and the skill. Every run starts fresh but reads these files.
- **Didn't Remember:** The previous run's chat history, the exact time of the run, or any temporary context.

## Reflection
- **What I learned:** How to set up a repeatable month-end report using a script, a skill, and a corrections file. I learned that the report must tie back to the checked figures, and that every payment correction needs a named approval.
- **What was hard and how I got past it:** The first run's total was wrong (40,048.40) because Rosa's decisions weren't in `my-checks.md`. I added them to `corrections.csv` and reran the report, and it then matched Step 02 exactly.
- **What I will learn next on my own:** How to set up a scheduled task (Step 08) and how to use the 4Ds (Step 11).