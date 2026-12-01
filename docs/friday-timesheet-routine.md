# Friday timesheet routine (10 minutes per person)

1. **Run the prefill** for your own week: `python3 scripts/prefill_timesheet.py --config config.json --week-start <Monday> --ics calendar.ics`.
2. **Add what the script cannot see:** calls with no calendar event, email and Slack threads, design review, ops and deploy work. Scan your sent mail and your chat for the week.
3. **Fill in hours yourself.** Round to the increment your invoicing uses (15 minutes is common).
4. **Check each client row against the scope:** is this work billable, included, or out of scope? Flag out-of-scope work for the project lead.
5. **Submit.** Nobody edits another person's rows. If a lead has a question, they ask the person.

## Rules that keep it trusted

- The prefill is for the person who did the work. It is not shared up the chain.
- Hours are always typed by the person. The script never guesses them.
- If someone's draft is empty or wrong, the fix is a conversation, not a tool.
- Keep the config file in your own home folder, not in a shared repo.

## Fixing the process, not just the Friday scramble

- **Log as you go for the two or three biggest clients.** A one-line note after each block is cheaper than reconstructing on Friday.
- **Make client codes short and fixed.** Free-text project names are the main reason timesheets take 15 minutes instead of 5.
- **Bill from one place.** If hours live in three tools, the busywork is the reconciliation.
- **Measure the cost once.** Ask five people how long Friday takes. Multiply by the number of billable people and 52. That number tells you whether this is worth fixing this quarter.
