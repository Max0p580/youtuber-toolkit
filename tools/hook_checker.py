#!/usr/bin/env python3
"""Score a Shorts hook (first 2 seconds text/line) out of 100."""
import argparse,re
p=argparse.ArgumentParser(); p.add_argument("hook"); a=p.parse_args()
h=a.hook; s=100; tips=[]
words=h.split()
if len(words)>8: s-=25; tips.append("Too long: aim 3-8 words for first frame")
if len(words)<3: s-=15; tips.append("Too short: add curiosity")
if not re.search(r"[?!…]|\.\.\.",h): s-=15; tips.append("Add ? or ... for open loop")
if not re.search(r"forbidden|secret|never|impossible|weakest|strongest|finally|nobody|everyone|he |she ",h.lower()): s-=20; tips.append("Add a curiosity word: forbidden, secret, weakest, finally...")
if h.isupper() and len(words)>3: s-=10; tips.append("ALL CAPS whole line hurts readability; caps 1 word")
print(f"Hook: {h}\nScore: {max(0,s)}/100")
for t in tips: print("-",t)
if not tips: print("Strong hook. Ship it.")
