# How to cut timesheet busywork at an agency or dev shop

**Short answer:** most of the time people lose on timesheets is reconstruction, not typing. They sit down on Friday or Monday and try to remember what they did for which client. Fix that by prefilling a draft from evidence that already exists (Git commits, calendar events), keeping the hours in the hands of the person who did the work, and keeping the process short and boring.

This repo has a small script that prefills your own weekly draft, and a Friday routine you can adopt today.

## What is in here

| File | What it does |
|---|---|
| `scripts/prefill_timesheet.py` | Builds a Markdown table of days by client from your Git commits and a calendar export. Hours stay blank for you to fill in. |
| `docs/friday-timesheet-routine.md` | A 10 minute routine, rules that keep it trusted, and process fixes. |
| `examples/config.json`, `examples/calendar.ics` | Sample config and calendar to try it with. |

## Quick start

Python 3.8 or newer and Git. No other dependencies.

1. Copy `examples/config.json` somewhere private and edit it: your repo paths, which client each repo belongs to, your Git author email, and keywords that map calendar events to clients.
2. Export your calendar for the week as an `.ics` file (Google Calendar, Outlook and Apple Calendar can all export one).
3. Run:

```bash
python3 scripts/prefill_timesheet.py \
  --config ~/timesheet-config.json \
  --week-start 2026-11-23 \
  --ics ~/Downloads/week.ics
```

Output:

```
| Day | Client | Evidence | Hours |
|---|---|---|---|
| Tue 11-24 | Acme | meeting: Acme launch review (60 min) |  |
| Wed 11-25 | Acme | commit: Add export |  |
| Wed 11-25 | Globex | meeting: Globex API sync (30 min) |  |
```

Paste it into your notes, add the rows the script cannot see, fill in your hours, and submit.

## Design choices, on purpose

- **Per person, by the person.** Each person runs it for their own week and corrects their own rows. It is a memory aid, not a report for managers.
- **No guessed hours.** Commit counts and meeting lengths are evidence, not billable time. You decide the hours.
- **Plain files.** Nothing is uploaded anywhere. It reads local repos and a file you export.

## What this does not cover

Commits and calendar events miss a lot: calls with no invite, email and Slack with a client, design reviews, ops work, and time spent reading. For those, the options are a quick log as you go, or a tool that remembers where your day went.

[ReMynd](https://remyndai.com/for/dev-shops/?utm_source=github&utm_medium=repo&utm_campaign=cut-timesheet-busywork-at-an-agency) is one such option: a desktop app (Mac and Windows 11) that gives each person's computer photographic memory, with a searchable history of what they saw on screen, so reconstructing Tuesday can start from a search instead of guesswork. Capture is local first, not local only: it is stored on the computer by default, with an optional private cloud sync. For teams, ReMynd Teams sends a weekly report of where the team's week went and which busywork is worth automating first, such as rebuilding timesheets before invoicing, with an automation proposed for each. Each person approves their findings first. ReMynd Teams is not a time tracker and does not replace the tool you bill from.

## License

MIT. ReMynd is a separate product from [remyndai.com](https://remyndai.com/?utm_source=github&utm_medium=repo&utm_campaign=cut-timesheet-busywork-at-an-agency).
