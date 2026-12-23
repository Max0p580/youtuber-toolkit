#!/usr/bin/env python3
"""Generate a ~45s Shorts script skeleton: hook, conflict, payoff, cliffhanger."""
import argparse, random

HOOKS = [
    "He did the one thing nobody was allowed to do...",
    "She challenged the strongest student in school...",
    "Everyone laughed at him. Then he stood up.",
    "The weakest one just broke the record?!",
    "He sat where only legends sit...",
]
CONFLICTS = [
    "The rival slams the table: \"Move. This place is mine.\"",
    "The crowd starts filming. \"He's finished...\"",
    "The champion cracks his knuckles: \"One hit. That's all I need.\"",
]
PAYOFFS = [
    "He doesn't even look up. One finger. Shockwave. Silence.",
    "She catches the attack mid-air — without spilling her drink.",
    "He sidesteps, and the punch destroys the pillar instead.",
]
CLIFFHANGERS = [
    "A masked figure watches from above: \"Welcome back...\"",
    "The doors open. The real boss has arrived.",
    "\"That was only Seat Seven.\" Cut to black.",
]

def main():
    p = argparse.ArgumentParser(description="Shorts script skeleton generator")
    p.add_argument("--series", default="Seat Zero")
    p.add_argument("--episode", type=int, default=1)
    p.add_argument("--hero", default="Kai")
    p.add_argument("--rival", default="Dario")
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args()
    r = random.Random(a.seed)
    print(f"# {a.series} Ep.{a.episode} — Shorts script (~45s, vertical 9:16)\n")
    print(f"**0-3s HOOK (text on screen):** {r.choice(HOOKS)}")
    print(f"**3-12s SETUP:** {a.hero} stays calm while the crowd films on phones.")
    print(f"**12-25s CONFLICT:** {r.choice(CONFLICTS)} ({a.rival} attacks first.)")
    print(f"**25-38s PAYOFF:** {r.choice(PAYOFFS)}")
    print(f"**38-45s CLIFFHANGER:** {r.choice(CLIFFHANGERS)}")
    print(f"\nEnd card: EPISODE {a.episode + 1}? 👇")
    print("Rules: hook in first 2s, subtitles burned in, one clear power moment, never resolve the cliffhanger.")

if __name__ == "__main__":
    main()
