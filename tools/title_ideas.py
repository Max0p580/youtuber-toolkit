#!/usr/bin/env python3
"""Generate YouTube title ideas from a topic/series. Stdlib only.

Examples:
    python3 tools/title_ideas.py "weakest beast evolves into dragon god"
    python3 tools/title_ideas.py "Seat Zero" --episode 5 --count 12
"""
import argparse
import random

FORMULAS = [
    "He {topic}... 😱",
    "Everyone Laughed at {topic}... Then THIS Happened!",
    "Nobody Expected {topic} to End Like This 👀",
    "{topic} — The Part Nobody Saw Coming!",
    "They Mocked Him for {topic}... Big Mistake ⚔️",
    "What Happens When {topic}? 😱",
    "The Weakest Became the Strongest: {topic}",
    "He Hid His Power Until {topic} 🔥",
    "{topic}?! The Ending Shocked Everyone",
    "From Zero to Overpowered: {topic}",
    "Part {ep} || {topic}",
    "{topic} — Episode {ep} Cliffhanger 😱",
    "She Challenged Him... {topic}",
    "One Decision Changed Everything: {topic}",
    "{topic} (You Won't Believe the Ending)",
]


def cap(text: str) -> str:
    return text[:1].upper() + text[1:] if text else text


def main() -> None:
    p = argparse.ArgumentParser(description="YouTube title idea generator")
    p.add_argument("topic", help='Topic or hook, e.g. "weakest beast evolves into a dragon god"')
    p.add_argument("--series", default="", help="Series name to append, e.g. 'Seat Zero'")
    p.add_argument("--episode", type=int, default=1, help="Episode/part number (default 1)")
    p.add_argument("--count", type=int, default=10, help="How many titles (default 10)")
    p.add_argument("--seed", type=int, default=None, help="Random seed for repeatable output")
    args = p.parse_args()

    rng = random.Random(args.seed)
    formulas = FORMULAS[:]
    rng.shuffle(formulas)
    topic = cap(args.topic.strip().rstrip("."))
    suffix = f" | {args.series} Ep.{args.episode}" if args.series else ""

    print(f"Title ideas for: {topic}\n")
    for i, f in enumerate(formulas[: max(1, args.count)], 1):
        title = f.format(topic=topic, ep=args.episode)
        if suffix and "Ep." not in title and "Episode" not in title and "Part" not in title:
            title += suffix
        print(f"{i:2}. {title}  ({len(title)} chars)")
    print("\nTip: keep titles under ~60 chars so they don't truncate on mobile.")


if __name__ == "__main__":
    main()
