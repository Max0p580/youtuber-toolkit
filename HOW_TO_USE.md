# 📖 How to Use — YouTuber Toolkit (Beginner Guide)

Free tools for YouTubers. No paid plan, no API key, no installs beyond
Python 3. Works on Windows, Mac and Linux.

---

## Step 0 — What you need

1. **Python 3** — check by opening a terminal / Command Prompt and typing:

   ```bash
   python3 --version
   ```

   If you see something like `Python 3.12.x`, you're ready.
   If not, download it free from <https://www.python.org/downloads/>
   (on Windows, tick **"Add python.exe to PATH"** during install, and
   use `python` instead of `python3` in every command below).

2. **This repo** — either:
   - Click the green **Code** button on GitHub → **Download ZIP** → unzip it, **or**
   - If you have Git:

     ```bash
     git clone https://github.com/Max0p580/youtuber-toolkit.git
     cd youtuber-toolkit
     ```

3. Open a terminal **inside the `youtuber-toolkit` folder**
   (in the unzipped folder: right-click → "Open in Terminal").

That's it. Every tool below is one command. Add `--help` to any tool
to see all its options, e.g. `python3 tools/title_ideas.py --help`.

---

## 1. Title ideas — `tools/title_ideas.py`

Give it your video topic; it prints clickable title formulas with
character counts (keep titles under ~60 characters so they don't get cut).

```bash
python3 tools/title_ideas.py "weakest beast evolves into a dragon god" --series "Beast Evolution" --episode 9
```

Options:
- `--series "Seat Zero"` — appends your series name
- `--episode 5` — episode/part number
- `--count 15` — how many titles (default 10)

**Tip:** run it 2–3 times and mix the best hook with the best ending.

---

## 2. Description + hashtags + pinned comment — `tools/description_gen.py`

```bash
python3 tools/description_gen.py --title "He Sat at the FORBIDDEN Table..." --series "Seat Zero" --episode 1 --hook "Kai sat at the Elite Seven's table on his first day." --tags "animedrama,academy"
```

It prints three blocks you can copy-paste into YouTube Studio:
1. **Description** (with hashtags)
2. **Pinned comment** (post it, then pin it after publishing)
3. **Tags** line

Options: `--next-episode 2`, `--channel "YourChannel"`,
`--tags "tag1,tag2"` (no `#` needed).

---

## 3. 7-day schedule planner — `tools/schedule_planner.py`

Prints a markdown table for the week: 2 Shorts/day + long-form slots.

```bash
python3 tools/schedule_planner.py --series "Seat Zero" --start-episode 5 --start 2026-12-28
```

Options:
- `--start YYYY-MM-DD` — first day (default: next Monday)
- `--shorts-times "12:30,18:30"` — your daily Shorts times (IST)
- `--long-form-time "17:00"` — long-form publish time
- `--long-form-title "Beast Evolution Part 10"` — long-form slot label

**Tip:** save the output to a file:
`python3 tools/schedule_planner.py --series "Seat Zero" > my-week.md`

---

## 4. Analytics tracker — `tools/analytics_tracker.py`

See which videos actually work: top videos, average views, best CTR.

1. In **YouTube Studio → Analytics → Content**, note each video's
   title, views, CTR and average view duration.
2. Put them in a CSV file like `sample_data/sample_stats.csv`:

   ```csv
   title,views,ctr,avd
   Part 8 Beast Evolution,5027,12.7,8:31
   Seat Zero Ep.1,1200,4.2,0:38
   ```

3. Run:

   ```bash
   python3 tools/analytics_tracker.py sample_data/sample_stats.csv --top 3
   ```

`--top 5` shows your top 5 instead of the default.

---

## 5. Templates (no commands — just open and copy)

| File | Use it for |
|---|---|
| `templates/upload-checklist.md` | Every upload: AI disclosure, thumbnail, related video, playlist, pinned comment |
| `templates/script-template.md` | Writing a ~45s Short: hook → conflict → payoff → cliffhanger |
| `templates/thumbnail-text-ideas.md` | 2–4 word thumbnail text that gets clicks |

---

## Example workflow for one Short

1. **Script** — copy `templates/script-template.md`, fill in hook/conflict/cliffhanger.
2. **Title** — `python3 tools/title_ideas.py "your topic" --series "Your Series" --episode N`, pick one.
3. **Description** — run `description_gen.py` with that title, copy-paste into Studio.
4. **Upload** — follow `templates/upload-checklist.md` top to bottom.
5. **Plan the week** — `schedule_planner.py` so episodes never clash.
6. **Review** — after a week, `analytics_tracker.py` on your stats CSV; make more of what worked.

---

## FAQ

**Is it really free?**
Yes. MIT licence — use it, fork it, change it. No accounts, no API keys.

**Do I need to install anything with pip?**
No. Every tool uses only the Python 3 standard library.

**`python3` is not recognised (Windows)?**
Use `python` instead, or reinstall Python with "Add to PATH" ticked.

**Can I change the times / series names?**
Yes — everything is an option flag (see `--help`), and the code is
short and readable if you want to edit defaults.

**Something broke?**
Run the same command with `--help` and check the option names.
Still stuck? Open an Issue on the repo.

---

Made for creators like [Max0p](https://youtube.com/@Max0p580) — anime/manhwa
recap and Shorts channels posting on a schedule. 🚀
