---
name: tbd-transcript-ingest
description: Pull, import, restore (English words back to English letters), clean and segment timestamped transcripts of Weekly AI Updates episodes into transcripts/, ready for style analysis. Use when adding a new episode.
---

# Transcript ingest

Goal: every episode in `transcripts/videos.md` has three files:

| File | What it is | Edit? |
|---|---|---|
| `transcripts/raw/<ep>-<id>.json` | Exact captions, line and word-level timings | never |
| `transcripts/asr/<ep>-<id>.md` | Exact captions as `[mm:ss] text` lines | never |
| `transcripts/<ep>-<id>.md` | **Reading copy**: the same words, with English words restored to English letters, plus the section-marker table | only the marker table |

## 1. Get the captions
He speaks Telugu with a lot of English. YouTube's Telugu captions (`te-orig`, auto-generated)
are the source. They write *every* word in Telugu letters, so "guys" comes out as గాయస్.

**Route A, used for Ep 01–06:** download the caption file in json3 format. This needs a
connection YouTube doesn't block; cloud servers are often blocked.
```bash
yt-dlp --skip-download --ignore-no-formats-error --write-auto-subs --sub-langs "te-orig" --sub-format json3 --extractor-args "youtube:player_client=web_embedded" -o "%(id)s.%(ext)s" <video URL>
```
```bash
python3 tools/fetch_transcripts.py --from-json3 <id>.te-orig.json3 epNN
```
Keep the json3 file in `transcripts/raw/json3/`.

**Route B, laptop with youtube-transcript-api:**
```bash
python3 tools/fetch_transcripts.py epNN
```

**Route C, manual:** on YouTube click "…more", then "Show transcript", copy the panel into
`transcripts/paste/epNN.txt`, then run:
```bash
python3 tools/fetch_transcripts.py --from-paste transcripts/paste/epNN.txt epNN
```

Add the new episode to `VIDEOS` in `tools/fetch_transcripts.py` and to `transcripts/videos.md` first.

## 2. Restore English words → the reading copy
```bash
python3 -I tools/restore_english.py
```
- This swaps whole words through `transcripts/te-en-wordmap.json` (గాయస్ → guys,
  యంత్రోపిక్ → Anthropic, ఏఐకి → AIకి). It never adds, drops or reorders words.
- At the end it lists **new words that have never been reviewed**. For each one, add it to
  `map` if it is English-origin (with its English spelling), or to `reviewed_telugu` if it is
  Telugu. Then run the tool again. Check `ambiguous` in the map file for judgement calls
  (e.g. "cloud" vs a mis-heard "Claude").

## 3. Segment the reading copy (the most important step)
Fill in the "Section markers" table at the top of `transcripts/<ep>-<id>.md`:

| Section | Start | End | Note |
|---|---|---|---|
| HOOK (cold open) | 00:00 | 01:20 | type; first line verbatim |
| INTRO | 01:20 | 02:17 | greeting / branded line verbatim |
| NEWS 1 — Musk: "we are in singularity" | 02:17 | 05:40 | hero |
| … | | | |
| OUTRO / CTA | | | sign-off verbatim |

Rules:
- A NEWS section starts at the first word of the bridge that introduces it.
- Mark sponsor segments `SPONSOR`, and played clips or music gaps `CLIP` (pauses over 3 s in the stats show where they are).
- Tag each news item **hero** (over 90 s, explained in depth) or **quick**.

## 4. Measure
```bash
python3 -I tools/transcript_stats.py transcripts/ep*.md --out analysis/stats.md
```
Then hand over to `tbd-style-analysis`.
