#!/usr/bin/env python3
"""Generate a YouTube description, hashtags and pinned comment. Stdlib only.

Example:
    python3 tools/description_gen.py --title "He Sat at the FORBIDDEN Table..." \
        --series "Seat Zero" --episode 1 --next-episode 2
"""
import argparse
import re

BASE_TAGS = ["anime", "animeshorts", "manhwa", "overpowered", "animerecap", "shorts"]


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def main() -> None:
    p = argparse.ArgumentParser(description="YouTube description generator")
    p.add_argument("--title", required=True, help="Video title / hook line")
    p.add_argument("--series", default="", help="Series name, e.g. 'Seat Zero'")
    p.add_argument("--episode", type=int, default=None)
    p.add_argument("--next-episode", type=int, default=None)
    p.add_argument("--channel", default="Max0p")
    p.add_argument("--hook", default="", help="One-line story hook for the description body")
    p.add_argument("--tags", default="", help="Extra comma-separated hashtags (no #)")
    args = p.parse_args()

    ep_label = f" Ep.{args.episode}" if args.episode else ""
    hook = args.hook or f"{args.title.rstrip('.')} — watch till the end for the cliffhanger. 👀"
    nxt = args.next_episode or ((args.episode + 1) if args.episode else None)

    tags = BASE_TAGS[:]
    if args.series:
        tags.insert(0, slug(args.series))
    tags += [slug(t) for t in args.tags.split(",") if t.strip()]
    hashtags = " ".join("#" + t for t in dict.fromkeys(tags))

    print("=== DESCRIPTION ===")
    print(hook)
    print()
    if args.series:
        print(f"{args.series}{ep_label} — original anime episodes on {args.channel}. "
              f"New episodes daily, start from Episode 1 and watch in order! ⚔️")
    else:
        print(f"Original anime episodes on {args.channel}. New videos daily — subscribe so you don't miss the next part!")
    if nxt:
        print(f"Episode {nxt} coming next. Who do you think wins? Comment below 👇")
    print()
    print(hashtags)
    print()
    print("=== PINNED COMMENT ===")
    if nxt:
        print(f"Comment EPISODE {nxt} if you want the next part! 👇 And tell me your prediction — wrong answers welcome 😅")
    else:
        print("What should happen next? Comment your prediction 👇 Wrong answers welcome 😅")


if __name__ == "__main__":
    main()
