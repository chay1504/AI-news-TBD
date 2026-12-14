---
name: tbd-style-dna
description: The 30-parameter style DNA of Tech Boy Deepak's Weekly AI Updates videos (hook, structure, explanation, Telugu/English voice, emotion, pacing, packaging). Load this first before writing, reviewing or analysing any AI-updates script.
---

# TBD Weekly AI Updates: Style DNA (30 parameters)

This file is the single source of truth for how the presenter tells AI news. Every other
skill reads from it. `tbd-style-analysis` writes to it.

## Status: framework ready, findings pending transcripts

| Item | State |
|------|-------|
| 30-parameter framework (what to measure, how) | ✅ done |
| Title-level evidence (7 real titles) | ✅ done, in `transcripts/videos.md` |
| Transcript evidence (hook, body, voice, pacing) | ⏳ **pending**: no transcripts in `transcripts/` yet |
| Numeric baselines (WPM, segment seconds, code-mix %) | ⏳ pending `tools/transcript_stats.py` |

**Rule for anyone using this file:** a line marked `PROVISIONAL` is a hypothesis taken from the
titles or the creator profile. It is not evidence from the videos. When a transcript contradicts
it, the transcript wins. Replace the line and record the evidence (episode + timestamp).

### Confidence scale used below
- **C3** seen in at least 5 of 7 episodes, so it is a firm rule
- **C2** seen in 3–4 episodes, so it is a strong tendency
- **C1** seen in 1–2 episodes, so treat it as a variation and don't force it
- **C0** provisional, not yet checked against a transcript

---

## How each parameter is recorded

```
### Pxx — Name
Definition: what this parameter covers
Measure:    the atomic things to count, time or quote in every transcript
Findings:   evidence lines, each "EPnn [mm:ss] "quote" → observation"
Rule:       the writing rule that follows from the findings (what to do, how often, where)
Confidence: C0–C3
```

---

## A. Architecture (macro structure)

