#!/usr/bin/env python3
"""Hindi/Hinglish title + caption generator for Shorts/Reels. Stdlib only."""
import argparse, random

HOOKS = ["{t} — sach ye hai! 😱", "{t}? 99% log galat samajhte hain", "Ruko! {t} pehle ye jaan lo",
         "{t} — ye setting abhi ON karo 🔐", "Paisa gaya to? {t} wala scam samjho",
         "{t} ka pura sach, 30 second me", "Ye galti mat karna — {t}"]
CAPTIONS = ["Save karo, family group me share karo 📌\n{t}\n#hindi #tech #shorts #india",
            "Comment me batao — tumne ye check kiya? 👇\n{t}\n#hinditech #shorts #viral",
            "Apne parents ko bhejo, kaam aayega ❤️\n{t}\n#scamalert #hindi #shorts"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("topic"); p.add_argument("--count", type=int, default=7)
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args(); r = random.Random(a.seed)
    t = a.topic.strip().rstrip("?.!")
    print("TITLES:")
    for h in r.sample(HOOKS, min(a.count, len(HOOKS))):
        s = h.format(t=t); print(f"- {s}  ({len(s)} chars)")
    print("\nCAPTION:\n" + r.choice(CAPTIONS).format(t=t))
    print("\nCOVER TEXT (3-5 words): " + " ".join(t.split()[:4]).upper() + "?!")

if __name__ == "__main__": main()
