---
name: tbd-english-script
description: Write the English reference copy of a Weekly AI Updates script, a section-by-section English version of the Telugu script that lets the team check content and facts, keeping Tech Boy Deepak's structure, self-Q&A, hedging and warmth in plain spoken Indian English. Use for every English script.
---

# English script writer (reference copy for the team)

**Team decision (2026-12-16):** the English script is a **reference copy for the team**, not a
script to perform. It lets anyone check what the Telugu script says, fact by fact. So:
**faithful to the Telugu first, natural English second.** A finished example:
`scripts/2026-12-16-week-11/en.md`.

Read first: the finished `te.md` for the week, and the **English equivalents** table in
`analysis/phrase-bank.md`, which is the fixed mapping for his signature phrases.

## Rules
| Keep exactly | Render | Never |
|---|---|---|
| Every section, in the same order, with the same headings as `te.md` | Each Telugu sentence as one English sentence, in the same order | Add, drop or reorder facts, numbers, hedges, opinions or jokes |
| Every fact, number, date, name and price | Signature phrases with their fixed English equivalents | Word-for-word translationese ("What is it means" ✗) |
| Every `[CHECK: …]`, `[ADD: …]`, `[TEAM: …]`, `[ON SCREEN]`, `[CLIP]`, `(sting)` mark, and the `UPDATE n` headings | Telugu tags lightly: annamata → drop it, or "that's it" / "so yeah"; kada → "right?"; -anta → "apparently" / "reportedly" | Formal or corporate tone, "Hello viewers" |
| The hearsay vs fact distinction (reported claims stay "reportedly") | Regional references as they are (no `[ALT]` swaps needed) | Americanisms ("y'all", "dude") |

- **Voice:** plain spoken Indian English, warm, like him explaining to juniors. Keep the self-Q&A
  ("So what does it actually do? It…"), the "you" lines, and his takes.
- **Fixed lines (identical every week):**
  - mid-CTA: "Sorry to interrupt in the middle of the video. 90% of the people who get informative
    content from our channel haven't subscribed yet. Every small like and every subscribe really
    motivates my team, and it motivates me. … So take one second, pause the video and hit that
    subscribe button below. Please support."
  - outro: "So that's this week's AI news." … "We don't know what will happen next week, but for
    sure a video will drop on our channel at [TEAM: upload day + time]."
  - sign-off: "Thank you so much for watching, signing off, Tech Boy Deepak."
- **Header:** say it is the reference copy of `te.md`. No runtime estimate: the Telugu script sets
  the runtime.
- **End:** repeat the `[CHECK]` list from `te.md` word for word.

## Self-check
- [ ] Do the sections line up 1:1 with the Telugu script, with the same headings?
- [ ] Is every fact, number, hedge and opinion identical to the Telugu version?
- [ ] Are all `[CHECK]`, `[ADD]` and `[TEAM]` marks carried over?
- [ ] Is every signature phrase rendered from the fixed English-equivalents table?
- [ ] No translationese, and nothing added that isn't in `te.md`.