### P01 — Cold-open hook (0:00–0:15)
Definition: the first words before any greeting. How he stops the scroll.
Measure: hook length in seconds and words; hook type (shock claim / question / stat / "AI is ___" thesis / teaser montage of the week's news); whether it names a specific news item; the first word spoken; whether it repeats the title's promise.
Findings: _pending_
PROVISIONAL (C0): the titles from Ep 03 on all use the thesis "AI is <escalating>", so the hook probably states that week's version of the thesis, then backs it with 1–2 of the most shocking items.
Rule: _pending_

### P02 — Intro and series framing
Definition: what happens between the hook and the first news item.
Measure: greeting phrase (verbatim); whether the week number is said; whether the news count is promised ("13+ updates"); "stay till the end" style asks; subscribe ask placement (intro or outro); intro length in seconds.
Findings: _pending_
Rule: _pending_

### P03 — Story selection and running order
Definition: how many items per episode and the logic of their order.
Measure: item count per episode; the category of each item (model launch, product feature, robotics, policy, money/funding, India-specific, celebrity/deepfake, jobs); where the biggest item sits (first, middle, last); whether related items are clustered (all OpenAI together); whether the order escalates.
Findings: _pending_
PROVISIONAL (C0): Ep 05a promises "13+" items, so the episodes are dense, quick-fire roundups rather than 3–4 deep dives.
Rule: _pending_

### P04 — Time budget
Definition: how screen time is split.
Measure: seconds for hook, intro, each news item and outro; ratio of hero items to quick-fire items; total runtime. Run `tools/transcript_stats.py` once the section markers are filled in.
Findings: _pending_
Rule: _pending_

### P05 — Segment anatomy (the inside of one news item)
Definition: the repeatable micro-structure of a single news story.
Measure: for each item, tag the beats in order: **Headline** · **Who** (company/person) · **Context/backstory** · **What's new** · **How it works** · **Example/demo** · **Why it matters to YOU** · **His reaction/opinion** · **Bridge to next**. Record which beats are present and in what order.
Findings: _pending_
Rule: _pending_

### P06 — Transitions between stories
Definition: the bridge from one item to the next.
Measure: exact bridge phrases (verbatim, e.g. "next news enti ante…"); numbered vs narrative transitions; whether a transition carries a teaser ("ee next news inka shocking").
Findings: _pending_
Rule: _pending_

### P07 — Retention devices
Definition: what keeps people watching.
Measure: open loops ("last lo oka big news undi") with set-up and pay-off timestamps; pattern interrupts (sound, joke, sudden question); callbacks to earlier items or earlier episodes.
Findings: _pending_
Rule: _pending_

### P08 — Outro and call to action (CTA)
Definition: how the episode ends.
Measure: whether the week is summarised; a final opinion; the CTA type (subscribe / comment / share / follow on Instagram / comment-a-keyword); a next-week tease; the sign-off phrase (verbatim); outro length.
Findings: _pending_
PROVISIONAL (C0): on Instagram he leans on comment-a-keyword funnels ("Comment 'LINK'"). Check whether the YouTube outro does the same.
Rule: _pending_

---

## B. Explanation craft

### P09 — Context and backstory depth
Measure: seconds spent on "what happened before" per item; whether he assumes viewers already know the company or model; any phrases like "mundu… ippudu…".
Findings: _pending_
Rule: _pending_

### P10 — Definition style
Definition: how he defines jargon (LLM, agent, AGI, open-source, parameters, tokens…).
Measure: for every technical term, record (a) whether it is defined, (b) the device used: a one-line plain definition, analogy first, an example first, or a "simple ga cheppali ante…" lead-in, (c) its length in words, (d) whether it is defined again in later episodes.
Findings: _pending_
PROVISIONAL (C0): a viewer survey on the team's Drive says "Definitions anni clear cheptav… simple and relevant examples tho". Clear definitions are a known strength, so this parameter gets extra weight.
Rule: _pending_

### P11 — Example and analogy sourcing
Measure: list every example and analogy, tagged by domain (student life / exams / jobs / Telugu cinema / cricket / Hyderabad and local life / family / money / pop culture / global); its specificity (named thing vs generic); whether it is second-person ("meeru oka student anukondi").
Findings: _pending_
Rule: _pending_

### P12 — Impact framing ("so what?")
Measure: per item, who he says is affected (students / jobs / India / Telugu people / everyone / businesses); the exact "idi mana ki enduku important ante…" style phrases; whether a practical action is given ("try cheyyandi", "free ga use cheyochu").
Findings: _pending_
Rule: _pending_

### P13 — Comparison framing
Measure: comparisons to competitors (vs ChatGPT, vs Google), to the past (before/after), India vs the world; how often and how strongly he picks a winner.
Findings: _pending_
Rule: _pending_

### P14 — Numbers and data handling
Measure: how big numbers are said (crores/lakhs vs millions/billions; dollars converted to rupees or not); whether he rounds; whether he dramatises numbers ("almost 1 lakh crore!"); date and version naming.
Findings: _pending_
Rule: _pending_

### P15 — Source and credibility signals
Measure: phrases that attribute a source ("official ga announce chesaru", "report prakaram"); how he marks rumours vs confirmed news; mentions of CEOs by name; "nenu try chesanu" first-hand claims.
Findings: _pending_
Rule: _pending_

### P16 — Opinion, verdict and prediction
Measure: per item, whether he gives a personal take (yes/no, length); prediction phrases ("future lo…"); hedging vs certainty.
Findings: _pending_
Rule: _pending_

---

## C. Language and voice

### P17 — Code-mix ratio and switch rules
Definition: the mix of Telugu and English.
Measure: the Latin-token share from `transcript_stats.py` (a lower bound); a hand count over three 60-second samples per episode; which word classes stay English (nouns? verbs like "launch chesindi"? adjectives like "crazy"?); which never do; whether full English sentences appear.
Findings: _pending_
PROVISIONAL (C0): the creator profile says Tenglish captions and English titles. Tech nouns and hype adjectives likely stay English while grammar, verbs and connectors are Telugu ("OpenAI oka crazy model launch chesindi").
Rule: _pending_

### P18 — Signature phrases and verbal tics
Measure: phrases that recur in 2 or more episodes (from the cross-episode n-gram table); openers, closers, fillers ("basically", "actually", "ante"), and catchphrases. Log each one verbatim with its count and episodes.
Findings: _pending_
Rule: _pending_

### P19 — Audience address and relationship
Measure: pronouns and addresses (meeru / manam / guys / friends / "mana Telugu vallu"); the share of sentences in second person; big-brother moves (advice, warnings, "nenu cheptunna kada").
Findings: _pending_
PROVISIONAL (C0): the profile describes a big-brother "anna" tone that puts students first.
Rule: _pending_

### P20 — Rhetorical questions and interaction
Measure: questions per minute (by hand, because auto-captions lack "?"); question types (curiosity: "idi ela possible?", opinion: "meeru emanukuntunnaru?", challenge); comment prompts and where they sit.
Findings: _pending_
Rule: _pending_

### P21 — Sentence rhythm and syntax
Measure: average words per sentence on hand-segmented samples; fragment use ("Crazy kada?"); repetition for emphasis ("chala chala fast"); lists of three; sentence-final particles (kada, ani, anta, ra).
Findings: _pending_
Rule: _pending_

### P22 — Register and dialect
Measure: colloquial vs bookish Telugu; Telangana vs Andhra markers (e.g. "undi/untadi", "cheptha/chepta", "enti/emiti"); slang; respect level (meeru vs nuvvu).
Findings: _pending_
Rule: _pending_

---

## D. Emotion and delivery

### P23 — Episode emotional arc
Measure: tag each section with one primary emotion (awe / excitement / concern / fear / humour / pride / urgency) and plot it across the runtime; note the peak and how it ends.
Findings: _pending_
Rule: _pending_

### P24 — Emotion-to-news mapping
Measure: a table of news category → emotion used (e.g. model launch → excitement; deepfake/celebrity misuse → concern/warning; job loss → serious + reassurance; robotics → awe; India-specific → pride).
Findings: _pending_
PROVISIONAL (C0): Ep 02 is tagged #jhanvikapoor next to #ainews, which suggests a celebrity deepfake or AI-misuse story told as a warning.
Rule: _pending_

### P25 — Hype calibration
Measure: the intensifier vocabulary (crazy, insane, shocking, mind-blowing, chala dangerous, next level…) with counts per minute; superlatives; where he deliberately holds back.
Findings: _pending_
PROVISIONAL (C0): the title emoji (‼️ 🚨 😱 🤯) and the words "out of CONTROL" / "Too FAST" / "Unpredictable" point to high-alarm hype at the packaging level. Check whether the body is calmer than the title.
Rule: _pending_

### P26 — Humour and personality
Measure: jokes, sarcasm, Telugu movie dialogue or meme references, self-deprecation; count and type per episode.
Findings: _pending_
Rule: _pending_

### P27 — Pacing and energy
Measure: overall WPM; the pace curve (per minute); WPM per section (hook vs body vs outro); pauses longer than 1.5 s; sections where he speeds up (lists, quick-fire) or slows down (big reveals).
Findings: _pending_
Rule: _pending_

### P28 — Stance on AI
Measure: recurring thesis statements about AI (fear / wonder / practical optimism / "adapt or be left behind"); how each episode resolves the tension between alarm and reassurance.
Findings: _pending_
PROVISIONAL (C0): the title thesis gets stronger each week: out of control → evolving too fast → moving faster than expected → unpredictable. The body likely resolves it as "don't panic, learn it and use it" (fits his student-first brand). Must be verified.
Rule: _pending_

---

## E. Packaging and production

### P29 — Title, thumbnail and hook alignment
Findings (from titles, real data):
- EP03–EP06 [title] use the "AI is <escalating state>" formula, which puts acceleration and alarm in the title.
- One word in CAPS (CONTROL, FAST); 1–2 alarm emoji (‼️ 🚨 😱 🤯).
- EP05a [title] "13+ AI Updates this week ( Must Know )" uses a count promise plus fear of missing out.
- The series tag has settled on "AI Updates Week-NN".
Measure (pending): whether the spoken hook repeats or pays off the title's promise within 15 s.
Rule (C2 from titles): title = `AI is <new escalating state> <‼️|🚨> | AI Updates Week-NN`. Never reuse a previous week's state. The state must be justified by the week's top story.

### P30 — Visual and screen cues
Measure: spoken references to on-screen material ("screen meeda chudandi", "ee video chudandi"); demo moments; how many items get a visual vs talking head only.
Findings: _pending_
Rule: _pending_

---

## Voice card (one-screen summary for writers)

_Fill this in last, after P01–P30 have findings. Keep it to about 15 lines: the 3 hook
patterns, the segment beat order, the 10 most characteristic phrases, the code-mix rule,
the emotion map, and the WPM target._

_pending_
