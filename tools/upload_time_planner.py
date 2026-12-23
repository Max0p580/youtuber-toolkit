#!/usr/bin/env python3
"""Suggest upload times (IST) from audience peak windows."""
import argparse

PLANS = {
    "shorts-2": [("12:30", "Lunch scroll"), ("18:30", "Evening peak start")],
    "shorts-1": [("18:30", "Evening peak 17:00-21:00 IST")],
    "long-form": [("17:00", "After school/work, long watch sessions")],
    "weekend": [("14:00", "Weekend afternoon"), ("18:30", "Weekend evening peak")],
}

def main():
    p = argparse.ArgumentParser(description="Upload time planner (IST)")
    p.add_argument("--plan", default="shorts-2", choices=sorted(PLANS))
    a = p.parse_args()
    print(f"Plan: {a.plan} (Asia/Kolkata)\n")
    for time, why in PLANS[a.plan]:
        print(f"  {time} IST — {why}")
    print("\nBased on typical India-heavy anime audiences (peak 17:00-21:00 IST).")
    print("Check YOUR Studio Analytics → Audience → 'When your viewers are on YouTube'")
    print("after 2-3 weeks and shift slots to your real peak. Consistency > perfect time.")

if __name__ == "__main__":
    main()
