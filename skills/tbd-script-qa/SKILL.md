---
name: tbd-script-qa
description: Score a Weekly AI Updates script (the Telugu one, in English letters; parity-check the English copy) against the measured 30-parameter Tech Boy Deepak style DNA and the fact rules, then list fixes. Use before delivering any script, or when the user asks "does this sound like him?".
---

# Script QA scorecard

Score each line 0–2. **0** missing or wrong, **1** present but off-pattern, **2** matches the DNA.
The targets are from `skills/tbd-style-dna/SKILL.md` (7 episodes measured).

| Group | Check (target) | Params | Score |
|---|---|---|---|
| Facts | Every claim traceable to the research dump; gaps marked `[CHECK: …]`; reported claims carry -అంట / "reportedly"; rumours labelled | P15 | must be 2 |
| Packaging | Title `AI is <new state> ‼️/🚨 \| AI Updates Week-NN`, a state not used before; the hook gives its mood in 15 s; one body line names the state | P29, P01 | |
| Hook and intro | Teaser montage of 6–9 lines, in body order, 55–75 s, line 1 a reported shock or an "అసలు … ఏంటి?"; closes with astonishment (or a demo promise, only if the team has a demo) + "let's go"; intro 10–25 s, no count, no agenda | P01, P02 | |
| Architecture | 9–11 segments; hero 100–125 s, standard 75–90, quick 40–60; hero items in the first half; same-company items together; India story placed | P03, P04 | |
| Beats | Hero: headline+company → context → what's new → definition → number → (twist) → take → "you" line; quick items compressed | P05 | |
| Flow | Items 1–3 numbered, then "next update వచ్చేసి…"; closers before bridges; 1–2 cause or callback bridges; every hook teaser paid off; ≥1 "ఇందాక చెప్పిన కదా" callback | P06, P07 | |
| Explaining | Every new term defined in one of his devices; one concrete example per hero item ("అనుకోండి", human vs AI time); "ఎవరైతే … వాళ్ళకి" line on hero items; ≥3 imperatives | P09–P12 | |
| Data | Benchmarks reported as claims; 1–2 numbers per item restated with "అంటే"; company money in dollars, a person's money in rupees | P13, P14 | |
| Opinion | A 1–3 sentence take on every hero item with his lead-ins; advice certain, forecasts hedged; one deflation of corporate self-praise | P16 | |
| Language | English 30–48% in sampled stretches; Telangana forms (చేసినారు, చేసిండు, ఉంటది); అన్నమాట ≈1 in 6 body sentences, none in the hook; ≈2 self-Q&A frames per minute; మీరు/మనం, no guys/bro; no bookish Telugu | P17–P22 | |
| Emotion | Arc as planned (hook hottest, one fear peak after the middle, hopeful last item); each item in its P24 emotion; ≤1 hype word per body item, only from his list; 3–6 dry humour beats, none in sensitive items | P23–P26 | |
| Pace | Words ÷ 175 (Telugu) or ÷ 165 (English) within ±10% of target; body sentences 10–14 words, hook under 10 | P21, P27 | |
| Stance | Excited, safety-first, practical about jobs; one of his stance lines ("control మీ దగ్గర…", "tasks, not the person") | P28 | |
| CTAs and outro | Mid-video ask after item 3–6 with the "interrupt … sorry · 90% of the viewers" template; one specific comment question; outro 25–40 s, "idannamata ee week AI news" → one takeaway → upload line with `[TEAM: upload day + time]` → verbatim sign-off; no recap | P08 | |

**Pass:** Facts = 2, no other line below 1, and a total of at least 22 out of 28.
(Production cues, P30: `[ON SCREEN]` / `[CLIP]` marks are checked, but not scored.)

## Quick counts to run (Telugu script, written in English letters)
Run `python3 tools/script_stats.py scripts/<folder>/te.md`. It reports:
- **English share** per section and overall (target 30–48 per section, ≈39 overall). Words it
  counts as Telugu are listed last; add any missed English word to `tools/roman_english_words.txt`.
- **annamata and "ante" per minute** (targets ≈2.6 and ≈2), kada, hearsay -anta.
- **Forbidden forms:** chesaru, chesadu, untundi, ayyaru, guys, bro, insane, next level, amazing.
- Sentence lengths, and annamata on two lines in a row.
Also check: no Telugu letters in `te.md`, and the fixed spellings from `tbd-telugu-script`.

## English reference copy
Not scored on style. Check parity only: the same sections, facts, numbers, hedges, opinions and
`[CHECK]` marks as `te.md`, in readable English.

## Output
```
QA — <file> — total xx/28 — PASS/FAIL
Counts: English xx% · అన్నమాట x.x/min · self-Q&A x.x/min · est. runtime mm:ss
Fixes:
1. <line or section> — <what's wrong> — <fix>
```
Then apply the fixes and re-score once.

## Sounds-like-him test
Put three random lines from the script next to three real lines from `transcripts/ep05b-*.md` or
`ep06-*.md`, without labels. If the script lines are obviously the odd ones out (too formal,
too long, coastal verbs, no "అంటే" rhythm), the Language score can't be above 1.
