---
name: tbd-feedback-loop
description: After each shoot, compare the script Tech Boy Deepak actually read (his rewrite) with the script we sent, log every difference, and turn the repeatable ones into skill updates, so each week's script needs fewer edits. Use whenever the user sends a shot script, a "final script", or the published video of an episode we scripted.
---

# Weekly feedback loop: his shot script → better skills

The scripts we write are a first draft. He rewrites them "in his own language" before shooting.
His rewrite is the best evidence we will ever get of how he wants a script to read, better than
the transcripts, because it shows what he *writes* for himself to read. This skill turns each
rewrite into rules.

Ledger of everything learned so far: `analysis/feedback/README.md`. Read it before writing any
new script (the research workflow already does).

## 1. Intake (save before you think)
1. Save his file as is: `scripts/<week folder>/shot.<pdf|docx|txt>`. Use the folder of the script
   we sent for that episode.
2. Transcribe it to `scripts/<week folder>/shot.md`, **word for word**:
   - keep his spellings, typos, `..` pauses and capitals;
   - only change the layout: one sentence per line;
   - turn each of his labels into a `## UPDATE n: <Company>, <what>` heading, his own label kept
     as `[His label: "…"]`;
   - put notes to himself, like "( Video here … )", on their own lines;
   - frame the body with the two `---` lines;
   - end with a note on what was not in his doc (hook, CTA, outro, demo).
   PDF text: `pdftotext file.pdf out.txt`. `scripts/2026-12-16-week-11/shot.md` is the model.
3. If the video is already live and he gives the link, ingest its transcript with
   `tbd-transcript-ingest` as a new episode. That adds a third layer, what he *said*, and §4
   below uses it.

## 2. Measure
```
python3 tools/script_stats.py scripts/<folder>/te.md
python3 tools/script_stats.py scripts/<folder>/shot.md
python3 tools/compare_shot.py scripts/<folder>/te.md scripts/<folder>/shot.md
```
- `script_stats` gives the per-section words, English share, numbers said, annamata, ante,
  kadha, first person and spelling drift, for both scripts.
- `compare_shot` gives:
  - for each of his sections, which of our sections it drew on;
  - the share of his words that were **kept / edited / new**;
  - how much of each of our sections he used;
  - every one of his new lines.
- The matching is rough (sound skeletons, similarity thresholds): read the new lines yourself.

## 3. Diff, item by item
Write `analysis/feedback/<week folder>.md`, following `analysis/feedback/2026-12-16-week-11.md`:
1. **Headline numbers:** ours vs his (words, segments, English, annamata, ante, kadha, -anta,
   first person, sentence length, kept/edited/new).
2. **Running order:** his order next to ours. Show every move, cut and addition, then name the
   logic behind his order.
3. **Per item:** what he kept, cut, added, and how he reworded it. Quote him exactly.
4. **Language:** spellings that differ from our house list (with counts), new phrases, layout habits.
5. **Explaining:** examples, definitions, numbers kept and dropped, hedges.
6. **His own additions:** facts not in the research. These become `[ADD]` slots and research
   asks, **never** facts we fill in ourselves.
7. **Engagement:** CTAs, comment asks, promises, demo.
8. **What he kept:** the rules that held. Confirmation matters as much as change.
9. **Rules learned:** a table of rule, evidence and the skill it goes into.
10. **Open questions** for the team.

## 4. Decide what becomes a rule
| Pattern | What to do |
|---|---|
| He changed the same kind of thing 2+ times in one script (a spelling, a phrase, a cut) | New rule, **T1** (trial) |
| A T1 rule shows up again in a later week | Promote it to **T2** (confirmed) |
| A later week contradicts a rule | Mark it **X** or narrow it; note both weeks |
| One-off content choice (this week's story) | Log it; not a rule |
| He added a fact that isn't in the research | Not a rule to copy. Make an `[ADD: …]` slot type and a research ask |
| His written script and his speech differ (once the video is live) | Write the *script* rule from his doc, and keep the DNA (speech) as is |

- **Never change a measured DNA number** (`tbd-style-dna`) from one shot script. Those describe
  his speech. Write the written-script rule in the writing skills, and note the gap in the DNA's
  "Human edits" paragraph.
- **The fact rule still holds.** He may add his own knowledge; we may not. We only make room for it.

## 5. Update the skills
For every rule in the table:
1. Edit the skill it belongs to (`tbd-telugu-script`, `tbd-story-architecture`,
   `tbd-explainer-craft`, `tbd-emotion-tonality`, `tbd-transitions-pacing`, `tbd-outro-cta`,
   `tbd-research-to-script`, `tbd-script-qa`, `scripts/TEMPLATE.md`).
2. Tag the line with its ledger number, e.g. "(L07)", so it can be traced or retired later.
3. If the rule is measurable, add a check to `tools/script_stats.py`. Spelling drift is a regex
   table there.
4. Add his new phrases to `analysis/phrase-bank.md` under "Written forms from his shot scripts".
5. Update `analysis/feedback/README.md`:
   - a row in the convergence table;
   - new and promoted rules in the ledger;
   - open questions.
6. Update the status lines in `CLAUDE.md` and the "Human edits" paragraph in `tbd-style-dna`.

Don't rewrite the week's `te.md`: it is the record of what we sent. The next week's script shows
whether the skills learned.

## 6. Report back
In chat, keep it short:
- the convergence number (kept + edited) and how it moved;
- the 5–8 most important things learned;
- which skills changed;
- the open questions, if any;
- the file paths.

Commit and push as the repo's git rules say.

## Done when
- [ ] `shot.<ext>` and `shot.md` saved; `shot.md` is word for word
- [ ] both stats runs and the comparison run
- [ ] `analysis/feedback/<week>.md` written, with all ten sections
- [ ] every rule is in the ledger with a status, and in at least one skill with its tag
- [ ] the convergence table has the new row
- [ ] CLAUDE.md status updated
