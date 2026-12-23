#!/usr/bin/env python3
"""Track YouTube Partner Program progress: subs + watch hours / Shorts views."""
import argparse
p=argparse.ArgumentParser(description="YPP progress tracker")
p.add_argument("--subs",type=int,required=True)
p.add_argument("--watch-hours",type=float,default=0)
p.add_argument("--shorts-views",type=float,default=0,help="Shorts views last 90 days")
p.add_argument("--hours-per-day",type=float,default=0,help="recent avg watch hours/day for estimate")
a=p.parse_args()
def bar(done,goal):
    pct=min(100,done/goal*100); print(f"  {done:,.0f} / {goal:,.0f}  ({pct:.1f}%)  remaining {max(0,goal-done):,.0f}")
print("Tier 1 (fan funding): 500 subs + 3,000 watch hours OR 3M Shorts views")
bar(a.subs,500); bar(a.watch_hours,3000); bar(a.shorts_views,3_000_000)
print("Tier 2 (ad revenue): 1,000 subs + 4,000 watch hours OR 10M Shorts views")
bar(a.subs,1000); bar(a.watch_hours,4000); bar(a.shorts_views,10_000_000)
if a.hours_per_day>0 and a.watch_hours<4000:
    print(f"Estimate to 4,000 hours at {a.hours_per_day}/day: {(4000-a.watch_hours)/a.hours_per_day:.0f} days")
