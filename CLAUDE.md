# AI-news-TBD: Weekly AI Updates script engine (Tech Boy Deepak)

This repo turns a weekly dump of AI news research into **two shoot-ready scripts, one in
Telugu and one in English**, written in the exact storytelling style of the TechBoyDeepak
"AI Updates Week-NN" series. The style is captured as a 30-parameter "style DNA" taken from
the series' own transcripts.

## When the user drops AI news research → do this
1. Load `skills/tbd-research-to-script/SKILL.md` and follow it step by step.
2. It pulls in the other skills in order. The deliverable goes to
   `scripts/YYYY-MM-DD-week-NN/te.md`, `en.md` and `notes.md`.
3. Hard rule: **only facts from the research dump.** Gaps become `[CHECK: …]`. Never fill AI news from memory.
   Where he usually adds his own knowledge (his own tests, viral experiments, India launches), leave an
   `[ADD: …]` slot for him instead.

## When the user sends the script he actually shot (his rewrite) → do this
1. Load `skills/tbd-feedback-loop/SKILL.md` and follow it: save it as `scripts/<week>/shot.*` and a
   word-for-word `shot.md`, compare it with our `te.md` (`tools/compare_shot.py`), log what changed in
   `analysis/feedback/`, and update the skills.
2. Rules learned from his edits live in `analysis/feedback/README.md` (L01–). For the written script
   they win over older rules. He will send one after every video for a few weeks.

## Skill index
| # | Skill | Path | Use it for | DNA params |
|---|---|---|---|---|
| 0 | **Style DNA (master)** | `skills/tbd-style-dna/SKILL.md` | The 30 parameters, findings, rules and Voice card. Read first, always. | P01–P30 |
| 1 | Research → script (**entry point**) | `skills/tbd-research-to-script/SKILL.md` | Full workflow from research dump to Telugu and English scripts | all |
| 2 | Story architecture | `skills/tbd-story-architecture/SKILL.md` | Triage, running order, time budget, per-item beat sheet, open loops | P03 P04 P05 P07 P30 |
| 3 | Hook, intro and title | `skills/tbd-hook-intro/SKILL.md` | Thesis, title, thumbnail text, cold open, intro | P01 P02 P29 |
| 4 | Explainer craft | `skills/tbd-explainer-craft/SKILL.md` | Definitions, examples, "why it matters", comparisons, numbers, sources, opinion | P09–P16 |
| 5 | Emotion and tonality | `skills/tbd-emotion-tonality/SKILL.md` | Emotional arc, emotion per item, hype ceiling, humour, stance on AI | P16 P23–P26 P28 |
| 6 | Transitions and pacing | `skills/tbd-transitions-pacing/SKILL.md` | Bridges, sentence rhythm, WPM, runtime fitting | P06 P21 P27 |
| 7 | Outro and CTA | `skills/tbd-outro-cta/SKILL.md` | Wrap-up, take, engagement question, CTA, sign-off | P08 |
| 8 | Telugu script writer | `skills/tbd-telugu-script/SKILL.md` | Spoken Telugu-English code-mix in English letters: spellings, phrases, address, dialect, format | P17–P22 |
| 9 | English script writer | `skills/tbd-english-script/SKILL.md` | English reference copy for the team: 1:1 sections, same facts, phrase mapping | P17–P22 |
| 10 | Script QA | `skills/tbd-script-qa/SKILL.md` | 28-point scorecard against the DNA, plus a sounds-like-him test | all |
| 11 | Transcript ingest | `skills/tbd-transcript-ingest/SKILL.md` | Fetch or paste, clean and segment transcripts | — |
| 12 | Style analysis | `skills/tbd-style-analysis/SKILL.md` | Method to extract or refresh the DNA from transcripts | all |
| 13 | **Feedback loop** | `skills/tbd-feedback-loop/SKILL.md` | After each shoot: compare his shot script with ours, log it, turn repeat edits into skill rules | all |

`.claude/skills` is a link to `skills/`, so Claude Code also picks these up as project skills (e.g. `/tbd-research-to-script`).

## The 30 parameters at a glance
**A. Architecture:** P01 cold-open hook · P02 intro and series framing · P03 story selection and order · P04 time budget · P05 segment beat anatomy · P06 transitions · P07 retention devices · P08 outro and CTA
**B. Explanation:** P09 context depth · P10 definition style · P11 examples and analogies · P12 "why it matters to you" · P13 comparisons · P14 numbers · P15 sources and certainty · P16 opinion and prediction
**C. Language:** P17 Telugu–English code-mix · P18 signature phrases · P19 audience address · P20 rhetorical questions · P21 sentence rhythm · P22 register and dialect
**D. Emotion and delivery:** P23 emotional arc · P24 emotion per news type · P25 hype calibration · P26 humour · P27 pacing and WPM · P28 stance on AI
**E. Packaging:** P29 title–thumbnail–hook alignment · P30 visual and screen cues

