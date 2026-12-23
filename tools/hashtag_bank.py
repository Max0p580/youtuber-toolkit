#!/usr/bin/env python3
"""Print ready hashtag sets by niche for YouTube Shorts / Instagram Reels."""
import argparse

SETS = {
    "anime": ["#anime", "#animeshorts", "#animedrama", "#overpowered", "#manhwa", "#webtoon", "#shorts"],
    "manhwa": ["#manhwa", "#manhwarecap", "#webtoon", "#overpowered", "#anime", "#shorts"],
    "academy": ["#anime", "#animeshorts", "#animedrama", "#academy", "#overpowered", "#shorts"],
    "fight": ["#anime", "#animefight", "#animeshorts", "#overpowered", "#manhwa", "#shorts"],
    "beast": ["#anime", "#beastevolution", "#manhwa", "#overpowered", "#webtoon", "#shorts"],
    "gaming": ["#gaming", "#gameplay", "#shorts", "#viral", "#fyp"],
}

def main():
    p = argparse.ArgumentParser(description="Hashtag bank by niche")
    p.add_argument("--niche", default="anime", choices=sorted(SETS))
    p.add_argument("--series", default=None, help="Add your series hashtag, e.g. SeatZero")
    p.add_argument("--count", type=int, default=7)
    a = p.parse_args()
    tags = list(SETS[a.niche])
    if a.series:
        tags.insert(0, "#" + a.series.replace(" ", ""))
    print(" ".join(tags[:a.count]))
    print("\nTip: 3-5 strong hashtags beat 15 weak ones. Put series tag first.")

if __name__ == "__main__":
    main()
