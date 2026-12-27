![Max0p banner](assets/banner.jpg)

# 🎬 YouTuber Toolkit

Small, dependency-free Python tools and templates for YouTubers — built for
anime/manhwa recap and Shorts creators (like [Max0p](https://youtube.com/@Max0p580)),
useful for any channel that posts on a schedule.

No installs needed: every tool is Python 3 standard library only.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3.x-blue.svg)
![No dependencies](https://img.shields.io/badge/dependencies-none-green.svg)

**Who is this for?** Small creators posting daily Shorts/Reels + long videos
who need titles, captions, schedules and honest analytics — in English and
Hindi/Hinglish — without paid SaaS or API keys. If it helps, a ⭐ helps
other small creators find it.

👉 **New here? Read [HOW_TO_USE.md](HOW_TO_USE.md)** — step-by-step
beginner guide with copy-paste examples for every tool.

## Tools

| Tool | What it does |
|---|---|
| `tools/title_ideas.py` | Title formulas with hooks + curiosity from a topic/series |
| `tools/description_gen.py` | Description + hashtags + pinned comment from title/series/episode |
| `tools/schedule_planner.py` | 7-day posting schedule (markdown table), 2 Shorts/day default |
| `tools/analytics_tracker.py` | Top videos + averages from a CSV of views/CTR/AVD |
| `tools/shorts_script_gen.py` | ~45s Shorts script skeleton: hook → conflict → payoff → cliffhanger |
| `tools/thumbnail_text_checker.py` | Score thumbnail text (words, length, curiosity) out of 100 |
| `tools/hashtag_bank.py` | Ready hashtag sets by niche (anime, manhwa, academy, fight...) |
| `tools/upload_time_planner.py` | Upload slots (IST) from audience peak windows |
| `tools/monetization_tracker.py` | YPP progress: subs + watch hours / Shorts views + ETA |
| `tools/hook_checker.py` | Score a Shorts hook (first 2 seconds) out of 100 |
| `tools/word_caption_maker.py` | Word-highlight ASS captions from text (burn with ffmpeg) |
| `tools/long_to_shorts_planner.py` | Rank best Shorts moments from long-video transcript CSV |
| `tools/hindi_title_caption.py` | Hindi/Hinglish Shorts titles + Save/Share caption + cover text |

## Quick start

```bash
git clone https://github.com/Max0p580/youtuber-toolkit.git
cd youtuber-toolkit

python3 tools/title_ideas.py "weakest beast evolves into a dragon god" --series "Beast Evolution" --episode 9
python3 tools/description_gen.py --title "He Sat at the FORBIDDEN Table..." --series "Seat Zero" --episode 1
python3 tools/schedule_planner.py --series "Seat Zero" --start-episode 5
python3 tools/analytics_tracker.py sample_data/sample_stats.csv --top 3
python3 tools/hindi_title_caption.py "WhatsApp 1 January se band hoga" --seed 7
```

Example output (Hindi tool): titles with character counts, a ready
Save/Share caption, and 3–5 word cover text for the Shorts safe area.

## Templates

- `templates/upload-checklist.md` — AI disclosure, thumbnail, related video, playlist, pinned comment
- `templates/script-template.md` — hook → conflict → payoff → cliffhanger for ~45s Shorts
- `templates/thumbnail-text-ideas.md` — 2–4 word thumbnail text patterns that get clicks

## Sample data

`sample_data/sample_stats.csv` — example stats (title, views, ctr, avd).
Export your own from YouTube Studio Analytics and drop it in the same format.

## Bonus pack (in `product/bonus/`)

Hindi title/caption formulas, 30-day calendar, Sunday audit checklist and
swipe structures. Core tools stay free/MIT; any future paid bundle sells
packaging, bonuses, updates and support — never locked code, never
guaranteed views or income.

## Contributing

Issues and PRs welcome: keep tools stdlib-only, one file per tool, add a
copy-paste example to HOW_TO_USE.md. Test with `python3 tools/<tool>.py --help`.

## License

MIT — use it, fork it, grow your channel. 🚀
