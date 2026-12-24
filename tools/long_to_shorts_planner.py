#!/usr/bin/env python3
"""Plan Shorts clips from a long video transcript/timestamps (inspired by AI-Youtube-Shorts-Generator, original code). Input CSV: start_sec,end_sec,text"""
import argparse,csv
p=argparse.ArgumentParser(); p.add_argument("csv"); p.add_argument("--top",type=int,default=5)
a=p.parse_args(); rows=list(csv.DictReader(open(a.csv)))
hooks=["secret","truth","never","finally","betray","power","hidden","shocked","revenge","king","god","weakest","strongest","?","!"]
for r in rows:
    t=r["text"].lower(); r["score"]=sum(3 for h in hooks if h in t)+min(len(t)//40,5)
rows.sort(key=lambda r:-r["score"])
for i,r in enumerate(rows[:a.top],1):
    print(f"{i}. {r['start_sec']}s-{r['end_sec']}s score={r['score']} :: {r['text'][:120]}")
    print(f"   ffmpeg -ss {r['start_sec']} -to {r['end_sec']} -i long.mp4 -vf scale=1080:1920 short{i}.mp4")
