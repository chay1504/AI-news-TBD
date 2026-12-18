---
name: tbd-style-dna
description: The 30-parameter style DNA of Tech Boy Deepak's Weekly AI Updates videos (hook, structure, explanation, Telugu/English voice, emotion, pacing, packaging), measured from 7 real episodes. Load this first before writing, reviewing or analysing any AI-updates script.
---

# TBD Weekly AI Updates: Style DNA (30 parameters)

This file is the single source of truth for how the presenter tells AI news. Every other
skill reads from it. `tbd-style-analysis` writes to it.

## Status: measured from 7 episodes (2026-12-14)

| Item | State |
|------|-------|
| 30-parameter framework | ✅ done |
| Transcripts (7 episodes, timestamped, English words restored) | ✅ `transcripts/ep*.md` |
| Per-episode DNA sheets (every parameter, quoted with timestamps) | ✅ `analysis/per-video/ep*.md` |
| Numeric baselines (WPM, section timings, code-mix, pauses) | ✅ `analysis/stats.md` |
| Phrase bank and on-air glossary | ✅ `analysis/phrase-bank.md`, `analysis/glossary.md` |
| Cross-episode patterns | ✅ `analysis/cross-video-synthesis.md` |

**Evidence base:** 7 episodes, 2:06:08 of speech, 21,898 words. Episodes are written EP01,
EP02, EP03, EP04, EP05a, EP05b and EP06 (the order is explained in `transcripts/videos.md`).
A quote like `EP04 [01:21]` points to that line in `transcripts/ep04-*.md`. Quotes are as
spoken, Telugu with English words in Latin script. Captions have no punctuation of their
own and some words are mis-heard; `[ASR?]` marks a doubtful word.

**Team decisions (2026-12-16):** scripts are written in English letters (Roman Tenglish); the
English script is a reference copy for the team; the upload slot is left as
`[TEAM: upload day + time]`; demos are written by the team, never scripted. The findings below
are unchanged: they describe what he does on camera.

**Human edits (from 2026-12-18):** after each shoot he sends the script he actually read, his
rewrite of ours. `skills/tbd-feedback-loop/SKILL.md` compares it with what we sent, and
`analysis/feedback/README.md` keeps the rules learned (L01–) and the convergence number.
**This file describes how he speaks; the ledger describes how he writes the page he reads.**
Where they differ, follow the ledger for the written script. Week-07 differences:
- he writes annamata only at item closers (0.2/min written against 2.6/min spoken);
- his written body is ≈1,700 words, and he expands it on camera;
- he uses his own Roman spellings (occhindi, chestadi, kadha);
- he writes more first person;
- he picks Telugu-cinema examples.
The numbers below stay as measured.

**The newer episodes win.** The format changed between EP01 (a launch episode) and EP06.
Where they disagree, follow EP04–EP06, and treat EP01-only habits as history.

### Confidence scale
- **C3** seen in at least 5 of 7 episodes, so it is a firm rule
- **C2** seen in 3–4 episodes, so it is a strong tendency
- **C1** seen in 1–2 episodes, so treat it as a variation and don't force it

### How each parameter is recorded
```
### Pxx — Name
Definition: what this parameter covers
Findings:   evidence, each "EPnn [mm:ss] "quote" → observation"
Rule:       the writing rule that follows (what to do, how often, where)
Confidence: C1–C3
```

---

## Numbers at a glance

| | EP01 | EP02 | EP03 | EP04 | EP05a | EP05b | EP06 | **Use** |
|---|---|---|---|---|---|---|---|---|
| Runtime | 11:35 | 16:51 | 15:06 | 14:32 | 18:54 | 21:15 | 27:55 | **15–20 min** of news (+ an optional demo) |
| Words | 2,075 | 2,976 | 2,719 | 2,382 | 3,391 | 3,661 | 4,694 | **≈175 words per minute of runtime** |
| WPM overall | 179 | 177 | 180 | 164 | 179 | 172 | 168 | **175** (body 174–180) |
| English share | 40% | 39% | 39% | 37% | 42% | 39% | 39% | **≈39% of words in English** |
| News segments | 7 | 11 | 9 | 9 | 11 (15 stories) | 12 | 8 (12 parts) | **9–11** |
| Hook (s) | 22 | 63 | 55 | 82 | 61 | 65 | 80 | **55–80 s** |
| Intro (s) | 41 | 28 | 6 | 15 | 8 (+17 CTA) | 15 spoken | 10 (+47 graphic) | **10–25 s** |
| Outro (s) | 32 | 56 | 50 | 29 | 29 | 28 | 22 | **25–40 s** |
| అన్నమాట (incl. fused "-న్నమాట") | 29 | 37 | 39 | 41 | 54 | 49 | 75 | **≈2.6 per minute** spoken (written script: closers only, L02) |

---

## A. Architecture (macro structure)

### P01 — Cold-open hook
Definition: everything before the greeting or the first news item. How he stops the scroll.
Findings:
- **Teaser montage in 6/7 episodes (EP02–EP06).** 5–12 one-line teasers of the week's
  stories, about 6 s each, in 55–82 s and 140–190 words. EP01 alone opened with a greeting
  and a pitch ("hey guys welcome to AI tech news one").
- **First line is a shock claim or a wonder question, never "hi".**
  EP02 [00:00] "ఇప్పటి నుంచి AI ని AI అని పిలవద్దంట SI అని పిలవాలంట" ·
  EP04 [00:00] "ఒక AI agent CPU లో ఉన్న cache memory use చేసుకొని ఇంకొక agent తో మాట్లాడడం ఏంటి అసలు" ·
  EP06 [00:01] "Elon Musk already singularity లో ఉన్నామంటున్నాడు." → [00:03] "అసలు ఈ singularity అంటే ఏంటి?"
  EP04 and EP05a put "welcome to AI news week N" in front of the first teaser.
- **Teasers are separately recorded, not cut from the body** (EP05b, EP06: the wording differs
  from the body). They state the claim in reported form (-అంట) and end on a question or a
  number: EP05a [00:16] "valuation ఎంతో తెలుసా?", EP03 [00:32] "అసలు ఈ robots ఏం చేస్తాయి?"
- **1 English news clip** sits inside the hook in EP02, EP03, EP04 and EP06 (an anchor or the
  newsmaker speaking, 3–10 s).
- **The montage ends with an astonishment line, then a rally.**
  EP03 [00:51] "ఒక్కొక్క update చూస్తుంటే మనం 2026 లో ఉన్నామా 2050 లో ఉన్నామా అర్థం అయతలేదు నాకు" ·
  EP04 [01:09] "ఇదంతా just one week లోనే జరిగింది నేను కూడా ఆశ్చర్య పోయిన" ·
  EP06 [01:11] "video last లో … three minutes tutorial కూడా చూపిస్తా. అస్సలు miss అవ్వకండి."
  Then "ఇక మొదలెడదామా let's go" (EP03, EP04, EP05a) or "let's dive into the video" (EP01, EP02, EP04).
- **The hero is held back.** The biggest money or hashtag story is often teased last or
  not at all, and some teasers are never paid off (EP03 "1 trillion dollars loss", EP05a
  "₹23,000 crores", EP05b passwords).
