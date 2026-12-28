#!/usr/bin/env python3
"""Anime Character Consistency System - CLI tool.
Usage:
  python3 character.py add <name> --hair "..." --eyes "..." --mark "..." --outfit "..." --item "..." --ref path1 path2
  python3 character.py prompt <name> "scene description"
  python3 character.py list
  python3 character.py check <name>   # frame-check checklist
  python3 character.py log "improvement note"
"""
import argparse, json, os, sys, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "characters.json")
LOG = os.path.join(BASE, "IMPROVEMENT-LOG.md")

STYLE_BLOCK = ("Cel-shaded 2D TV anime, flat colors, bold black line art, limited palette, "
               "clean anime design, NOT 3D, NOT painterly, NOT photorealistic, "
               "vertical 9:16, no text, no watermark. "
               "Keep face, hair and outfit identical to the reference images.")

def load():
    if os.path.exists(DB):
        return json.load(open(DB))
    return {}

def save(db):
    json.dump(db, open(DB, "w"), indent=2, ensure_ascii=False)

def cmd_add(a):
    db = load()
    db[a.name] = {"hair": a.hair, "eyes": a.eyes, "mark": a.mark,
                  "outfit": a.outfit, "item": a.item, "refs": a.ref or []}
    save(db)
    print(f"Saved character: {a.name} ({len(db[a.name]['refs'])} refs)")

def cmd_prompt(a):
    db = load()
    if a.name not in db:
        sys.exit(f"Unknown character: {a.name}. Run: character.py list")
    c = db[a.name]
    print(f"Vertical 9:16 anime scene using the exact same character from the reference "
          f"images: {c['hair']}, {c['eyes']}, {c['mark']}, {c['outfit']}, {c['item']}.")
    print(f"Scene: {a.scene}")
    print(STYLE_BLOCK)
    if c["refs"]:
        print("\nReference images to attach:")
        for r in c["refs"]:
            print(" -", r)

def cmd_list(a):
    db = load()
    if not db:
        print("No characters yet.")
    for name, c in db.items():
        print(f"{name}: {c['hair']}, {c['eyes']}, {c['mark']} | refs: {len(c['refs'])}")

def cmd_check(a):
    db = load()
    c = db.get(a.name, {})
    print(f"Frame-check for {a.name} - reject if any fail:")
    for item in [f"Hair matches: {c.get('hair','?')}",
                 f"Eyes match: {c.get('eyes','?')}",
                 f"Unique mark present: {c.get('mark','?')}",
                 f"Outfit matches: {c.get('outfit','?')}",
                 f"Signature item present: {c.get('item','?')}",
                 "Face shape same as sheet (not a new person)",
                 "Style: cel-shaded 2D, not 3D/painterly",
                 "No text, no watermark, no extra fingers"]:
        print(" [ ]", item)

def cmd_log(a):
    today = datetime.date.today().isoformat()
    with open(LOG, "a") as f:
        f.write(f"- {today}: {a.note}\n")
    print("Logged.")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("add"); s.add_argument("name")
    for f in ["hair", "eyes", "mark", "outfit", "item"]:
        s.add_argument(f"--{f}", required=True)
    s.add_argument("--ref", nargs="*"); s.set_defaults(fn=cmd_add)
    s = sub.add_parser("prompt"); s.add_argument("name"); s.add_argument("scene"); s.set_defaults(fn=cmd_prompt)
    s = sub.add_parser("list"); s.set_defaults(fn=cmd_list)
    s = sub.add_parser("check"); s.add_argument("name"); s.set_defaults(fn=cmd_check)
    s = sub.add_parser("log"); s.add_argument("note"); s.set_defaults(fn=cmd_log)
    args = p.parse_args()
    args.fn(args)
