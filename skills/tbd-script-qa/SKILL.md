---
name: tbd-script-qa
description: Score a Weekly AI Updates script (Telugu or English) against the 30-parameter Tech Boy Deepak style DNA and the fact rules, then list fixes. Use before delivering any script, or when the user asks "does this sound like him?".
---

# Script QA scorecard

Score each line 0–2. **0** missing or wrong, **1** present but off-pattern, **2** matches the DNA.
A parameter whose DNA findings are still pending is scored against its `PROVISIONAL` rule
and marked `(prov)`.

| Group | Check | Params | Score |
|---|---|---|---|
| Facts | Every claim traceable to the research dump; gaps marked `[CHECK]`; rumours labelled | P15 | must be 2 |
| Packaging | Title follows the formula, escalates, matches the top story; hook pays it off within 15 s | P29, P01 | |
| Architecture | Intro length, count promise accurate, running order logic, hero/quick ratio | P02–P04 | |
| Beats | Every hero item has the measured beat order; quick items compressed correctly | P05 | |
| Flow | Bridges rotate and match the bank; open loop set up and paid off | P06, P07 | |
| Explaining | Each new term defined in his style; at least one relatable example per hero item; "why it matters" on every item | P09–P12 | |
| Data | Comparisons supported; numbers spoken in his convention | P13, P14 | |
| Opinion | A take on each hero item at his certainty level | P16 | |
| Language | Code-mix share within ±10 pts; no bookish Telugu; phrases at the measured rate; address words right | P17–P22 | |
| Emotion | Arc follows the plan; emotion fits each category; hype ceiling respected; humour placed safely | P23–P26 | |
| Pace | Runtime estimate within ±10% of target; sentence length on target; `(pause)` marks at reveals | P21, P27 | |
| Stance | Thesis restated and resolved the way P28 shows | P28 | |
| Outro | Loop closed, specific engagement question, single CTA, verbatim sign-off | P08 | |
| Production | `[VISUAL]` cues wherever a screen or demo exists | P30 | |

**Pass:** Facts = 2, and no other line below 1, and a total of at least 22 out of 28.

## Output
```
QA — <file> — total xx/28 — PASS/FAIL
Fixes:
1. <line or section> — <what's wrong> — <fix>
```
Then apply the fixes and re-score once.

## Sounds-like-him test
Put three random lines from the script next to three real lines from the transcripts
(`transcripts/`). If the script lines are obviously the odd ones out (too formal, too long,
wrong words), the Language score can't be above 1.
