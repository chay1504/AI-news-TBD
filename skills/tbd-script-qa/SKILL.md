---
name: tbd-script-qa
description: Score a Weekly AI Updates script (the Telugu one, in English letters; parity-check the English copy) against the measured 30-parameter Tech Boy Deepak style DNA and the fact rules, then list fixes. Use before delivering any script, or when the user asks "does this sound like him?".
---

# Script QA scorecard

Score each line 0–2. **0** missing or wrong, **1** present but off-pattern, **2** matches the DNA.
The targets are from `skills/tbd-style-dna/SKILL.md` (7 episodes measured) and, for the written
page, from his own shot scripts (`analysis/feedback/README.md`, rules L01–). Where the two differ,
the shot-script rule wins for the written script.

| Group | Check (target) | Params | Score |
|---|---|---|---|
| Facts | Every claim traceable to the research dump; gaps marked `[CHECK: …]`; reported claims carry -అంట / "reportedly"; rumours labelled | P15 | must be 2 |
| Packaging | Title `AI is <new state> ‼️/🚨 \| AI Updates Week-NN`, a state not used before; the hook gives its mood in 15 s; one body line names the state | P29, P01 | |
| Hook and intro | Teaser montage of 6–9 lines, in body order, 55–75 s, line 1 a reported shock or an "అసలు … ఏంటి?"; closes with astonishment (or a demo promise, only if the team has a demo) + "let's go"; intro 10–25 s, no count, no agenda | P01, P02 | |
| Architecture | 9–11 items labelled `UPDATE n`; written body ≈1,700–2,200 words (hero 250–420, standard 100–160, quick 70–120); company cluster opener; fun hero early; security pair and warning near the end; no US-only or look-alike items; India story placed | P03, P04, L03–L06 | |
| Beats | Hero: headline+company → context → what's new → definition → number → (twist) → take → "you" line; quick items compressed | P05 | |
| Flow | Items 1–3 numbered, then "next update వచ్చేసి…"; closers before bridges; 1–2 cause or callback bridges; every hook teaser paid off; ≥1 "ఇందాక చెప్పిన కదా" callback | P06, P07 | |
| Explaining | ≤1 formal "ante enti ante" per item, otherwise "andharki telsu kadha" or what it does for you; one example per hero item from his world (Telugu cinema, office, bike/phone), never Western TV; clip-and-react where there's an official clip; "Evar aite … " line on hero items; ≥3 imperatives; `[ADD]` slot on hero items | P09–P12, L07, L08, L11, L12 | |
| Data | One own-benchmark deflation per episode; 1–3 human-scale numbers per item restated with "ante"; **no spoken benchmark % or speed multipliers** (on screen instead); company money in dollars, a person's money in rupees; one hedge line per claim, no caveat chains | P13, P14, L09, L10 | |
| Opinion | A 1–3 sentence take on every hero item with his lead-ins; advice certain, forecasts hedged; one deflation of corporate self-praise | P16 | |
| Language | English 30–48% per section, ≈39 overall; **his spellings, zero drift** (occhindi, aindi, chestadi, kadha, ardham, vallu, dhini); Telangana forms; **annamata only at item closers** (≤1 per item, none in the hook); 2–3 self-Q&A frames per minute; first person ≈1/min incl. `[ADD]` slots; meeru/manam, no guys/bro; no bookish Telugu | P17–P22, L01, L02 | |
| Emotion | Arc as planned (hook hottest, one fear peak after the middle, hopeful last item); each item in its P24 emotion; ≤1 hype word per body item, only from his list; 3–6 dry humour beats, none in sensitive items | P23–P26 | |
| Pace | Words ÷ 175 (Telugu) or ÷ 165 (English) within ±10% of target; body sentences 10–14 words, hook under 10 | P21, P27 | |
| Stance | Excited, safety-first, practical about jobs; one of his stance lines ("control మీ దగ్గర…", "tasks, not the person") | P28 | |
| CTAs and outro | Mid-video ask after item 3–6 with the "interrupt … sorry · 90% of the viewers" template; one specific comment question (a viewer challenge counts) and last week's challenge paid off; offers passed on; outro 25–40 s, "idannamata ee week AI news" → one takeaway → upload line with `[TEAM: upload day + time]` → verbatim sign-off; no recap | P08, L14, L15 | |

**Pass:** Facts = 2, no other line below 1, and a total of at least 22 out of 28.
(Production cues, P30: `[ON SCREEN]` / `[CLIP]` marks are checked, but not scored.)

## Quick counts to run (Telugu script, written in English letters)
Run `python3 tools/script_stats.py scripts/<folder>/te.md`. It reports:
- **English share** per section and overall (target 30–48 per section, ≈39 overall). Words it
  counts as Telugu are listed last; add any missed English word to `tools/roman_english_words.txt`.
- **annamata** (written target: only at item closers, ≤1 per item) and **"ante" per minute**
  (target 2–3), kadha, hearsay -anta, first person (≈1/min).
- **Spelling drift:** any of our old spellings (vachindi, chesthadi, kada, artham, vaallu, deeni…)
  with the form he writes. Target: none.
- **Numbers per section**: a section with many numbers usually means spoken benchmark figures.
- **Forbidden forms:** chesaru, chesadu, untundi, ayyaru, guys, bro, insane, next level, amazing.
- Sentence lengths, and annamata on two lines in a row.
Also check: no Telugu letters in `te.md`, and the fixed spellings from `tbd-telugu-script`.

## English reference copy
Not scored on style. Check parity only: the same sections, facts, numbers, hedges, opinions and
`[CHECK]` marks as `te.md`, in readable English.

## Output
```
QA — <file> — total xx/28 — PASS/FAIL
Counts: English xx% · annamata n (closers only?) · self-Q&A x.x/min · drift n · body words nnnn
Fixes:
1. <line or section> — <what's wrong> — <fix>
```
Then apply the fixes and re-score once.

## Sounds-like-him test
Put three random lines from the script next to three lines from his latest `scripts/*/shot.md`
(how he writes) and three from `transcripts/ep06-*.md` (how he speaks), without labels. If the script lines are obviously the odd ones out (too formal,
too long, coastal verbs, no "అంటే" rhythm), the Language score can't be above 1.