## Folder map
| Path | What's in it |
|---|---|
| `transcripts/videos.md` | The 7 source episodes (IDs, titles, order) and the title DNA |
| `transcripts/epNN-<id>.md` | Timestamped, segmented transcripts (one per episode) |
| `transcripts/raw/` | Raw caption JSON with word timings (`raw/json3/` holds the original YouTube files) |
| `transcripts/asr/` | Exact captions as YouTube wrote them (English words still in Telugu letters) |
| `transcripts/te-en-wordmap.json` | Caption word → what he said (English restored), plus phrase fixes |
| `analysis/per-video/` | One DNA sheet per episode (`TEMPLATE.md` to copy) |
| `analysis/stats.md` | Output of `tools/transcript_stats.py` (WPM, code-mix, pace, phrases) |
| `analysis/phrase-bank.md` | Verbatim phrases by function, plus fixed English equivalents |
| `analysis/glossary.md` | How each AI term was explained on air |
| `analysis/cross-video-synthesis.md` | Parameter-by-parameter patterns across episodes |
| `research/` | Weekly research dumps (input; PDFs are kept with a `.txt` copy) |
| `scripts/` | Weekly script output (`TEMPLATE.md` to copy); after the shoot, `shot.pdf` + `shot.md` (his rewrite, word for word) |
| `analysis/feedback/` | One file per shot script (what he changed and why) + `README.md`, the rules ledger and convergence table |
| `tools/fetch_transcripts.py` | Import transcripts: YouTube json3 captions, pasted text, or a direct fetch |
| `tools/restore_english.py` | Rebuild the reading copies from raw captions with the word map |
| `tools/transcript_stats.py` | Measure WPM, pace, pauses, code-mix, section timings and recurring phrases |
| `tools/script_stats.py` | Measure a Roman Tenglish script: words, English share, numbers, annamata, kadha, first person, forbidden forms, spelling drift from his own |
| `tools/compare_shot.py` | Compare our `te.md` with his `shot.md`: kept / edited / new share, what he drew on, his new lines |
| `tools/roman_english_words.txt` | Extra English words for `script_stats.py` (add any it misses) |

## Current status (2026-12-18)
- ✅ All 7 episode transcripts are in `transcripts/` (timestamped, Telugu with English words in
  English letters, section markers filled).
- ✅ Every episode is analysed on all 30 parameters (`analysis/per-video/`), merged in
  `analysis/cross-video-synthesis.md`, and the measured rules are in `skills/tbd-style-dna/SKILL.md`
  (Findings, Rules, Confidence, Voice card). Every craft and language skill uses the measured values.
- Headline numbers: 175 WPM · ≈39% English words · Telangana verb forms · 9–11 news segments ·
  60–75 s teaser-montage hook · mid-video subscribe ask · fixed sign-off.
- To add a new episode, follow `skills/tbd-transcript-ingest/SKILL.md`, then the "Adding a new
  episode" section of `skills/tbd-style-analysis/SKILL.md`.
- First weekly scripts: `scripts/2026-12-16-week-11/` (Dec 10–16 research; titled Week-07
  because YouTube titles count episodes, while the research doc counts calendar weeks).
- ✅ First feedback loop done (2026-12-18): his shot script for Week-07 is in
  `scripts/2026-12-16-week-11/shot.md`. **60%** of his words were built on ours (20% kept, 40%
  edited). 18 trial rules (L01–L18) went into the skills: his Roman spellings, annamata only at
  closers, a ≈1,700–2,200-word written body, Telugu-cinema examples, no spoken benchmark %,
  `[ADD]` slots for his own tests and finds, the viewer challenge, and his running order. See
  `analysis/feedback/`.

## Team preferences (decided 2026-12-16)
- **Telugu script: everything in English letters** (Roman Tenglish), in **his own spellings**
  (occhindi, aindi, chestadi, kadha, ardham; table in `skills/tbd-telugu-script/SKILL.md`, learned
  from his shot script 2026-12-18). No Telugu letters in `te.md`.
- **Human in the loop:** he rewrites each script in his own words before shooting and sends the
  shot version afterwards. Each one goes through `tbd-feedback-loop`.
- **English script: a reference copy for the team**, section by section with the Telugu, to
  check content and facts. It is not performed.
- **Upload time:** the team writes it. Scripts leave `[TEAM: upload day + time]` in the outro.
- **Demos/tutorials:** only some weeks, and the team writes them. Never script a demo.
