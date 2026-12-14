---
name: tbd-style-analysis
description: Method for analysing Weekly AI Updates transcripts down to the atomic level on all 30 style parameters, then writing the evidence-backed findings into tbd-style-dna. Use after transcripts are ingested, or whenever a new episode is added.
---

# Style analysis: from transcripts to DNA

Inputs: segmented transcripts in `transcripts/`, numbers in `analysis/stats.md`.
Outputs: one sheet per episode in `analysis/per-video/epNN.md`, a synthesis in
`analysis/cross-video-synthesis.md`, and the updated `skills/tbd-style-dna/SKILL.md`
(Findings, Rule, Confidence and the Voice card).

## Principles
1. **Evidence or it doesn't exist.** Each finding is `EPnn [mm:ss] "verbatim quote" → observation`.
   No quote, no finding.
2. **Count, don't vibe.** Where a parameter can be counted (WPM, items, seconds, intensifiers
   per minute, questions per minute, Latin-token share), give the number.
3. **Separate the constant from the variable.** The DNA is what repeats. Something seen once is
   a C1 variation, so record it but don't turn it into a rule.
4. **Watch the drift.** The series evolved (the title formula changed at Ep 03). When later
   episodes differ from early ones, the **latest episodes win** and the change is logged.
5. **Don't clean the voice.** Fillers, repetition and broken grammar are data, not noise.

## Per-episode pass (one sheet per episode)

Use `analysis/per-video/TEMPLATE.md`. Work through the transcript in four passes. Each pass
looks for different things, so don't merge them:

| Pass | Parameters | What you do |
|---|---|---|
| 1. Skeleton | P01–P08, P29, P30 | Use the section table. Tag the beat order inside every news item (P05). Log every bridge phrase (P06), open loop (P07), CTA (P08) and screen cue (P30). |
| 2. Explanation | P09–P16 | For each news item, list each term defined and the device used (P10), each example and its domain (P11), the "why it matters" line (P12), any comparison (P13), how numbers are said (P14), source signals (P15), and his opinion (P16). |
| 3. Language | P17–P22 | Take three 60-second samples (one from the hook/intro, two from the body). For each, count Telugu vs English words by hand and mark the switch points. Use the n-gram table for P18. Count questions (P20). Measure sentence length (P21). Note dialect markers (P22). |
| 4. Emotion and pace | P23–P28 | Tag every section with one emotion (P23/P24). Count intensifiers (P25) and humour beats (P26). Read the pace curve and section WPM (P27). Quote every stance statement about AI (P28). |

## Cross-episode synthesis
For every parameter:
- Put the per-episode observations side by side (a table with one column per episode).
- Write the **pattern** in one sentence, with a confidence of C3 (5+ episodes), C2 (3–4) or C1 (1–2).
- Write the **Rule** as an instruction a writer can follow: what, where, how often, with the
  exact phrases to reuse and the phrases to avoid.
- Note any **drift** from early to recent episodes.

Then write the **Voice card** at the bottom of the DNA file (about 15 lines). It is what
`tbd-research-to-script` reads first.

## Phrase bank
Collect every reusable phrase into `analysis/phrase-bank.md`, grouped by function:
hook openers · greetings · count promises · bridges · definition lead-ins · example
lead-ins · impact lines · reaction exclamations · opinion lead-ins · CTA lines · sign-offs.
For each phrase give the verbatim Telugu/Tenglish, a Roman transliteration, the English
meaning, a count, and the episodes it appears in. The Telugu writer pulls from this bank.
The English writer pulls from the meaning column, never from a word-for-word translation.

## Done when
- All 30 parameters have Findings with at least one quote, a Rule, and a Confidence of C1 or higher.
- No `PROVISIONAL` line is left unconfirmed or uncorrected.
- The Voice card and phrase bank are filled in.
- The status table at the top of the DNA file is updated.

## Adding a new episode later
1. Ingest it with `skills/tbd-transcript-ingest/SKILL.md` (json3 → restore_english → markers).
2. Re-run `python3 -I tools/transcript_stats.py transcripts/ep*.md --out analysis/stats.md`.
3. Write `analysis/per-video/epNN.md` from the template (the 7 existing sheets show the depth expected).
4. Update the side-by-side tables in `analysis/cross-video-synthesis.md`. Change a DNA rule only
   when the new episode moves a pattern's confidence, or shows a format change (latest wins).
5. Add new phrases to the phrase bank and new on-air definitions to the glossary.