- No అన్నమాట in the hook: sentences are short (8–9 words against 11–14 in the body).
Rule: open cold on the strangest true claim of the week, phrased as reported (-అంట) or as
an "అసలు … ఏంటి?" question. Stack 6–9 one-line teasers in the running order of the body,
skipping the closer. Each teaser is 1–2 short sentences ending on a hook word (a number,
a "తెలుసా?", a "twist"). Put one 3–10 s English clip in if the research has one. End with one
astonishment line ("ఇదంతా just one week లోనే…") or an open-loop promise for a demo, then
"ఇక మొదలెడదామా? let's go." Target 55–75 s. Every teaser must be paid off in the body.
Confidence: C3 (montage), C2 (clip in hook), C2 (astonishment closer)

### P02 — Intro and series framing
Definition: what happens between the hook and the first news item.
Findings:
- **Short: 6–28 s of speech.** The greeting drifted: EP01 "hey guys welcome to AI tech news
  one" → EP02 "welcome to AI tech news" → EP04 [01:21] / EP05a [00:00] "welcome to AI news
  week N" → EP06 [01:25] "welcome back to AI news featuring Tech Boy Deepak". EP03 and EP05b
  have no greeting at all.
- **Week number:** said only in EP04 and EP05a. **News count:** never promised in words,
  even when the title says "13+" (EP05a).
- **Fear of missing out plus a series promise:** EP04 [01:21] "ఇప్పటి నుంచి AI కి సంబంధించిన
  updates తెలుసుకోలేదు అనుకోండి మీరు వెనకబడిపోతారు. so మీకోసం ప్రతి week ఆ week మొత్తం జరిగిన
  AI updates గురించి తీసుకొస్తున్నా." · EP03 [00:59] "మనం ప్రతి week AI news cover చేస్తున్నాం."
- **Subscribe ask in the intro in 3/7** (EP02, EP04, EP05a pre-roll): EP04 [01:32] "మీరు AI లో
  updated గా ఉండాలి అనుకుంటే one second spend చేసి కింద subscribe button కొట్టేసేయండి."
- **Preparation line** (C1): EP05b [01:10] "ఈ సారి paperలు రాసుకొచ్చిన", EP06 [01:20] "… తో
  వచ్చిన ఈ week మొత్తం AI news ని cover చేసినా. చాలా interesting గా ఉండబోతుంది. videoని last
  వరకు చూడండి."
