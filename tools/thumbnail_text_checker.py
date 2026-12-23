#!/usr/bin/env python3
"""Score thumbnail text: word count, length, curiosity, readability."""
import argparse, re

CURIOSITY = ["?", "!", "finally", "secret", "weakest", "strongest", "forbidden",
             "impossible", "nobody", "everyone", "vs", "god", "legendary", "1 coin"]

def score(text):
    words = text.split()
    s, tips = 100, []
    if len(words) > 4:
        s -= (len(words) - 4) * 12; tips.append("Use 2-4 words max — viewers read thumbnails in <1s.")
    if len(text) > 22:
        s -= 15; tips.append("Shorten it: big text beats long text on mobile.")
    if not any(c in text.lower() for c in CURIOSITY):
        s -= 20; tips.append("Add curiosity: ?, FINALLY, FORBIDDEN, WEAKEST, VS...")
    if text != text.upper() and len(words) <= 4:
        tips.append("Try ALL CAPS for punch (optional, test both).")
    if re.search(r"\b(part|episode|ep\.?)\b", text.lower()):
        s -= 10; tips.append("Episode number belongs in the title, not thumbnail text.")
    return max(s, 0), tips

def main():
    p = argparse.ArgumentParser(description="Thumbnail text checker")
    p.add_argument("text", nargs="+", help='e.g. "FINALLY EVOLVED?!"')
    a = p.parse_args()
    text = " ".join(a.text)
    s, tips = score(text)
    grade = "🔥 Strong" if s >= 85 else "👍 Okay" if s >= 65 else "⚠️ Weak"
    print(f'"{text}" — {len(text.split())} words, {len(text)} chars')
    print(f"Score: {s}/100  {grade}")
    for t in tips:
        print(f"  - {t}")
    if not tips:
        print("  - No issues. Ship it.")

if __name__ == "__main__":
    main()
