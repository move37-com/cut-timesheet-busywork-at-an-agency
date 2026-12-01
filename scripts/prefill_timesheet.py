#!/usr/bin/env python3
"""Prefill YOUR OWN weekly timesheet draft from your Git commits and calendar.

This is a memory aid for the person who owns the timesheet. Each person runs it
for themselves, corrects the rows, and submits. It is not a report for managers.

Inputs (all optional, use what you have):
  - Local Git repositories, mapped to clients in a JSON config.
  - A calendar export (.ics), with meetings mapped to clients by keyword.

Usage:
  python3 prefill_timesheet.py --config examples/config.json --week-start 2026-11-23
  python3 prefill_timesheet.py --config examples/config.json --week-start 2026-11-23 --ics my-calendar.ics

Output: a Markdown table of days by client with the evidence, and blank "hours"
cells for you to fill in. Hours are never guessed.
Standard library only. Python 3.8+.
"""
import argparse
import json
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta


def git_commits(repo, author, start, end):
    """Return [(date, subject)] for commits by `author` in [start, end)."""
    cmd = [
        "git", "-C", repo, "log", "--all", "--no-merges",
        "--since", start.isoformat(), "--until", end.isoformat(),
        "--date=short", "--pretty=format:%ad\t%s",
    ]
    if author:
        cmd += ["--author", author]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"warning: could not read {repo}: {exc}", file=sys.stderr)
        return []
    rows = []
    for line in out.splitlines():
        if "\t" in line:
            d, subject = line.split("\t", 1)
            rows.append((date.fromisoformat(d), subject))
    return rows


def unfold(lines):
    """Join folded ICS lines."""
    out = []
    for line in lines:
        if line[:1] in (" ", "\t") and out:
            out[-1] += line[1:]
        else:
            out.append(line)
    return out


def parse_ics_time(value):
    value = value.strip().rstrip("Z")
    if "T" in value:
        return datetime.strptime(value, "%Y%m%dT%H%M%S")
    return datetime.strptime(value, "%Y%m%d")


def ics_events(path):
    """Return [(start_datetime, minutes, summary)]. Simple, non-recurring events."""
    with open(path, encoding="utf-8") as fh:
        lines = unfold(fh.read().splitlines())
    events, cur = [], None
    for line in lines:
        if line == "BEGIN:VEVENT":
            cur = {}
        elif line == "END:VEVENT" and cur is not None:
            if "start" in cur and "end" in cur:
                minutes = int((cur["end"] - cur["start"]).total_seconds() // 60)
                events.append((cur["start"], minutes, cur.get("summary", "")))
            cur = None
        elif cur is not None:
            key, _, value = line.partition(":")
            name = key.split(";")[0]
            if name == "DTSTART":
                cur["start"] = parse_ics_time(value)
            elif name == "DTEND":
                cur["end"] = parse_ics_time(value)
            elif name == "SUMMARY":
                cur["summary"] = value
    return events


def client_for(text, keywords):
    low = text.lower()
    for client, words in keywords.items():
        if any(w.lower() in low for w in words):
            return client
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--config", required=True)
    p.add_argument("--week-start", required=True, help="Monday of the week, YYYY-MM-DD")
    p.add_argument("--ics", help="calendar export (.ics)")
    args = p.parse_args()

    cfg = json.load(open(args.config, encoding="utf-8"))
    start = date.fromisoformat(args.week_start)
    end = start + timedelta(days=7)

    evidence = defaultdict(lambda: defaultdict(list))  # client -> day -> [text]
    for repo in cfg.get("repos", []):
        for d, subject in git_commits(repo["path"], cfg.get("git_author"), start, end):
            evidence[repo["client"]][d].append(f"commit: {subject}")

    if args.ics:
        keywords = cfg.get("meeting_keywords", {})
        for s, minutes, summary in ics_events(args.ics):
            if not (start <= s.date() < end):
                continue
            client = client_for(summary, keywords) or "Unassigned"
            evidence[client][s.date()].append(f"meeting: {summary} ({minutes} min)")

    print(f"# Timesheet draft, week of {start.isoformat()}")
    print()
    print("Draft for you to correct. Hours are blank on purpose: you know them, the script does not.")
    print()
    print("| Day | Client | Evidence | Hours |")
    print("|---|---|---|---|")
    for client in sorted(evidence):
        for d in sorted(evidence[client]):
            items = evidence[client][d]
            shown = "; ".join(items[:4])
            if len(items) > 4:
                shown += f"; and {len(items) - 4} more"
            print(f"| {d.strftime('%a %m-%d')} | {client} | {shown.replace('|', '/')} |  |")
    if not evidence:
        print("| (no evidence found) | | | |")
    print()
    print("Missing from this draft: calls without a calendar event, email, Slack, design and ops work.")
    print("Add those rows by hand.")


if __name__ == "__main__":
    main()
