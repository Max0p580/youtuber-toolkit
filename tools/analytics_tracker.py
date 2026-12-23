#!/usr/bin/env python3
"""Summarise a CSV of video stats: top videos + averages. Stdlib only.

CSV columns: title,views,ctr,avd   (ctr in %, avd as M:SS or seconds)
Example:
    python3 tools/analytics_tracker.py sample_data/sample_stats.csv --top 3
"""
import argparse
import csv
import sys


def parse_avd(value: str) -> float:
    value = value.strip()
    if ":" in value:
        parts = [float(x) for x in value.split(":")]
        secs = 0.0
        for part in parts:
            secs = secs * 60 + part
        return secs
    return float(value or 0)


def fmt_avd(secs: float) -> str:
    m, s = divmod(int(round(secs)), 60)
    return f"{m}:{s:02d}"


def main() -> None:
    p = argparse.ArgumentParser(description="YouTube analytics CSV summariser")
    p.add_argument("csv_file")
    p.add_argument("--top", type=int, default=5)
    args = p.parse_args()

    rows = []
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                rows.append({
                    "title": row["title"].strip(),
                    "views": int(float(row["views"])),
                    "ctr": float(row["ctr"]),
                    "avd": parse_avd(row["avd"]),
                })
            except (KeyError, ValueError) as e:
                print(f"Skipping bad row {row}: {e}", file=sys.stderr)
    if not rows:
        sys.exit("No valid rows found. Expected columns: title,views,ctr,avd")

    rows.sort(key=lambda r: r["views"], reverse=True)
    n = len(rows)
    print(f"Videos: {n} | Total views: {sum(r['views'] for r in rows):,}")
    print(f"Average views: {sum(r['views'] for r in rows) / n:,.0f} | "
          f"Average CTR: {sum(r['ctr'] for r in rows) / n:.1f}% | "
          f"Average view duration: {fmt_avd(sum(r['avd'] for r in rows) / n)}\n")
    print(f"Top {min(args.top, n)} by views:")
    for i, r in enumerate(rows[: args.top], 1):
        print(f"{i}. {r['title']} — {r['views']:,} views, {r['ctr']:.1f}% CTR, {fmt_avd(r['avd'])} AVD")
    best_ctr = max(rows, key=lambda r: r["ctr"])
    print(f"\nBest thumbnail CTR: {best_ctr['title']} ({best_ctr['ctr']:.1f}%) — copy this packaging style.")


if __name__ == "__main__":
    main()
