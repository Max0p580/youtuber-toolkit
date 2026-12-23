#!/usr/bin/env python3
"""Generate a 7-day YouTube posting schedule as a markdown table. Stdlib only.

Defaults match a Shorts-heavy anime channel: 2 Shorts/day at 12:30 + 18:30 IST,
long-form at 17:00 IST on Tue/Fri/Sun. Override with flags.

Example:
    python3 tools/schedule_planner.py --series "Seat Zero" --start-episode 5
    python3 tools/schedule_planner.py --start 2026-12-28 --shorts-times 12:30,18:30
"""
import argparse
import datetime as dt

LONG_FORM_DAYS = {1, 4, 6}  # Tue, Fri, Sun (Mon=0)


def main() -> None:
    p = argparse.ArgumentParser(description="7-day posting schedule planner")
    p.add_argument("--series", default="Seat Zero")
    p.add_argument("--start-episode", type=int, default=1)
    p.add_argument("--start", default=None, help="Start date YYYY-MM-DD (default: next Monday)")
    p.add_argument("--shorts-times", default="12:30,18:30", help="Comma-separated IST times")
    p.add_argument("--long-form-time", default="17:00")
    p.add_argument("--long-form-title", default="Long-form episode")
    args = p.parse_args()

    if args.start:
        start = dt.date.fromisoformat(args.start)
    else:
        today = dt.date.today()
        start = today + dt.timedelta(days=(7 - today.weekday()) % 7 or 7)

    times = [t.strip() for t in args.shorts_times.split(",") if t.strip()]
    ep = args.start_episode

    print(f"# 7-Day Schedule — {args.series} (from {start.isoformat()}, IST)\n")
    print("| Day | Date | Time (IST) | Format | Content |")
    print("|---|---|---|---|---|")
    for i in range(7):
        day = start + dt.timedelta(days=i)
        for t in times:
            print(f"| {day:%a} | {day:%d %b} | {t} | Short | {args.series} Ep.{ep} |")
            ep += 1
        if day.weekday() in LONG_FORM_DAYS:
            print(f"| {day:%a} | {day:%d %b} | {args.long_form_time} | Long-form | {args.long_form_title} |")
    print(f"\nTotal: {len(times) * 7} Shorts + {len(LONG_FORM_DAYS)} long-form. "
          "Bank episodes ahead so a missed generation day never breaks the streak.")


if __name__ == "__main__":
    main()