Rule: 2–4 sentences, 10–25 s. "welcome back to AI news featuring Tech Boy Deepak" (current
form) → one line on why to keep up ("వెనకబడిపోతారు") or on this week ("చాలా interesting గా
ఉండబోతుంది") → optionally a one-second subscribe ask → "let's go". No count, no agenda list.
Confidence: C3 (short), C2 (FOMO line), C2 (greeting wording, still drifting)

### P03 — Story selection and running order
Definition: which stories make it, and in what order.
Findings:
- **9–11 segments per episode**, 15 stories in EP05a because related items are folded into
  one segment ("దాంతో పాటుగా…").
- **Company-centred.** The cast is OpenAI, Anthropic/Claude, Google/Gemini, Meta, xAI/Musk,
  Nvidia, Microsoft, China (DeepSeek, Kimi). OpenAI took 36% of EP02's body.
- **Mix every week:** frontier model launches · AI safety or rogue-AI incidents · money (IPO,
  valuation, layoffs) · security breaches (even non-AI: Binance EP04) · geopolitics (US vs
  China) · India angle · robotics · tools you can use.
- **Order is not a steady build.** Common shapes:
  - geography, ending at home: US → China → India (EP02 [12:27] "ఇప్పటి వరకు మనం America నుంచి
    వచ్చిన updates విన్నాం…", [12:56] "ఇప్పుడు India గురించి మాట్లాడుకుంటే");
  - alarm first, a lighter middle, an unease peak late, and good news last (EP03);
  - all hero items first (EP05b: N1–N3, 33% of item time).
- **Company clusters:** same-company items sit together ("Google నుంచి second update",
  EP06 [09:41]; EP05b N4–N5). **Cause chains** link items by consequence (EP01: incident →
  tweet → China → distillation).
- **A hands-on demo or tutorial closes the two newest episodes** (EP05a 146 s, EP06 6:42).
- **India items are pulled forward or framed as "home"**: EP06 [05:46] "second news వచ్చేసి ఇది
  మన home అంటే మన India నుంచి".
Rule: pick 9–11 items. Open with the most alarming or most viral story (the one the hook led
with). Put same-company items next to each other. Keep one India story, either 2nd ("మన home")
or near the end. Put the hero items in the first half. Put a calm "tool you can use" story or
a good-news story last, then the demo if there is one. Fold minor follow-ups into a parent
segment with "దాంతో పాటుగా".
Confidence: C3 (9–11, company cast, mixed categories), C2 (India as home, hero-first), C1 (closing demo, newest format)

### P04 — Time budget
Definition: how the runtime is split.
Findings:
- **Hook 5–9% · intro 1–3% · body 85–90% · outro 2–6%.** The first news starts at 01:01–01:37
  (02:17 in EP06, after a 47 s title graphic).
- **Hero items 100–125 s** (EP02 99.9 · EP03 111 · EP05b 121; EP06 173 without the tutorial),
  **standard items 75–90 s**, **quick items 40–60 s** (EP02 41 · EP03 52 · EP05b 58 · EP06 43).
  Mean segment 78–92 s.
- Typical week: 3–5 hero items, 3–5 standard, 2–4 quick.
- Episodes are getting longer: 11:35 → 27:55. Without the demo, EP06's news run is 20:51.
Rule: hook 60–75 s, intro 10–25 s, body 13–18 min, outro 25–40 s. Hero 100–125 s (290–360
words), standard 75–90 s (220–260 words), quick 40–60 s (120–170 words). A demo, if any,
is 2–4 min and goes after the last news item.
Confidence: C3

### P05 — Segment anatomy (beats inside one news item)
Definition: the order of beats inside a news item.
Findings:
- **Most common order (hero):** Bridge + Headline + Who ("X వాళ్ళు Y అని ఒకటి launch చేసినారు") ›
  Context ("రీసెంట్ గా…", "అసలు ఏం జరిగింది అంటే") › What's new ("speciality ఏంటి అంటే") ›
  Definition or How ("so basic గా X అంటే ఏంటి అంటే…", "simple గా చెప్పాలి అంటే") › Number ›
  Twist (C2) › Reaction or opinion ("దీని నుంచి నాకేం అర్థమయింది అంటే", "నేను ఏం చెప్పాలి
  అనుకుంటున్నా అంటే") › Why it matters to YOU (advice, prediction) › Bridge.
- **Headline in 12/12, 9/9, 9/9** items (EP05b, EP04, EP03). The opinion is the last content
  beat in 7/9 (EP03) and present in 12/12 (EP05b, EP06).
- **Quick items drop** context, definition and opinion: Bridge + Who › Headline › "ఏం చేస్తది
  అంటే" › one example › Bridge (EP04).
- **Opinion bookends** (C2): a short reaction early ("అసలు నేను shock అయిన" EP05b [02:24]),
  then the verdict at the end.
- **Twist beat:** "ఇక్కడే twist వచ్చింది" EP02 [04:57]; "twist ఏంటి అంటే" EP05b [09:32], [15:22];
  "కానీ twist ఇక్కడితో అయిపోలేదు" EP05b [03:35].
Rule: write every hero item in this order: headline-with-company → context (1–3 sentences) →
what's new → one definition → one number → (twist) → his take → what it means for the viewer
→ bridge. Write quick items as headline → what it does → one example → bridge. Every hero
item ends on his take or a "you" line, never on a bare fact.
Confidence: C3

### P06 — Transitions between stories
Definition: how he moves from one story to the next.
Findings:
- **Ordinal then "next":** "first news/update వచ్చేసి…" → "second news వచ్చేసి ఇది కూడా shocking
  news అన్నమాట" (EP02 [03:41]) → "third AI update వచ్చేసి…" → after 3–4 items numbering drops
  to "next update వచ్చేసి <Company> నుంచి అన్నమాట" / "next news ఏంటి అంటే" (21 "next update/news"
  in 6 episodes). EP05b ran "news five" before switching.
- **వచ్చేసి as a topic marker** ("X వచ్చేసి Y" = "X is Y"): in every episode.
- **Company-first bridge:** "next AI news ఏంటి అంటే ఇది Claude నుంచి వచ్చిందన్నమాట" EP05b [12:48];
  same-company sub-bridges "and Google నుంచి second update వచ్చేసి…" EP06 [09:41].
- **Closer before the bridge:** "so Nvidia గురించి అయితే ఇంతే" EP05a [08:20]; "అదన్నమాట Google
  నుంచి update" EP06 [09:41].
- **Teaser adjectives inside bridges:** "ఇది కూడా చాలా చాలా viral అయిన update అన్నమాట"
  EP01 [03:01]; "third update వచ్చేసి చాలా interesting గా ఉంటది" EP03 [04:29].
- **Causal or callback bridges** (C2): "ఎప్పుడైతే … sue చేసిండో ఆ తర్వాత immediateగా…" EP05b
  [06:24]; "మనం last video ఏ updates లో చూసుకుంటే" EP03 [05:40]; race motif "race లోకి Meta
  కూడా enter అవుతుంది" EP02 [07:29].
Rule: number the first 3 items ("first news వచ్చేసి…"), then use "next update వచ్చేసి
<Company> నుంచి అన్నమాట" or "next news ఏంటి అంటే". Close a story with "అదన్నమాట <X> update" /
"<X> గురించి అయితే ఇంతే" before the bridge. Once or twice an episode, bridge by cause ("ఇది
జరిగిన తర్వాత…") or by the race motif instead of a number. Add a one-word teaser ("shocking",
"interesting", "viral") to 1 in 3 bridges.
Confidence: C3

### P07 — Retention devices
Definition: what keeps people watching.
Findings:
- **Hook teasers are open loops** paid off 1–15 min later (EP02: the two hashtag stories, the
  longest loops, held to the last 3 minutes; EP05b RSA 00:31 → 19:37).
- **Demo promise at the end:** EP05a [03:30] "ఈ video lastలో … చూపిస్తా", EP06 [01:11]
  and re-armed at [11:07].
- **Callbacks:** "ఇందాక చెప్పిన కదా" inside an episode (EP05a ×4); "last video / last week" to
  earlier episodes (14 in 6 episodes); to his own predictions.
- **Micro-reveals:** "twist ఏంటి అంటే", self-answered yes/no ("వదిలేసిందా వదిలేయలేదు" EP01
  [04:37]; "ఆగిండా Elon Musk ఆగలేదు" EP02 [14:10]), quiz questions ("ఎన్ని lines తీసుకుందో
  తెలుసా?" EP05b [15:22]).
- **Pattern interrupts:** an apologetic mid-video CTA (P08), music stings under his voice, a
  sci-fi framing ("next five to six minutes ఒక sci-fi movie చూసినట్టు ఉంటది" EP01 [03:10]).
- **Liveness:** unedited late inserts (EP05a [08:20] "video మొత్తం edit అయిపోయినాక రెండు
  news లు వచ్చినాయి అందుకే ఇది edit లేకుండా పెడుతున్న"); an outtake left in (EP05b [01:05]).
- Cross-episode promises: "investigate చేసిన తర్వాత మళ్ళీ మీకు news ఇస్తా" EP02 [06:11].
Rule: every hook teaser is an open loop; pay each one off. Hold one juicy teaser to the last
third. Inside items, use 1–2 "twist ఏంటి అంటే" or self-answered yes/no reveals. Use at least
one "ఇందాక చెప్పిన కదా" callback and one "last week…" callback. If there is a demo, promise it
in the hook and re-promise it mid-video. Write late-breaking items as a live insert with the
"edit అయిపోయినాక…" line.
Confidence: C3 (open loops, callbacks), C2 (twist, demo promise), C1 (live insert)

### P08 — Outro and call to action
Definition: wrap-up, take, asks and sign-off, plus CTAs placed elsewhere.
Findings:
- **Opener:** "ఇదన్నమాట ఈ week AI news" / "ఇది last three week AI news అన్నమాట" (EP04
  [14:03], EP05b [20:46], EP06 [27:30], EP02 [15:53]).
- **No recap of items.** At most one takeaway: EP04 [14:06] "ఈ week మొత్తం చూసుకుంటే నాకైతే ఏం
  గుర్తు చేయాలనిపించింది అంటే cyber security…"; EP03 [14:29] "ప్రతి దాంట్లోకి ఈ AI అనేది
  diversify అవుతుందన్నమాట"; EP05a a prediction.
- **Schedule promise:** "Friday evening 6:30 కి మన channel లో ఒక video పడతది" EP06; "ప్రతి week
  Friday రోజు evening" EP03 (Friday in 5 episodes).
- **Comment question** (EP03 outro; mid-video in EP02, EP04, EP05a): "దీంట్లో మీకు interesting గా
  ఏమనిపించిందో … comments లో చెప్పండి" EP03 [14:16]; "ఎందుకు రాట్లేదో మీ opinion comments లో
  చెప్పండి" EP04 [09:17].
- **Sign-off, verbatim in 6/7:** "thank you so much for watching signing off Tech Boy Deepak".
- **The main subscribe ask is mid-video, not in the outro** (EP03, EP05a, EP05b, EP06):
  "video middle లో interrupt చేస్తున్నందుకు sorry. 90% of the viewers మన channel నుంచి
  informative content తీసుకుంటున్నారు కానీ subscribe చేసుకోవట్లేదు. మీరు చేసే ప్రతి చిన్న like
  ప్రతి ఒక్క subscribe మా team motivate చేస్తది… so ఒక్క second ఈ video pause చేసి కింద కనపడే
  subscribe button కొట్టేసి పెట్టుకోండి. … please support." (EP06 [07:57]). 15–25 s, the
  fastest section of the episode (200–218 WPM).
- Outros are shrinking: 56 s (EP02) → 22 s (EP06). The channel is called "మన page"/"మన channel".
Rule: put the subscribe ask mid-video, after the 3rd–6th item, using the "interrupt చేస్తున్నందుకు
sorry … 90% of the viewers …" template. Put one specific comment question at the most
debatable item. Outro in 25–40 s: "ఇదన్నమాట ఈ week AI news" → one takeaway or prediction
(1–2 sentences) → "Friday evening 6:30 కి…" → "thank you so much for watching, signing off,
Tech Boy Deepak." Never list the items again.
Confidence: C3 (sign-off, no recap, mid-video CTA), C2 (schedule line, comment question)

---

## B. Explanation craft

### P09 — Context and backstory depth
Definition: how much background he gives before the news.
Findings:
- **Hero items get 15–40 s of backstory, quick items under 10 s, often zero.** Average ≈10 s
  per item (EP04, EP05a).
- **Big names are never introduced** (Musk, Altman, ChatGPT, Claude, Gemini, Sundar Pichai).
  Lesser-known people get a title or a role first: "Infosys founder నారాయణమూర్తి" EP06 [05:50];
  "Claude నుంచి ఒక person ఉన్నాడు. ఆ person పేరు వచ్చేసి Boris Cherny" EP06 [15:19].
- **Carried-over stories are assumed known:** "ఇది మీ అందరికీ already తెలుసు" EP05b [04:25].
- **Devices:** dated chronology "<date> రోజు" (EP02 ×6); flashback "అసలు ఈ issue అంతా ఎక్కడ
  start అయింది అంటే" EP01 [05:15]; before/now "ఇన్ని రోజులు … కానీ ఇప్పుడు" (EP04 ×8, EP05a ×5);
  shared knowledge "X ఉంటది కదా" (EP04 ×6).
Rule: give hero items 2–4 sentences of backstory, using "ఇన్ని రోజులు … కానీ ఇప్పుడు" or a
dated chronology. Give quick items none. Never explain who a famous person is; give unknown
people a title first ("Infosys founder…").
Confidence: C3

### P10 — Definition style
Definition: how he explains a term.
Findings:
- **18–20 terms explained per episode, about 10 left bare** (agent, frontier model…).
- **Devices, by frequency:**
  1. inline restatement "X అంటే Y" (EP02 ×15: "fire చేసేసినారు అంటే companyలో నుంచి తీసేసినారు");
  2. self-question "X ఏం చేస్తది అంటే" / "X ఏంటి అంటే" (21 "ఏం చేస్తది అంటే" in 5 episodes);
  3. "so basic గా X అంటే ఏంటి అంటే" (20 in 7 episodes);
  4. "simple గా చెప్పాలి అంటే" (16 in 5 episodes; EP05b ×7);
  5. example list first, then the term (PHP, EP03 [01:08]);
  6. analogy first, then "so exact గా ఇదే AI రూపంలో మాట్లాడుకుంటే" (EP01 [07:12]–[07:31]).
- **"నా words లో చెప్పాలి అంటే"** for an abstract idea: EP06 [02:43] singularity = "AI ఏం
  చేస్తుందో ప్రపంచమే predict చేయలేని రోజు అన్నమాట".
- **Concept fallback:** when the mechanism gets technical, he tells you that you can skip it
  and keep the takeaway (EP04 ×2).
- **Prerequisite definition:** stops one definition to define a word inside it (EP05b [14:41]).
Rule: define every unfamiliar term in one line, inside the sentence ("X అంటే Y"). For the 1–2
key concepts of the week, use "so basic గా X అంటే ఏంటి అంటే…" + one example + a restatement
with "అంటే". Reuse the wording in `analysis/glossary.md` for terms already explained on air.
Use an analogy only for the hardest concept, and map it back explicitly.
Confidence: C3

### P11 — Examples and analogies
Definition: where his examples come from.
Findings:
- **Domains:** daily life and household (TV cable, Google Drive folders, kirana shops' websites),
  office and IT jobs (managers, freshers, a website in an hour), Telugu and Indian cinema
  (Robo/Chitti and the red chip, EP03 [09:48], EP06 [03:49], EP05a; NTR, EP02), money in
  Indian terms, school (exam, teacher–student, "ఒక 100% company ఉంటే దాంట్లో 27%"), sport (running race).
- **Second-person hypotheticals "అనుకోండి"** (24 in 5 episodes; 9 each in EP05b and EP06):
  "laptop off లో ఉందనుకోండి అది ఆగిపోతది అన్నమాట" EP05b [16:48].
- **Human-vs-AI time** as the example: "ఒక మనిషి ఇదే train model ని Blender లో తయారు చేయాలి
  అంటే కొన్ని రోజులు పడుతుంది … కానీ ఇది GPT Astra చేసేసింది" EP01 [02:26]; "game developer …
  months" vs "eight hours" EP05a [16:11].
- **Localising foreign roles:** "US attorney general అంటే మన దగ్గర lawyers ఎలాగో వాళ్ళ దగ్గర
  attorneys అలాగా" EP05b [04:38].
- Shared memory with "కదా": "robo సినిమాలో ఉంటది కదా చిట్టి robo…".
Rule: give every hero item one concrete example from a Telugu viewer's life (office, college,
home, phone, Tollywood) or a "మీరు … అనుకోండి" hypothetical. Show speed as human days versus
AI hours. Localise foreign roles with "మన దగ్గర X ఎలాగో…". The Robo/Chitti red-chip analogy
is his go-to for self-improving AI.
Confidence: C3

### P12 — "Why it matters to you"
Definition: how he tells viewers what the news means for them.
Findings:
- **Lead-ins:** "so ఈ news నేను ఎందుకు చెప్తున్నా అంటే చూడండి" EP04 [07:13]; "దీని నుంచి మనం
  అర్థం చేసుకోవాల్సింది ఏంటి అంటే" EP05b [15:36]; "conclusion ఏంటి అంటే" (EP05b ×4); "దీని
  నుంచి నాకేమనిపిస్తుంది అంటే" EP04 [06:22].
- **Audience segments:** "ఎవరైతే <group> ఉన్నారో వాళ్ళకి <benefit>" (45 in 5 episodes;
  EP06 ×21): job seekers, software employees, property owners, prompt writers, designers.
- **"help అవుతది/అయితది"** for tools (12 in 5 episodes).
- **Practical imperatives**, especially for security and careers: "passwords ని change
  చేసుకోండి" EP03 [02:24]; "100% మీకు future ఉంటది రాసి పెట్టుకోండి" EP04 [07:42]; "AI ని use
  చేయండి … but control మీ దగ్గర ఉండాలి" EP03 [07:31].
- **India check:** "US లో ఉంది but India కి soon"; "thank God దాంట్లో India లేదు" EP05b [12:25].
- He never says "career" (0 times); jobs and skills are framed as safety and future demand.
Rule: close every hero item with a "you" line: name the group ("ఎవరైతే … వాళ్ళకి"), give one
concrete action or one benefit, and say whether it reaches India. At least 3 items per episode
carry an imperative ("… చేసుకోండి", "… నేర్చుకోండి"). Frame jobs as "AI tasks ని replace చేస్తది,
person ని కాదు" plus a skill to learn.
Confidence: C3

### P13 — Comparisons
Definition: how he compares things.
Findings:
- **Rival vs rival, reported, not judged:** "Google వాళ్ళు claim చేసుకున్నారు బానే ఉంది"
  EP02 [06:52]; "బయట actual testing జరిగినప్పుడు … అప్పుడు real గా అర్థమవుతది" EP02 [07:02].
- **He picks a winner only on speed, or when he has used it himself:** "Google వాళ్ళు అందరికన్నా
  fast గా models ని launch చేస్తున్నారు" EP05b [09:51]; Nano Banana over ChatGPT for edits
  (EP06 tutorial).
- **Before/after and human/AI** comparisons in every episode; country comparisons US vs China
  vs India; leaderboard positions ("first కి వచ్చింది").
- The race motif: "నేను first అంటే నేను first అని race లాగా" EP05b [08:06] (32 "race" in 5 episodes).
Rule: report benchmark wins as the company's claim ("… అని claim చేస్తున్నారు"), with a
caveat that outside tests will settle it. Pick a winner only when the research has an
independent result or hands-on use. Use one before/now or human/AI comparison per hero item.
Confidence: C3

### P14 — Numbers
Definition: how he says numbers.
Findings:
- **Numbers are spoken in English** ("eight days", "160 years", "six weeks"), with ranges as a
  habit: "40 to 400x cheaper", "five to six minutes", "two three days".
- **Speed is shown with emphatic suffixes:** "two days లోనే", "next weekఏ", "literally half on
  hour లో 30 minutes లోనే" EP01 [09:24].
- **Currency rule (by scale):** company money stays in dollars with English units ("6.3 billion
  dollars", "1.8 trillion"; EP04, EP05a, EP05b convert nothing). A number that touches a
  person's scale is converted, rounded up and dramatised: "1 million dollars అంటే అక్షరాల 9
  కోట్ల రూపాయలు" EP02 [09:14]; "Indian rupees లో చూసుకుంటే ఒక ₹50 lakhs" EP03 [03:28]. Indian
  money and people use lakh/crore ("కొన్ని లక్షల మంది Indian software engineers" EP06 [06:23]).
- **Restating for comprehension:** "70 to 75 dollars per share. అంటే ఒక్క share కి 70 75
  dollars" EP05a [04:17]; percentages on a base of 100: "ఒక 100% company ఉంటే దాంట్లో 27%" EP04.
- **Dramatised counts:** "ఒక్కసారి కాదు, రెండు సార్లు కాదు, ఇన్ని సార్లు" EP05b [00:07].
- Hedged approximations: "almost around నాకు తెలిసి 170 180 dollars" EP05a [04:22].
Rule: at most 1–2 numbers per item, spoken in English, each restated with "అంటే". Keep
billions/trillions in dollars. Convert to rupees (lakh/crore, rounded) only for prices,
salaries, donations and anything a viewer could pay or earn. Use "-లోనే" for speed.
Confidence: C3 (English numerals, restating), C2 (rupee conversion by scale)

### P15 — Sources and certainty
Definition: how he signals where a claim comes from and how sure he is.
Findings:
- **Hearsay suffix -అంట/-ంట** marks second-hand claims at the verb ending: EP02 ×17, EP05a ×11,
  EP05b ×29, EP06 ×17. "comment box లో Russian language ఉందంట" (EP05b [00:21]). In EP02 it is used for scandals
  and incidents, never for product launches, which get "అని claim చేస్తున్నారు / చెప్తున్నారు".
- **Reported-speech frame:** "X ఏమన్నాడు అంటే / ఏం చెప్పినారు అంటే" (EP06 ×15).
- **Rumour vs fact, explicitly:** "మరి ఇవన్నీ rumors ఆ అంటే rumors కాదు ఇదంతా నిజం" EP05b
  [02:40]; "reports ప్రకారం … మరి ఎంతవరకు నిజమో కాదో మనకి తెలీదు" EP05b [04:11]; "ఒక talk
  అయితే వచ్చిందన్నమాట" EP05a [06:06]; "fake గా వచ్చిందంటే కాదు. అతనే ఒప్పుకున్నాడు" EP05a [07:25].
- **Social-media provenance:** "Instagram లో YouTube లో Twitter లో ఎక్కడ చూసుకున్నా" (he says
  Twitter, never X).
- **First-hand credibility:** his team's tests ("మా team…" in 7 episodes), friends inside
  Microsoft (EP04 [02:11]), "ఈ promotion అయితే కాదు" (EP06).
Rule: verified facts take plain verbs. Claims from one outlet, leaks and rumours take -అంట
or "reports ప్రకారం", and the rumour must be labelled ("ఇంకా official గా రాలేదు"). Name the
platform or the person. Claim first-hand testing only if the research says the team tested it.
Confidence: C3

### P16 — Opinion and prediction
Definition: his personal take, verdicts and forecasts.
Findings:
- **A take in 8/9 (EP03), 10/11 (EP05a), 12/12 (EP05b, EP06) items**, 1–3 sentences, after the
  facts.
- **Lead-ins:** "దీని నుంచి నాకు/నేను … అంటే" (EP03 ×9 variants); "నేను ఏం చెప్పాలి అనుకుంటున్నా
  అంటే"; "నాకు తెలిసి" (×8); "నన్ను అడిగితే"; "నా suggestion అయితే"; "genuine గా చెప్పాలి అంటే".
- **Certainty is kept for advice and safety:** "100% మీకు future ఉంటది రాసి పెట్టుకోండి"
  EP04 [07:42]; "అతను చెప్పింది 100% correct" EP05b [05:43]. **Predictions are hedged:** "may be",
  "ఏమో", "this is my prediction… right అయితదో wrong అయితదో".
- **Deflating corporate hype:** "ఇది internal testing మాత్రమే" EP02 [08:08]; "మాదే బాగుంది అని
  చెప్పడంలో ఆశ్చర్యం ఏమ లేదు" EP02 [07:07]; "అంతవరకు వాళ్ళని మనం నమ్మ అసలు నమ్మలేం" EP05b [07:54].
- **A question instead of a verdict** for scary items: "ఒక agent కి ఇంత తెలివి ఎక్కడి నుంచి
  వచ్చింది అసలు ఒకసారి ఆలోచించండి" EP01 [05:02].
Rule: every hero item gets a 1–3 sentence take, opened with one of his lead-ins. Be certain
about advice and safety, hedge every forecast ("నాకు తెలిసి…", "may be…"), and deflate a
company's self-praise once per episode. Give at most 2 dated predictions per episode.
Confidence: C3

---

## C. Language and voice

### P17 — Telugu–English code-mix
Definition: how much English, and which words switch.
Findings:
- **English share 37–42%, 39% on average,** stable across episodes. It is higher in hooks and
  intros (43–56%) and in tech-description items, and lowest in story and opinion passages (32–35%).
- **English:** every tech noun (model, agent, benchmark, launch, update, company, data,
  security), most adjectives of degree (interesting, crazy, fast, cheaper, biggest, important),
  numbers, ordinals ("first news", "second update"), discourse words (so, but, and, because,
  literally, basically, actually, finally), and whole English set-phrases ("let's go", "please
  support", "this is the complete proof", "so it's proven thing").
- **Telugu:** grammar, verbs (English verb + చేయు: "launch చేసినారు", "solve చేసింది", "help
  అవుతది"), pronouns, question words, connectors (అంటే, కదా, కానీ), emphasis (అసలు, నిజంగా,
  కచ్చితంగా).
- **Hybrids:** English root + Telugu clitic: "basicగా", "fast గా", "videoలో", "correctఏ",
  "next weekఏ".
- **English full sentences** are rare outside the sign-off, the greeting and clips.
Rule: about 2 English words in every 5. Every tech term, ordinal and degree adjective in
English. Verbs are "English verb + చేసినారు/చేస్తది/అవుతది". Connectors and emphasis in Telugu.
"so" opens most sentences. No pure-Telugu coinages for tech words (not "కృత్రిమ మేధ"; say "AI").
Confidence: C3

### P18 — Signature phrases
Definition: verbal tics and fixed phrases.
Findings (count across 7 episodes · episodes):
- **అన్నమాట** (sentence-final "that's the thing") — 324 including fused forms ("జరిగిందన్నమాట") · 7/7,
  ≈2.6 per minute, rising (29 → 75).
- **ఏంటి అంటే / ఏంటంటే** (self-question "what is it? …") — 55 · 7/7.
- **అసలు** (emphatic "actually, really") — 126 · 7/7.
- **<Company> వాళ్ళు** ("the Google people") — 198 · 7/7.
- **launch చేసినారు** — 36 · 6/7; "X అని ఒకటి launch చేసినారు" — 12 · 4/7.
- **దాంతో పాటుగా** ("along with that") — 25 · 7/7.
- **so basic గా** — 20 · 7/7; **simple గా చెప్పాలి అంటే** — 16 · 5/7.
- **next update/news వచ్చేసి** — 21 · 6/7; "X వచ్చేసి" as topic marker in 7/7.
- **ఏం చేస్తది అంటే** — 21 · 5/7. **కదా** (tag "right?") — 87 · 7/7.
- **ఎవరైతే … వాళ్ళకి** — 45 · 5/7. **అనుకోండి** — 24 · 5/7.
- **thank you so much for watching signing off Tech Boy Deepak** — 6/7.
- **video middle లో interrupt చేస్తున్నందుకు sorry · 90% of the viewers …** — 4/7.
- **ఇదన్నమాట ఈ week AI news** — 5/7. **ఇక మొదలెడదామా / let's go** — 4/7.
Full verbatim list with English renderings: `analysis/phrase-bank.md`.
Rule: end about 1 in 6 body sentences with అన్నమాట, often fused to the verb ("launch
  చేసినారన్నమాట"); none in the hook. Every
item uses at least one "ఏంటి అంటే" / "ఏం చేస్తది అంటే" self-question. Use the fixed phrases
exactly as in the phrase bank. Don't overuse any single one in back-to-back sentences.
Confidence: C3

### P19 — Audience address
Definition: how he talks to the viewer.
Findings:
- **Polite plural మీరు/మీకు/మీ** (1.1–3.0 per minute) and **inclusive మనం/మన/మనకి** (1.4–3.0
  per minute). "మనం" is used for shared ignorance ("ఇన్ని రోజులు మనం అనుకున్నాం"), the nation, the
  channel ("మన page", "మన channel") and Telugu pride ("మన ఎన్టీఆర్ sir").
- **Almost no vocatives:** "guys" 4 times in 7 episodes, all in greetings or asides (EP01 [00:00] "hey
  guys welcome…", EP04 [13:13], EP05a [08:20] "so guys video మొత్తం edit అయిపోయినాక…", EP05a [18:08]
  "see the graphics guys"); friends/bro/anna for the audience 0.
  "bro" appears only inside a voiced viewer objection: "అదేంటి bro … remove చేసిరు కదా" EP04 [04:09].
- **Team "we":** "మా team", "మేము" (7/7), for tests and for the CTA ("మమ్మల్ని motivate చేస్తది").
- **Segments of the audience:** "ఎవరైతే … ఉన్నారో వాళ్ళకి" (P12).
Rule: address viewers as మీరు (never నువ్వు, which is only for role-play), and switch to
మనం for shared experience. No "guys/bro" in narration. Use "మా team" for anything he and his
team did. Use "మన channel" for the channel.
Confidence: C3

### P20 — Questions and interaction
Definition: rhetorical and direct questions.
Findings:
- **The self-Q&A engine:** a question he answers himself at 1.0–3.1 per minute, about 2 on average
  (EP05b 65 frames = 3.1/min, EP05a 46 = 2.4/min, EP02–EP04 1.8/min, EP06 29 = 1.0/min plus 15
  reported-speech frames). Openers: "X ఏంటి అంటే", "ఏం చేసింది అంటే", "అసలు ఏం జరిగింది
  అంటే", "ఎందుకు … అంటే", "ఎంత … అంటే".
- **Yes/no self-answers** for suspense: "OpenAI వాళ్ళకి అర్థమైందా అంటే అర్థం కాలేదు" EP05b [04:59].
- **Direct questions to the viewer** are few (0.4–0.7 per minute): quizzes ("ఎంతో తెలుసా?"),
  reflection ("ఒకసారి ఆలోచించండి"), and the comment prompt ("మీ opinion ఏంది?").
- **Voiced viewer objection** (C2): "అదేంటి bro…" EP04; "ఇది ఏయ్యా నిజమా అనుకున్నారు" EP03 [02:58].
Rule: turn most facts into "question + అంటే + answer". Aim for about 2 such frames per minute.
Ask the viewer directly 4–8 times per episode: quizzes in the hook, one "ఒకసారి ఆలోచించండి",
one comment question. Voice the viewer's doubt once ("అదేంటి bro…?") and answer it.
Confidence: C3

### P21 — Sentence rhythm
Definition: sentence length and structure.
Findings:
- **Mean 10–14 words per sentence, median 9–12** (EP02 10.8, EP05a 11.1, EP06 11.3, EP05b 14.0).
  The hook is clipped (7.8–9.0), and advice comes out as long run-ons (EP04: 44–75 tokens).
- **Pattern:** a short question (2–6 words) → a long answer chain (18–25 words) joined by
  "చేసి … చేసి", "అంటే", "and", "దాంతో పాటుగా" → a short punch.
- **Fragments as punches** (about 20% of sentences are 5 words or fewer): "AI magics చేస్తుంది."
  · "అదరగొట్టేసిర్ అంతే." · "thank God దాంట్లో India లేదు." · "singularity అంటే ఇది."
- **Repetition for emphasis:** "crazy crazy", "చాలా చాలా", "పెద్ద పెద్ద", "fast fast",
  "toughest of toughest", "slow చేయండి, slow చేయండి".
Rule: alternate a short question, a long chained answer, and a short punch. Hook sentences are
under 10 words. Double words for emphasis ("crazy crazy updates"). Allow one long breathless
advice sentence per hero item.
Confidence: C3

### P22 — Register and dialect
Definition: formality and regional dialect.
Findings:
- **Colloquial Telangana/Hyderabad Telugu, never bookish.**
  - 3rd person plural past **-ినారు** ("చేసినారు", "వచ్చినారు"): 154 across 7 episodes, against
    the coastal "-శారు" at 4 (97%).
  - 3sg masc. past **-ిండు** ("చేసిండు", "వేసిండు", "రాసిండు"): 6–18 per episode.
  - Non-past **-తది** ("చేస్తది", "అయితది", "వస్తది") 171 vs "-తుంది" 133 overall; about 2:1 in
    EP05b and EP06, the other way in EP05a. He mixes both, leaning to -తది in newer episodes.
  - **ఉంటది**, never "ఉంటుంది" (58 vs 0 across all 7 episodes).
  - "-ినాయి" for non-human plurals ("వచ్చినాయి").
  - Short forms "చేసిరు", "చెప్పిండ్రు", "చేసిర్రు".
- **Hyderabadi words:** ఫరక్ (difference), పైసలు (money), దందా, "అదరగొట్టేసిర్".
- **Not used:** bookish Sanskritised Telugu, "ఉంది కదండీ"-style politeness, coastal "-ారు".
Rule: write all verbs in Telangana forms: చేసినారు (not చేశారు), చేసిండు (not చేశాడు), ఉంటది
(always), వచ్చినాయి, and చేస్తది/అవుతది for about 6 in 10 non-past verbs (చేస్తుంది is fine for
the rest). Use 1–2 Hyderabadi words per episode
(పైసలు, ఫరక్). Keep the tone spoken, not written.
Confidence: C3

---

## D. Emotion and delivery

### P23 — Episode emotional arc
Definition: the emotional shape of the episode.
Findings:
- **Hook:** shock or wonder at its highest density (hype 2.9–9.8 per minute).
- **Intro:** warm, urgent (FOMO) or excited.
- **Body:** not a steady build. It alternates alarm (security, safety, scandal) with calm
  launch coverage and awe. There is one **fear or unease peak** in the second half (EP02 N7 "AI
  out of control" [10:27]; EP03 N8; EP05a Nvidia scandal), then a cool-down.
- **Last item:** relief, good news, or practical excitement (EP03 cures; EP05b a delightful
  product; EP06 the tutorial).
- **Mid-CTA:** apologetic warmth. **Outro:** warm, grateful, forward-looking.
Rule: shock in the hook → warmth in the intro → alternate tense and calm items → one fear peak
after the midpoint → end the body on hope or something useful → warm outro. Never two alarm
items back to back without a calm one between.
Confidence: C3

### P24 — Emotion by news type
Definition: which emotion each kind of news gets.
Findings:
| News type | Emotion | Evidence |
|---|---|---|
| Frontier model launch, capability leap | awe, astonishment | "అసలు వినడానికే నాకు ఆశ్చర్యంగా ఉంది" EP05a [02:52] |
| Routine launch / leaderboard churn | brisk, bemused, sceptical | "అసలు ఇది running raceఆ" EP05a [06:21]; "internal testing మాత్రమే" EP02 |
| AI safety incident / rogue AI | suspense → concern, a "sci-fi movie" | EP01 [03:10]; "ఒకసారి ఆలోచించండి" |
| Security breach / hack | alarm → practical warning | "passwords ని change చేసుకోండి" EP03 |
| Jobs / layoffs | concern + dry sarcasm at the company → reassurance + "learn skills" | EP04 N1 |
| Money / IPO / valuation | curiosity, amazement at scale, caution | EP05a N2 |
| Corporate scandal / gossip | shock, gossip register, then scepticism | "ఈ affairs ఈ Chinese పై illegal దందా" EP05b [03:14] |
| Geopolitics US vs China | competitive, puzzled ("national security issue లాగా treat చేస్తున్నారు") | EP05b [12:38] |
| India story | pride or relief, mentor tone | "ఇది మన home" EP06 [05:46] |
| Science / health breakthrough | wonder, relief | EP03 N9; EP05b N8 (peak awe) |
| Useful tool | practical excitement, "help అవుతది" | EP06 |
| Celebrity CEO statement (Musk) | wry amusement → hedged belief | "అసలు ఈ Elon Musk ఎప్పుడు ఏ statements మాట్లాడతాడో ఎవరికీ అర్థం కాదు" EP06 [02:21] |
Rule: assign one emotion per item from this table before writing it, and keep the item in it.
Confidence: C3

### P25 — Hype calibration
Definition: how high the hype goes, and where.
Findings:
- **The body is calmer than the title.** Core hype words run at 0.2–1.8 per minute over a whole
  episode, and close to 0 inside explanations and demos; the hook, teasers and bridges run
  3–10× hotter (EP06: 4.5–9 per minute at the seams, 0 in explanations).
- **His hype words:** crazy (doubled: "crazy crazy updates"), shock / shocking, interesting (21),
  toughest of toughest, biggest, viral, చాలా చాలా, పెద్ద పెద్ద, 100%, "అదరగొట్టేసిర్", and the
  emphatic అసలు (126).
- **Never used:** insane, next level, amazing, awesome; "mind-blowing" once (EP01).
- Hype is personal, not adjectival: "నేనే shock అయిపోయినా", "నేను కూడా ఆశ్చర్య పోయిన",
  "అరే crazy రా అనిపించేలా ఉందన్నమాట" EP05b [17:16].
Rule: concentrate hype in the hook, the bridges and the demo. In the body, at most 1 hype word
per item, and prefer a personal reaction ("నేనే shock అయిపోయిన") to an adjective. Use only
words from his list; never insane, next level, amazing or awesome.
Confidence: C3

### P26 — Humour and personality
Definition: jokes, irony and persona.
Findings:
- **Low and dry, 0.2–0.5 light beats per minute** (3–10 per episode). No set-piece jokes, no memes, almost no
  movie dialogue.
- **Types:** ventriloquism of companies and AI ("నేను release చేస్తా అంటే నేను release చేస్తా"
  EP01 [01:29]; Microsoft "మాకేం ఫరక్ పడదు మీరు వెళ్ళిపోండి" EP04 [02:49]); wry asides about
  celebrities (Musk); irony from callbacks ("slow down" then three launches in a week, EP01);
  mockery of silly villains ("ఎంత sillyగా దొరికినరు అంటే comment box లో Russian language ఉందంట"
  EP05b [00:21]); absurdity ("AI call చేస్తుంది అక్కడ AI call ని lift చేస్తుంది" EP05a [11:17]);
  playful role-play ("నువ్వు ఈ ఖర్చు తగ్గించుకోవచ్చు…" EP05a [13:48]); film references
  (Robo/Chitti).
- **Persona:** a sincere, curious big brother who is surprised along with you
  ("నేను కూడా ఆశ్చర్య పోయిన"), protective (security warnings), self-aware (outtakes left in).
Rule: 3–6 light beats per episode, all dry: voice a company or an AI in the first person, add
a wry aside about a celebrity, point out an irony with a callback. No punchline jokes and no
roasting of viewers.
Confidence: C3

### P27 — Pacing and energy
Definition: speed of delivery.
Findings:
- **175 WPM** (164–180 overall; body 174–180). Pauses over 1.5 s cluster in the first 90 s
  (edits and stings); in the body there are almost none.
- **Fastest:** CTAs (200–225 WPM: rattled off), quick launch items (190+), list-heavy passages.
  **Slowest:** moral or empathetic items (EP02 N11 168), concept explanations and number-heavy
  passages (EP04 m2 153).
Rule: write 175 words per minute of target runtime. A 16-minute episode is about 2,800 words.
Keep CTAs short and fast; give empathetic and conceptual passages more room.
Confidence: C3

### P28 — Stance on AI
Definition: his overall position on AI.
Findings:
- **Acceleration thesis:** "ఒక company disrupt అయిపోవడానికి ఇప్పుడు weeks days లో అయిపోతుంది"
  EP05a [06:29]; "ప్రతి week AI కి సంబంధించిన కొత్త models ని తీసుకొస్తున్నారు" EP01.
- **Safety-first, vindicated:** "అసలు AI ని తగ్గించండి, slow చేయండి … ఏ company వినలేదు. ఇప్పుడు
  వినాల్సి వస్తుంది" EP05b [00:49]; "growth తో పాటు safety మీద కూడా focus చేయాలి లేకుంటే అది
  ప్రపంచానికే danger" EP05b [05:50].
- **Control:** "AI మీ control లో ఉండాలి కానీ మీరు AI control లో ఉండొద్దు" (EP03 [07:41]).
- **Jobs:** "ఏవైతే task లు ఉన్నాయో వాటిని AI replace చేస్తది కానీ ఆ person ని AI replace చేయలేదు"
  EP06 [00:18]; adapt or fall behind (EP04 [01:21]).
- **Dual use:** "AI వల్ల good ఉంటది bad కూడా ఉంటది" EP03 [02:40].
- **Sceptical, then won over:** "Elon Musk prediction మాత్రమే" → "వచ్చేలాగా ఉంది. నాకు అనిపిస్తుంది"
  EP06 [05:04]–[05:33].
Rule: excited about capability, serious about safety, practical about jobs. Never doom ("AI
will end jobs"), never blind hype. Close the episode's arc on "learn it, use it, stay in
control".
Confidence: C3

---

## E. Packaging and production

### P29 — Title, thumbnail and hook alignment
Definition: how the title, thumbnail and opening line fit together.
Findings:
- **Title formula since EP03:** `AI is <escalating state> <‼️|🚨> | AI Updates Week-NN`:
  "getting out of CONTROL‼️" → "Evolving Too FAST" → "Moving Faster ( than Expected ) 🚨" →
  "being Unpredictable ‼️". One word in caps; 1–2 alarm emoji. EP05a used a count instead:
  "😱 13+ AI Updates this week -05 ( Must Know )".
- **The title word is almost never spoken** ("unpredictable" 0 times in EP06; "13+" never said).
  The hook pays it off **in mood**, and the body pays it off later in one line: EP06 [02:45] "…
  AI ఏం చేస్తుందో ప్రపంచమే predict చేయలేని రోజు"; EP03 [07:41] the only three uses of "control";
  EP05b [09:39] "with in two months లోనే ఈ fully AI attack కూడా వచ్చేసిందంట".
- **Spoken name ≠ title tag:** he says "AI news (week N)"; the title says "AI Updates Week-NN".
Rule: title = `AI is <new escalating state> <‼️|🚨> | AI Updates Week-NN`, with the state
justified by one hero story. Don't reuse an earlier state. The hook delivers the title's mood
in the first 15 s; one body line names the state outright. Thumbnail text: 2–4 words from the
hero story.
Confidence: C3 (formula), C2 (title word unspoken)

### P30 — Visual and screen cues
Definition: spoken references to what is on screen.
Findings:
- **News segments are mostly talking head.** B-roll is used but not pointed at. Spoken cues:
  "ఇప్పుడు మీరు screen మీద చూసుకుంటే ఈ graph ఏంటి అంటే" EP01 [01:38]; "మీకు ఇక్కడ tweet కూడా
  చూపిస్తున్నా" EP02 [13:45]; "ఒకసారి మీరే చూడండి" EP03 [08:45]. 13 "screen మీద" in 5 episodes,
  0 in EP04 and EP06's news.
- **English news clips** in the hook (4/7) and sometimes in the body (statement read-outs).
- **Demos and tutorials are cue-heavy:** EP05a demo 13 cue lines; EP06 tutorial with 20
  "ఇక్కడ" and 14 "click".
- UI pointers in CTAs: "కింద కనపడే subscribe button", "description లో", "I cards లో పెడుతున్నా".
Rule: mark B-roll in the script as `[ON SCREEN: …]` but don't narrate it, except for 1–3
spoken cues per episode on a chart, a tweet or a demo ("మీకు ఇక్కడ X చూపిస్తున్నా"). Put
`[CLIP: …]` where an English clip plays. In a demo, narrate every click.
Confidence: C3

---

## Voice card (one-screen summary for writers)

1. **Sound:** a Hyderabad big brother explaining the week's AI news to Telugu students and
   techies: curious, surprised along with you, protective, never preachy. 175 WPM.
2. **Mix:** about 39% English words. Tech nouns, numbers, ordinals and degree adjectives in
   English; grammar, verbs and connectors in Telangana Telugu (చేసినారు, చేసిండు, చేస్తది,
   ఉంటది). "so" opens sentences; అన్నమాట closes about 1 in 6.
3. **Hook (60–75 s):** a montage of 6–9 one-line teasers, each a reported shock (-అంట) or an
   "అసలు … ఏంటి?" question, then "ఇదంతా just one week లోనే జరిగింది…" → "ఇక మొదలెడదామా? let's go."
4. **Intro (10–25 s):** "welcome back to AI news featuring Tech Boy Deepak" + one FOMO line.
5. **Each item:** "next update వచ్చేసి <Company> నుంచి అన్నమాట" → "<Company> వాళ్ళు X అని ఒకటి
   launch చేసినారు" → "అసలు ఏం జరిగింది అంటే…" → "so basic గా X అంటే ఏంటి అంటే…" → one number
   restated with "అంటే" → "twist ఏంటి అంటే…" → "దీని నుంచి నాకేం అర్థమయింది అంటే…" → "ఎవరైతే …
   వాళ్ళకి …".
6. **Engine:** a self-answered question about twice a minute ("ఏం చేస్తది అంటే…").
7. **Examples:** "మీరు … అనుకోండి", human days vs AI hours, Robo/Chitti, office life.
8. **Certainty:** -అంట for anything reported; "rumors కాదు ఇదంతా నిజం" only with proof; hedge
   predictions; deflate company self-praise.
9. **Mid-video CTA:** "video middle లో interrupt చేస్తున్నందుకు sorry. 90% of the viewers … please support."
10. **Outro (25–40 s):** "ఇదన్నమాట ఈ week AI news" → one takeaway → upload line with `[TEAM: upload day + time]` →
    "thank you so much for watching, signing off, Tech Boy Deepak."
11. **Emotion:** shock in the hook, alternate tense and calm, one fear peak after the middle,
    end on hope or a useful tool. Hype lives in the hook and bridges, not the body.
12. **Stance:** "ఏవైతే task లు ఉన్నాయో వాటిని AI replace చేస్తది కానీ ఆ person ని AI replace చేయలేదు."
    "AI మీ control లో ఉండాలి."
13. **Never:** "hey guys/bro" narration, coastal చేశారు/ఉంటుంది, insane/next level/amazing, a recap
    of all items, a fact not in the research.
14. **On the page he reads** (his shot scripts, `analysis/feedback/README.md`):
    - his Roman spellings ("Second update occhesi…", "aindi", "chestadi", "kadha", "ardham");
    - `UPDATE n` labels, a ≈1,700–2,200-word body;
    - annamata only at closers ("Adanamaata ee <X>..");
    - Telugu-cinema and office examples;
    - human-scale numbers, one hedge line;
    - room (`[ADD]`) for what he tried himself.
