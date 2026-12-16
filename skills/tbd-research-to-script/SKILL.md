---
name: tbd-research-to-script
description: Main workflow. Turn a raw dump of this week's AI news research into two shoot-ready Weekly AI Updates scripts, one in Telugu and one in English, in Tech Boy Deepak's exact style. Use whenever the user pastes or drops AI news research and asks for a script.
---

# Research → Telugu + English scripts

This is the entry point. It calls the other skills in order. Don't skip steps. The style
lives in the details.

## 0. Load
1. `skills/tbd-style-dna/SKILL.md`: the Voice card first, then any parameter you need.
2. `analysis/phrase-bank.md` and `analysis/glossary.md` (if they exist yet).
3. Read 2 minutes of `transcripts/ep06-*.md` to get his voice in your ear (EP05b and EP06 are
   the current format).
4. Find the last episode's title state in `transcripts/videos.md` and `scripts/` so the new
   one escalates and doesn't repeat.

## 1. Intake
- Save the research dump as is to `research/YYYY-MM-DD-week-NN.md`, with no edits.
- Work out the week number (team decision, 2026-12-16): **the title counts episodes**, i.e. the
  last episode's title number + 1 (Dec 10–16, 2026 was "AI Updates Week-07"). The research doc
  counts calendar weeks (that one was "Week 11"); the `research/` and `scripts/` folder names
  follow the research doc's number. Don't ask again unless an episode is skipped or doubled.
- List every distinct news item. Note the source and date for each when the dump gives them.
- **Fact rule:** the script may only state facts that are in the research dump. Anything
  missing (a date, a number, availability in India, pricing) becomes `[CHECK: …]` in the
  script. Never fill a gap from memory. AI news changes weekly and a wrong fact costs trust.

## 2. Architecture (`skills/tbd-story-architecture/SKILL.md`)
Triage table → hero/quick split → running order → time budget → beat sheet per item →
open-loop plan. Show the user the running order, as a numbered list with hero/quick tags
and target seconds, at the top of the deliverable.

## 3. Hook, title and intro (`skills/tbd-hook-intro/SKILL.md`)
Pick the thesis → 3 titles → 3 thumbnail texts → hook → intro.

## 4. Body (`tbd-explainer-craft` + `tbd-emotion-tonality` + `tbd-transitions-pacing`)
Write each item from its beat sheet: definitions and examples from explainer-craft,
emotion and hype level from emotion-tonality, bridges and rhythm from transitions-pacing.
Place the mid-video subscribe ask after item 3–6 (`tbd-outro-cta`).
**No demo or tutorial in the script** (team decision, 2026-12-16): demos happen only some weeks and
the team writes them. Only if the user says this week has one, add his demo promise to the hook
and a single `[DEMO: team writes this part]` line before the outro.

## 5. Outro (`skills/tbd-outro-cta/SKILL.md`)

## 6. Language passes
- Write the **Telugu script** first with `skills/tbd-telugu-script/SKILL.md`, **all in English
  letters** (team decision). It is the native voice and the one he records.
- Then write the **English reference copy** from the Telugu one with
  `skills/tbd-english-script/SKILL.md`: same sections and facts, for the team to check.

## 7. QA (`skills/tbd-script-qa/SKILL.md`)
Run `python3 tools/script_stats.py scripts/<folder>/te.md`, then the scorecard on the Telugu
script. Check the English copy for 1:1 parity (sections, facts, `[CHECK]`s). Fix every item below
threshold before delivering. Add the scorecard summary to `notes.md`.

## 8. Deliver
Write to `scripts/YYYY-MM-DD-week-NN/` using `scripts/TEMPLATE.md`:
- `te.md`: Telugu script (English letters)
- `en.md`: English reference copy
- `notes.md`: running order, titles, thumbnail texts, `[CHECK]` list, open loops, what was
  left out of the research and why, QA scorecard, estimated runtime
- Leave the upload slot as `[TEAM: upload day + time]`; the team fills it.

In chat, reply with the running order, the 3 title options, the `[CHECK]` list and the file
paths. Don't paste both full scripts into chat unless asked.
