---
name: tbd-transcript-ingest
description: Pull, import, clean and segment timestamped transcripts of Weekly AI Updates episodes into transcripts/, ready for style analysis. Use when adding a new episode or when transcripts are missing.
---

# Transcript ingest

Goal: every episode in `transcripts/videos.md` gets a clean, timestamped, **segmented**
transcript in `transcripts/epNN-<videoId>.md`, plus raw JSON in `transcripts/raw/`.

## 1. Get the transcript (pick the first route that works)

YouTube blocks transcript requests from cloud servers, including Claude Code on the web.
Run these on the team's own laptop.

**Route A, automatic (laptop):**
```bash
pip install youtube-transcript-api
```
```bash
python3 tools/fetch_transcripts.py
```
It prefers human captions, then auto captions, in Telugu → English → Hindi order.

**Route B, manual paste (always works):**
1. On YouTube, open the video, click "…more", then "Show transcript".
2. Select all the text in the panel and paste it into `transcripts/paste/epNN.txt`.
3. Run:
```bash
python3 tools/fetch_transcripts.py --from-paste transcripts/paste/epNN.txt epNN
```

**Route C, best quality:** if the original shooting script exists (Docs, Notion), save it as
`transcripts/scripts/epNN-script.md`. The script shows the *written* style and the
transcript shows the *spoken* delivery. Analyse both and note the gaps (ad-libs).

Commit the files and push so the cloud sessions can see them.

## 2. Clean (do it in the .md, never in raw/)
- Auto-captions mangle names. Fix brand and model names (e.g. "chat gpt" → ChatGPT,
  "jemini" → Gemini, "open a i" → OpenAI). Keep a correction log at the bottom of the file.
- Do **not** fix grammar, fillers or repetition. Those are style data.
- Telugu auto-captions may write English words in Telugu script (e.g. "అప్డేట్").
  Keep them as they are, but tag the first occurrence of each with its English word in
  brackets once, so the code-mix count stays honest.

## 3. Segment (the most important step)
Fill in the "Section markers" table at the top of each transcript:

| Section | Start | End | Note |
|---|---|---|---|
| HOOK (cold open) | 00:00 | 00:12 | hook type, first line verbatim |
| INTRO | 00:12 | 00:35 | greeting, week number, count promise |
| NEWS 1 — <company: topic> | 00:35 | 02:10 | hero / quick-fire |
| … | | | |
| OUTRO / CTA | | | sign-off verbatim |

Rules:
- A new NEWS section starts at the first word of the bridge phrase that introduces it.
  The bridge belongs to the *incoming* item, and gets logged under P06.
- Mark sponsor segments as `SPONSOR` so they don't distort the timing statistics.
- In the Note column tag each news item **hero** (over 90 s, explained in depth) or **quick**.

## 4. Measure
```bash
python3 tools/transcript_stats.py transcripts/raw/*.json --out analysis/stats.md
```
Then hand over to `tbd-style-analysis`.
