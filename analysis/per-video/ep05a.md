# EP05a — 😱 13+ AI Updates this week -05 ( Must Know ) | Full Video. — DNA sheet

Video: https://youtu.be/GJSzwIRg6II · Length: 18:54 · Words: 3391 · WPM: 179 · Items: 11 news segments carrying 15 stories (13 new + 2 late follow-ups), plus 1 demo segment (hero segments: 7 + demo, quick segments: 4)
Transcript: `transcripts/ep05a-GJSzwIRg6II.md` · Analyst: Claude (per-episode subagent) · Date: 2026-12-14

**How the numbers were made.** All counts come from python/regex over the reading copy (597 caption lines), and the section words/WPM come from `tools/transcript_stats.py` run on the filled-in section table. Quotes are verbatim from the captions. Line timestamps are about 2 s apart, so a quote's time is the line where it starts. Runtime is 1134 s = 18.9 min, and every "per minute" figure uses 18.9. No CLIP sections were found: there is no long gap with a second voice. The five 4-second gaps inside 16:30–18:07 are game audio during the screen-share. `[ASR?]` marks a likely recognition error.

---

## Section map
| # | Section | Start–End | Secs | Words / WPM | Hero/Quick | Emotion | Beat order (P05) |
|---|---|---|---|---|---|---|---|
| 0a | HOOK: greeting + lead teaser | 00:00–00:16 | 16 | 44 / 165 | — | awe | — |
| 0b | HOOK: teaser montage (8 teasers) | 00:16–01:01 | 45 | 134 / 179 | — | shock, excitement | — |
| 1 | INTRO: wrap + "let's go" + music sting | 01:01–01:09 | 8 | 15 / 112 | — | excitement | — |
| 2 | CTA: subscribe/like (pre-roll) | 01:09–01:26 | 17 | 57 / 201 | — | warm plea | — |
| 3 | NEWS 1 — Anthropic: Fable 5.2 + Mythos 5.2 | 01:26–03:49 | 143 | 419 / 176 | hero | awe | Bridge+Callback › Headline › Context › Reaction › What's new › Number › Comparison › Who(access) › What's new(Mythos) › Reaction › Who(access) › Definition › Callback › How it works › Number › Reaction › What's new › Example › Reaction › Open loop › Why it matters › Bridge |
| 4 | NEWS 2 — Anthropic: IPO, valuation $2T → $1.4T | 03:49–05:07 | 78 | 237 / 182 | hero | curiosity + caution | Bridge+Headline › Context › Callback(own video) › Number › What's new › Number › Definition › Comparison › Prediction/Opinion › Why it matters › Definition › Context › CTA(cards) › Bridge |
| 5 | NEWS 3 — Google: Gemini 4 Carbon, #1 → #4 | 05:07–06:34 | 87 | 263 / 181 | hero | bemused, then urgency | Bridge+Headline › Context › What's new › How it works › What's new(twist) › Number/Comparison › Who(access) › Source/Opinion › Question › Reaction › Why it matters › Bridge |
| 6 | NEWS 4 — Nvidia: Jensen Huang affair + China allegation | 06:34–08:20 | 106 | 289 / 164 | hero | shock + concern (measured) | Bridge(shock line) › Who › Headline › Definition › Source(rumour) › Context › Why it matters › Source(confirmed) › What's new › Context › Source(unconfirmed) › Consequence › Open question › Close |
| 7 | NEWS 5 — LATE INSERT: Jensen resigns; Anthropic IPO announced | 08:20–08:57 | 37 | 108 / 175 | quick ×2 | shock, urgency | Meta-note › Headline › Who › Number › Reaction › Prediction(refused) › Headline › Source › Close(FOMO) |
| 8 | NEWS 6 — OpenAI: GPT six cyber | 08:57–10:27 | 90 | 260 / 173 | hero | concern, then reassurance | Bridge+Headline › Definition › What's new › How it works › Why it matters › Context › Example › Status › How it works › Number/Comparison › Why it matters › Comparison(callback) › Reaction |
| 9 | CTA: mid-video like/hype | 10:27–10:43 | 16 | 58 / 218 | — | apologetic warmth | — |
| 10 | NEWS 7 — Grok/ChatGPT: calling bots, AI calls AI | 10:43–12:10 | 87 | 275 / 190 | hero | amused wonder, then opportunity | Bridge+Headline › Who › What's new/Definition › Example › Example(twist) › Opinion › Why it matters › Definition › Reaction(changed mind) › CTA(future video) |
| 11 | NEWS 8 — Meta: Muse Ember, cheapest model | 12:10–13:02 | 52 | 165 / 190 | quick | matter-of-fact, then optimism | Bridge+Headline › What's new › Opinion(de-hype) › Number › Comparison › Prediction › How it works › Definition › Why it matters › Prediction(self-callback) › Question/CTA |
| 12 | NEWS 9 — Claude finance + ChatGPT business | 13:02–14:54 | 112 | 371 / 199 | hero (paired) | practical curiosity | Bridge+Callback › Headline ×2 › Context/Opinion(race) › How it works › Who(access) › How it works › Example(list) › Example(role-play) › What's new(B) › Example › How it works › Opinion › Why it matters › Promise |
| 13 | NEWS 10 — Google: Gemini Omni 1.2 Flash + Robotics 2.5 | 14:54–15:30 | 36 | 107 / 178 | quick | brisk, mild awe | Bridge+Headline › What's new › Definition › Example › Reaction › Close |
| 14 | NEWS 11 — LATE INSERT: Gemini Hydrogen | 15:30–15:59 | 29 | 87 / 180 | quick | humour | Meta-note › Headline › Reaction(humour) › What's new |
| 15 | DEMO: screen-share of Fable 5.2 builds | 15:59–18:25 | 146 | 408 / 168 | hero | awe, delight | Callback › Screen cue › Comparison › Clip/Demo ×5 › Definition › Why it matters › Reaction › Hedge › Why it matters › Bridge |
| 16 | OUTRO: future-of-games prediction + sign-off | 18:25–18:54 | 29 | 94 / 194 | — | hopeful wonder | Prediction › Example › Prediction › Hedge › Sign-off |

---

## A. Architecture

### P01 Hook
- **Type:** the greeting comes first, then a **teaser montage** of the week: 9 stacked shock claims in 61 s (178 words). There is no thesis line ("AI is …") and no news count.
- **First words:** `[00:00] "welcome to AI news week five. ఈ week అసలు crazy crazy AI updates వచ్చినాయి."` (welcome to AI news week five. This week we got really crazy crazy AI updates.) → The first word is "welcome". The series greeting *is* the opener, and the hype word follows in the second sentence.
- **Lead teaser (the most visual item first):** `[00:04] "ఒక AIకి empty folder ఇస్తే అది operating system తయారు చేసిందంట. అసలు ఇది చూడడానికి ఒక sci-fi movie లా అనిపించింది. 1000 AI agents eight days కష్టపడి ఈ operating system build చేసింది."` (Give an AI an empty folder and it apparently built an operating system. It looked like a sci-fi movie. 1000 AI agents worked hard for eight days and built this OS.) → shock claim + cinema frame + two numbers (1000, eight days). A 2 s gap follows (00:14 → 00:16).
- **Montage teasers, in order (set-up → pay-off):**
  | # | Teaser (verbatim) | Paid off at | Paid? |
  |---|---|---|---|
  | T1 | `[00:04] "ఒక AIకి empty folder ఇస్తే అది operating system తయారు చేసిందంట"` | 02:37 | yes (explicit "ఇందాక చెప్పిన కదా") |
  | T2 | `[00:16] "Anthropic IPOకి వెళ్తుంది. valuation ఎంతో తెలుసా?"` (Anthropic is going for an IPO. Do you know the valuation?) | 04:04 "1.4 trillion dollarకి" | yes, 3:48 later |
  | T3 | `[00:18] "Google వాళ్ళు recentగా Gemini Carbon launch చేసినారు. launch చేసిన two weeksకే top one నుంచి top twoకి, top threeకి పడిపోయింది."` | 05:31 | yes, but the **body says "fourth place"**, not 2nd/3rd (internal mismatch) |
  | T4 | `[00:25] "మీ అందరికీ తెలిసిందే Nvidia CEO Jensen Huang story ఏం జరిగిందో మనం ఈరోజు చూడబోతున్నాం."` | 06:34 | yes |
  | T5 | `[00:31] "and ఈ Grok bot అయితే నిజంగా shockలు మీద shockలు ఇస్తుంది."` (this Grok bot really gives shock after shock) | 10:43 | yes |
  | T6 | `[00:33] "నాకు అర్థం కాని విషయం ఏంటంటే Claude ఇప్పుడు మన bank account ని చదువుతదంట."` (What I don't get: Claude now apparently reads our bank account.) | 13:04 (explicit callback) | yes |
  | T7 | `[00:36] "OpenAI వాళ్ళ hacking AI అనే ఒక technology Firefox లో 81 bugs ని find out చేసింది."` | 08:57 GPT six cyber | **partial**: "Firefox" and "81" never come back |
  | T8 | `[00:43] "historyలోనే ఈ month one of the worst days stock market. and loss అయిన తర్వాత ఏం జరిగిందో తెలుసా? India మీదకి 23,000 crores కొత్త stock money వచ్చి పడిందంట."` | 04:51 (US $2.3T loss) | **partial**: the India ₹23,000 crore inflow is never paid off |
  | T9 | `[00:52] "and finally one month తర్వాత Claude వాళ్ళు Fable 5.2 Mythos 5.2 launch చేసినారు. market మొత్తం Twitterలో, Instagramలో ఎక్కడ చూసినా viral అవుతుంది. దాని capabilities గురించి చెప్తా."` | 01:26 | yes, immediately |
- **Teaser mechanics:** the hook chains teasers with **"and" ×4 and uses zero "so", zero అన్నమాట and zero అంటే**. Instead it uses the hearsay clitic **-అంట ×3** (చేసిందంట, చదువుతదంట, పడిందంట) and **2 "…తెలుసా?" questions**. The hook register is clearly different from the body register (body: so ×72, అన్నమాట ×53).
- **Hook order vs body order:** T1–T4 come in the same order as News 1–4. After that the hook shuffles (Grok, Claude bank, OpenAI, market). Two body items are never teased: Meta Muse Ember and Gemini Omni/Robotics.
- **Names a specific item?** Yes, 9 items. **Matches the title?** The 😱 matches "shockలు మీద shockలు" (00:31). "13+" is **never spoken**: the only "13" in the whole video is the date "November 13th" (01:36). "Must Know" is never spoken either; its equivalent comes later: "మీరు miss అవ్వద్దు అని" ×2 (08:54, 15:34) and "ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి" (14:49).
- Hook density: 7.9 hype words/min (body about 1.6/min). See P25.

### P02 Intro and series framing
- **Greeting:** `[00:00] "welcome to AI news week five."` The greeting sits *inside* the hook as its first line. The spoken series name is "AI news week N", while the title says "AI Updates … -05". EP04 has the same greeting n-gram (`welcome to ai news week 4` ×2, from stats.md), so this formula holds across episodes.
- **Week number said?** Yes, "week five" (00:00).
- **Count promised?** **No.** He promises volume through the 9-teaser montage, not through a number.
- **Intro wrap (8 s):** `[01:01] "ఇవి ఈ వారం చెప్పబోయే AI updates. ఇక మొదలుపెడదామా? let's go."` (These are the AI updates I'll tell you this week. Shall we start? let's go.) followed by `[సంగీతం]` (01:05, 4 s sting).
- **Pre-roll CTA (17 s, before News 1):** `[01:09] "first thing videoలోకి వెళ్ళే ముందు 90% of the viewers మన page ని subscribe చేసుకోకుండా videos చేస్తున్నారు [ASR? చూస్తున్నారు]. మీరు చేసే ప్రతి చిన్న subscribe మమ్మల్ని motivate చేసి ఇలాంటి content ఇంకా చాలా తీసుకొచ్చేలా చేస్తది. so please do subscribe."` → stats.md shows `90 of the viewers మన` in 4 episodes, so this is a stock CTA.
- **Stay-till-the-end ask?** Not in the intro. It is planted inside News 1: `[03:30] "ఈ video lastలో అసలు ఏం build చేసిన అని ఒక five minutes లో చూపిస్తా."` (At the end of this video I'll show what I built, in five minutes.)
- **Publish-date stamp:** `[01:36] "ఈ video live లోకి వచ్చేది November 13th రోజు. అంటే just five days back launch చేసినారు."` → he dates the recording, which signals freshness (Nov 9 → 13 is really 4 days: the number is approximate).
- Intro length: 8 s strictly; 25 s with the pre-roll CTA. News 1 starts at 01:26.

### P03 Story selection and running order
- **Item count:** 11 news segments (9 bridged by him + 2 unedited inserts), 15 stories, 1 demo segment.
  - His own numbering: "first news" (01:26) → "second news" (03:49) → "third AI update" (05:07) → then **numbering stops**: "next news" (06:34), "next update" ×4 (08:57, 10:43, 12:10, 13:02) → "ఇది last update అన్నమాట" (14:54) → but two more segments follow (insert 15:30, demo 15:59).
  - **Is "13+" honest?** Counting new stories/products: Fable 5.2, Mythos 5.2, Anthropic IPO, Gemini 4 Carbon, Jensen affair, GPT six cyber, Grok/ChatGPT calling bots, Meta Muse Ember, Claude finance, ChatGPT business, Gemini Omni 1.2 Flash, Gemini Robotics 2.5, Gemini Hydrogen = **13 exactly**. The "+" = 2 late follow-ups (Jensen resigns, IPO officially announced). So the title counts *products*, not his segments (11). Two hook-only teasers (Firefox 81 bugs, India ₹23,000 cr) are not body items.
- **Categories in order:** model launch + agents (Anthropic) → money/IPO (Anthropic) → model launch/leaderboard race (Google) → scandal/leadership/geopolitics (Nvidia) → follow-ups (Nvidia, Anthropic) → cyber-security model (OpenAI) → agents/jobs/business (Grok, ChatGPT) → pricing (Meta) → consumer + business products (Claude, ChatGPT) → video-gen + robotics (Google) → agentic model (Google) → creative demo (Anthropic) → prediction.
- **Biggest item:** Fable 5.2 sits **first (143 s) and last (146 s demo)**. It bookends the episode, and the demo is the pay-off of a loop opened at 03:30.
- **Clustering:** both Anthropic stories are adjacent at the top (1–2). Cyber is chained: Mythos 5.2 (02:06) is called back inside GPT six cyber (10:19, "same Anthropic వాళ్ళు కూడా Mythos 5.2 …"). Google is **spread out** (3, 10, 11). Claude finance and ChatGPT business are paired as a "race" story.
- **Escalation?** No. Weight *descends*: heavy items first, the darkest story (Nvidia scandal) at about the 1/3 mark (06:34–08:57), lighter practical items in the middle and late, quick Google items at the tail, then the demo as a reward.
- **Company tally (segments):** Anthropic 4 + demo; Google 3; OpenAI 2.5; Nvidia 1.5; Meta 1; xAI 0.5.

### P04 Time budget
- **Hook 61 s · intro 8 s · pre-roll CTA 17 s · body 1019 s · outro 29 s** (total 1134 s).
  - Body = news 857 s + mid-CTA 16 s + demo 146 s.
  - Share: hook 5.4% · intro + CTA 2.2% · news 75.6% · CTA (mid) 1.4% · demo 12.9% · outro 2.6%.
- **Seconds per item:** mean per segment 77.9 s (857 / 11); mean per story 57.1 s, median 52 s (857 / 15).
- **Average hero segment** (≥ 75 s: News 1, 2, 3, 4, 6, 7, 9) **100.4 s**; **average quick segment** (News 5, 8, 10, 11) **38.5 s**. Ratio hero:quick = 7:4 by count and 703:154 s by time (82% of news time goes to hero items).
- Longest: demo 146 s, News 1 143 s. Shortest story: Gemini Omni 1.2 Flash 17 s (14:54–15:11).
- CTAs take 33 s in total (pre-roll 17 + mid 16), plus a 4 s card plug (04:57–05:05) and comment asks inside items (11:54–12:09, 13:00–13:02).

### P05 Segment beats — every item
Tags: Headline · Who · Context · What's new · How it works · Definition · Example/Analogy · Number · Clip/Demo · Why it matters · Reaction/Opinion · Prediction · Bridge.

**NEWS 1 — Fable 5.2 + Mythos 5.2 (01:26–03:49)**
1. Bridge + Callback `[01:26] "so first news వచ్చేసి ఇందాక చెప్పిన కదా"`
2. Headline `[01:28] "Claude వాళ్ళు Fable 5.2 and Mythos 5.2 అయితే launch చేసినారన్నమాట."`
3. Context (date) `[01:32] "date వచ్చేసి November ninth రోజు launch చేసినారు."`
4. Reaction (buzz) `[01:39] "ఈ five days లోనే market లో ఎంత హల్చల్ చేసింది అంటే అసలు ఈ Fable 5. point [ASR?] తోని games తయారు చేస్తున్నారు, softwares build చేస్తున్నారు, OS ఏ build చేస్తుంది."` (list of three)
5. What's new `[01:50] "మరి ఈ Fable 5.2 లో అంత speciality ఏముంది అంటే ఇది ఇంకా 30 x fast గా perform చేస్తుంది."`
6. Number + Comparison `[01:55] "దాంతో పాటుగా GPT six Astra తో పోల్చుకుంటే cheaper గా"`
7. Who (access) `[02:00] "so basicగా ఈ Fable 5.2 ఎవరికైతే available ఉంది అంటే Claude వాళ్ళు ఎవరైతే premium plan మీద ఉన్నారో వాళ్ళందరికీ"`
8. What's new (Mythos) `[02:06] "దాంతో పాటుగా వీళ్ళు Mythos 5.2 అని ఒకటి launch చేశారు."`
9. Reaction `[02:10] "ఇది కూడా చాలా interestingగా ఉండబోతుంది."`
10. Who (access) `[02:11] "కాకుంటే దీన్ని ప్రతి ఒక్కరికి access ఇయ్యలేదన్నమాట. చాలా కొంతమందికే ఎవరికి ఇచ్చినారు అంటే cyber security organizations వాళ్ళకి, life science organizations వాళ్ళకి"`
11. Definition `[02:29] "ఆ life sciencesలో ఏంటి అంటే biology మీద, ఆ DNA మీద what ever biology మీద work చేయడానికి"`
12. Callback `[02:37] "so basicగా ఇందాక చెప్పిన కదా ఈ Fable 5.2 use చేసుకొని ఒక operating systemఏ తయారు చేసినారు అని."`
13. How it works `[02:46] "వీళ్ళకి దీనికి ఒక prompt ఇచ్చేసి ఒక project SOP తయారు చేసి ఇచ్చేస్తే eight days తీసుకొని 1000 agents ని deploy చేసిందంట."`
14. Reaction `[02:52] "అసలు వినడానికే నాకు ఆశ్చర్యంగా ఉంది."` + honest limit `[02:56] "ఎంత ఎంత storage, ఎంత GPU దేని మీద నడుస్తుందో నాకు తెలియదు కానీ"`
15. Number + repetition `[03:00] "1000 agents తోని eight days కూర్చొని ఇదొక OS build చేసింది OS build చేసింది."`
16. What's new (detail) `[03:06] "OS build చేయడమే కాదు దాంట్లో drivers install చేసింది, file storage తయారు చేసింది, Windows ఇంకా login screen, install ప్రతి ఒక్కటి తయారు చేసిందంట."`
17. Example/Comparison `[03:13] "అంటే generalగా మనందరికీ తెలుసు కదా ఒక OS build చేయాలంటే ఎంతమంది కష్టపడాలి, ఎన్ని months పడతది అని. but ఈ Fable 5.2 eight days లో తయారు చేసింది."`
18. Reaction + Source (Twitter) `[03:21] "Fable 5.2 use చేసుకొని అసలు Twitter లో ఎంతమంది different different crazy things build చేస్తున్నారు అంటే నేను నిజంగా shock అయిన."`
19. First-hand + Open loop `[03:30] "నేను కూడా కొన్ని build చేసిన. ఈ video lastలో అసలు ఏం build చేసిన అని ఒక five minutes లో చూపిస్తా."`
20. Why it matters `[03:35] "ఈ Claude Fable 5.2 వచ్చిన తర్వాత మనం ఏం అర్థం చేసుకోవాలి big pictureలో అంటే మనం AI కి use చేసుకొని దాని నుంచి answers తీసుకునే దగ్గర నుంచి ఇప్పుడు AI ఏ coordinates చేసుకొని projects build చేస్తూ అంటే agents ని deploy చేస్తూ projects build చేసే stage వరకు మనం వచ్చేసినం."`
21. Bridge `[03:49] "so second news"`

**NEWS 2 — Anthropic IPO (03:49–05:07)**
1. Bridge + Headline + Context `[03:50] "వచ్చేసి Anthropic వాళ్ళు finally after ఇన్ని గొడవలు తర్వాత ఇప్పుడు IPO లోకి వస్తున్నారన్నమాట."` (finally, after so many fights)
2. Callback (own video) `[03:54] "నేను last week కూడా ఒక AI bubble burst అనే ఒక video చేసిన."`
3. Number (old) `[03:59] "two trillion dollars valuationలో IPOకి తీసుకొద్దామని public talk అయితే వచ్చింది."`
4. What's new (self-Q) `[04:04] "కానీ ఇప్పుడు ఆ valuation ఎంతకు పడిపోయింది అంటే 1.4 trillion dollarకి పడిపోయింది అన్నమాట."`
5. Callback `[04:08] "అసలు ఏం జరిగింది ఏంటి అనేది ఇంకొక videoలో అయితే మాట్లాడిన."`
6. Number `[04:12] "825 million shares ని sell చేద్దాం అనుకుంటున్నారు. price range వచ్చేసి 70 to 75 dollars per share."`
7. Definition (restatement) `[04:17] "అంటే ఒక్క share కి 70 75 dollars."`
8. Comparison `[04:20] "ఇప్పుడు Nvidia చూసుకున్న almost around నాకు తెలిసి 170 180 dollars ఉంది."`
9. Prediction/Opinion (conditional) `[04:26] "ఒకవేళ వీళ్ళు అనుకున్న valuation 1.4 trillion dollar గనక hit అయితే నాకు తెలిసి this is one of the biggest IPOs ever"`
10. Why it matters `[04:34] "public కూడా AI companies ని AI labs ని … believe చేసి money పెట్టడానికి ముందలికి వస్తున్నారు అది మనకు అయితే ఒక clarity వచ్చేస్తది అన్నమాట."`
11. Definition (tag) `[04:39] "Anthropic అనేది AI labఏ కదా"`
12. Context (cause) `[04:46] "but to [two] trillion dollar నుంచి 1.4 trillion dollar కి పడడానికి last week మొత్తం AI stocks అన్నీ పడిపోయినాయి US లో ఉన్న stocks అన్నీ పడి 2.3 trillion dollars అయితే market నుంచి loss అయినాయి."`
13. CTA (cards) `[04:57] "అది ఎందుకు loss అయింది అనే దాని గురించి ఒక video చేసిన దానికి సంబంధించిన cards లో పెడుతున్న. … ఆ video కూడా మీరు చూడండి."`
14. Bridge `[05:05] "so"` → 05:07.

**NEWS 3 — Gemini 4 Carbon (05:07–06:34)**
1. Bridge + Headline `[05:07] "third AI update వచ్చేసి Gemini వాళ్ళు Gemini four Carbon అని launch చేసినారన్నమాట."`
2. Context (before/now) `[05:10] "వీళ్ళు just last timeఏ Gemini Argon అని launch చేసినారు మరి దాని మీద hype వచ్చింది తర్వాత వెళ్ళిపోయింది. ఇప్పుడు Gemini four Carbon launch చేసినారు."`
3. What's new `[05:18] "launch చేసిన next days కే next few days కే ఇది leader board లో top లోకి వచ్చేసింది అన్నమాట."`
4. How it works `[05:24] "Claude wall [ASR? వాళ్ళ] తో ఇంకా GPT wall తో bench marks ని compare చేసుకొని ఇది leader board లో first కి వచ్చింది."`
5. What's new (twist) `[05:29] "కాకుంటే ఏం జరిగింది అంటే twist ఏంటి అంటే just two weeks లో first place లో ఉన్నది fourth place లోకి వచ్చిందన్నమాట."`
6. Number/Comparison (ranking) `[05:35] "ఈ first place second place third place ఎవరు తీసుకున్నారు అంటే Fable వాళ్ళు 5.2 … దాని తర్వాత Opus 5.5 second వచ్చింది. దాని తర్వాత GPT six third వచ్చింది"`
7. Who (access) `[05:50] "ఇది అందరికీ కూడా access ఇవ్వలేదు అన్నమాట ఎవరైతే Google AI premium plans pay చేస్తున్నారో వాళ్ళకి ఇచ్చినారు."`
8. Source/Opinion (borrowed verdict) `[05:57] "but బయట వచ్చిన talk ఏంటి అంటే దీంట్లో అంత matter ఏం లేదు ఇంతకుముందు ఉన్న Gemini four Argon లాగానే ఉంది"`
9. Question to viewer `[06:08] "so matter దీని నుంచి నేను ఏం చెప్పాలి అనుకుంటున్నా అంటే ఒక్కసారి మీరే ఆలోచించండి situation ఎలా ఉందో."`
10. Reaction `[06:19] "అసలు ఇది running raceఆ అసలు ఏం జరుగుతుందో నాకు అర్థమైతే లేదు."`
11. Why it matters `[06:29] "ఒక company disrupt అయిపోవడానికి ఇప్పుడు weeks days లో అయిపోతుంది అని అర్థమవుతుంది clear గా."`
12. Bridge `[06:34] "so next"`

**NEWS 4 — Nvidia, Jensen Huang (06:34–08:20)**
1. Bridge with a shock line `[06:34] "so next news వచ్చేసి అసలు last four five days నుంచి ప్రతి ఒక్కరు shock లో ఉన్నారు అన్నమాట."`
2. Who `[06:40] "ప్రపంచంలోనే biggest AI hardware company Nvidia CEO Jensen Huang"`
3. Headline `[06:45] "ఒక వేరే company founder mega speed [ASR?] అనే company founder ఆమె name వచ్చేసి Alice Huang అన్నమాట. ఆమెతోని intimate relationship లో ఉన్నాడు."`
4. Definition (restatement) `[06:52] "అంటే Jensen Huang కి already wife ఉంది"`
5. Source (rumour) `[07:03] "reports ప్రకారం ఏమేమి చెప్తున్నారు అంటే … ఆమె China కి information ఇవ్వడానికి gather చేస్తుంది information అని చెప్తున్నారు."`
6. Context (geopolitics) `[07:10] "already మీకు తెలుసు US లో ఎలాంటి situation జరుగుతున్నాయి, China కి US కి ఎలాంటి war జరుగుతుంది, race లో ఎవరు ముందు ఉండాలి, ఎవరు ముందు ఉండాలి అని కొట్టుకుంటున్నారు."`
7. Why it matters `[07:19] "ఈ time లో ఈ Jensen Huang matter బయటికి రావడం, AI hardware biggest company అది కూడా."`
8. Source (confirmed) `[07:25] "Jensen Huang matter ఏదో fake గా వచ్చిందంటే కాదు. అతనే ఒప్పుకున్నాడు స్వయంగా employees అందరికీ mails రాసి apologies రాసి … so it's proven thing."`
9. What's new `[07:36] "ఇప్పుడు ఏమంటున్నారు అంటే Nvidia నుంచి Jensen Huang ని CEO లాగా తీసేద్దాం అనే ఒక talks అయితే వస్తున్నాయి అన్నమాట."` (4 s pause follows, 07:42 → 07:46 "but")
10. Context (company) `[07:47] "last few years నుంచి మీరు చూసుకుంటే Nvidia ఎంత proper గా grow అయింది అంటే Nvidia అనేది ప్రతి ఒక్క పెద్ద companyకి వీళ్లే GPUs ని, chips ని తయారు చేసి ఇస్తున్నారు"`
11. Source (unconfirmed) `[08:01] "China కి information ఇచ్చినారా అసలు ఏం జరిగింది అనేది ఇంకా reports లో ఉందన్నమాట. ఇంకా అది బయటికి రాలేదు."`
12. Consequence `[08:05] "news వచ్చిన దగ్గర నుంచి Nvidia stocks అనేవి పడిపోయినాయి … investigation లో పెట్టినారు."`
13. Open question `[08:15] "అతను CEO లాగా ఉంటాడా లేడా ఇంకా బయటికి రావాల్సిన విషయం ఉంది."`
14. Close `[08:20] "so Nvidia గురించి అయితే ఇంతే."` → no personal opinion in this item (the only item without one).

**NEWS 5 — LATE INSERT (08:20–08:57)**
1. Meta-note `[08:20] "so guys video మొత్తం edit అయిపోయినాక రెండు news లు వచ్చినాయి అందుకే ఇది edit లేకుండా పెడుతున్న"`
2. Headline A `[08:24] "first thing ఏంటి అంటే Nvidia CEO Jensen Huang resign చేసిండు."`
3. Who + Number `[08:29] "ప్రపంచంలోనే the biggest AI hardware company five trillion dollar కొట్టిన company"`
4. Reaction `[08:34] "Jensen Huang resign చేయడం అనేది చాలా shocking news అందరికీ."`
5. Prediction (refused) `[08:38] "మరి రేపటి నుంచి ఏం జరగబోతుందో ఇంకా ఎవరికీ తెలియదు."`
6. Headline B `[08:39] "second that [ASR? thing] వచ్చేసి Anthropic వాళ్ళు final గా IPO అయితే announce చేసేసినారు."`
7. Source `[08:43] "వాళ్ళు ఒక blog release చేసినారు. దాంట్లో వాళ్ళ company ఎంత revenue చేసింది అని మా దాంట్లో invest చేయండి అని చూపించడానికి"`
8. Close (FOMO) `[08:52] "so ఈ రెండు main updates. so మళ్ళీ మీరు miss అవ్వద్దు అని ఇది కూడా add చేస్తున్న"`
- Note: he keeps the now-stale News 4 line ("ఉంటాడా లేడా ఇంకా బయటికి రావాల్సిన విషయం") and *appends* the correction instead of re-editing. The rawness is part of the device.

**NEWS 6 — GPT six cyber (08:57–10:27)**
1. Bridge + Headline `[08:57] "so next update వచ్చేసి OpenAI వాళ్ళు GPT six cyber అని launch చేసినారు అన్నమాట."`
2. Definition `[09:01] "ఇది GPT six Astra కి extended version అన్నమాట."`
3. What's new `[09:05] "so ఇది complete గా cyber security కోసమే technologyని వీళ్ళు తయారు చేసినారు."`
4. How it works `[09:11] "so ఈ GPT six cyber ఏం చేస్తది అంటే cyber security లో ఏమేమి threats ఉన్నాయి or bugs ఏమున్నాయి కనిపెట్టడానికి లేకుంటే ఆ software లో ఉన్న loop holes ని కనిపెట్టడానికి ఇది specialized అన్నమాట."`
5. Why it matters `[09:20] "so ఇప్పుడు మీరు future లో చూసుకుంటే ప్రతి companyకి security అనేది చాలా చాలా important."`
6. Context `[09:26] "ఎందుకంటే ఈ AI వల్ల hackers కూడా పెరుగుతున్నారు."`
7. Example `[09:31] "మొన్న recent గా చూసుకుంటే Binance లో Binance founder account నుంచి six billion dollar something hackers కొట్టేసినారు."`
8. Status `[09:41] "ఈ GPT six cyber ఇంకా testing లో ఉందన్నమాట."` (4 s gap mid-sentence, 09:41 → 09:45)
9. How it works (red-teaming) `[09:48] "companies ఏం చేస్తాయి అంటే ఇలాంటి models build చేసినప్పుడు first defenders కి ఇస్తారు అన్నమాట. అంటే ప్రతి ఒక్కళ్ళకి access చేయకుండా defenders కి access ఇస్తారు. వాళ్ళు ఏం చేస్తారు ఈ models ని tempt [ASR?] చేయడానికి try చేస్తారు అన్నమాట. అంటే వీళ్ళకి ఈ models కి కావాలనే passwords చెప్పి లేకుంటే loop holes చెప్పి దాన్ని hack చెయ్ దీన్ని hack చెయ్ చెప్పడానికి. ఇది దాన్ని తట్టుకో గలుగుతుందా లేదా అని చూస్తారు అన్నమాట."`
10. Number/Comparison `[10:06] "so general గా GPT six Astra 42 points GPT cyber వచ్చేసి 48.5 points"` (benchmark not named; [సంగీతం] sting at 10:13)
11. Why it matters (repeated) `[10:15] "so future లో ప్రతి companyకి security important"`
12. Comparison (callback) `[10:19] "same Anthropic వాళ్ళు కూడా Mythos 5.2 అని వాళ్ళు కూడా cyber security మీదనే work చేస్తున్నారు."`
13. Reaction (didactic close) `[10:23] "so మీకు అర్థమై ఉంటది cyber security ఎంత important"`

**NEWS 7 — Grok/ChatGPT calling bots (10:43–12:10)**
1. Bridge + Headline `[10:43] "next update ఏంటి అంటే Grok వాళ్ళ bots ఉన్నాయి కదా"`
2. Who `[10:45] "so basic గా Chat GPT వాళ్ళకి Dots [ASR? bots] Grok వాళ్ళకి bots ఉన్నాయి."`
3. What's new/Definition `[10:49] "so ఈ bots ఏం చేస్తున్నాయి అంటే customer callings ని replace చేస్తున్నాయి అన్నమాట."`
4. Example (2nd person) `[10:54] "ఇప్పుడు ఎవరైనా for example Grok లో plan తీసుకున్నారు అనుకోండి మీరు వెళ్లి plan వద్దు అనుకుంటే cancel చేసుకోవాల్సిన అవసరం లేదు. ఈ botఏ ఆ customer care support తో మాట్లాడి ఆ plan ఉంచాలా cancel చేయాలా decide అయితది అన్నమాట."`
5. Example (twist) `[11:06] "ఇక్కడ twist ఏంటి అంటే … అంటే ఇక్కడ AI call చేస్తుంది అక్కడ AI call ని lift చేస్తుంది. AI కి AI కి communication జరుగుతుంది"`
6. Opinion `[11:23] "so నేనేం చెప్దాం అనుకుంటున్నా అంటే calling agents recent గా చాలా work అవుతుంది అన్నమాట."`
7. Why it matters (business/jobs) `[11:28] "ఎవరికైనా companies different different business ఉన్నవాళ్ళు sales people ని తీసేసి ఈ AI calling agents ని use చేస్తున్నారు."`
8. Definition `[11:34] "అంటే మన తరపున మీ sales people తరపున ఈ AI agent ఏ call చేసి మీ sales people లాగానే అంటే human లాగానే మాట్లాడి customers ని close చేస్తుంది."`
9. Reaction (changed mind) `[11:43] "first నేనేం అనుకున్న అంటే ఇది work out కాదు AI agent తో మాట్లాడితే మనకు artificial గా ఉంటది అనుకున్నా. కానీ ఇది ఎట్లా తయారైంది అంటే same human లాగానే మాట్లాడగలుగుతుంది"`
10. CTA (future video) `[11:54] "so ఒకవేళ ఈ calling agents గురించి మీకు ఏమైనా special video కావాలి అంటే నేను కచ్చితంగా దాని మీద ఒక dedicated video చేసి … దాని గురించి మీరు comments లో demand చేయండి."`

**NEWS 8 — Meta Muse Ember (12:10–13:02)**
1. Bridge + Headline `[12:10] "next update వచ్చేసి Meta's వాళ్ళ Muse Ember అనే ఒక model ఉందన్నమాట."`
2. What's new `[12:12] "ఇది అన్నిటికంటే cheapest model."`
3. Opinion (de-hype) `[12:14] "so దీంట్లో పెద్ద matter లేదు ఎక్కువ మాట్లాడుకోవడానికి."`
4. Number `[12:17] "but వీళ్ళు 10 cents లో input tokens million input tokens ని just 50 cents లో million output tokens ని ఇస్తున్నారంట."`
5. Comparison `[12:23] "so basic గా dollars లో cost అయ్యేది వీళ్ళు cents లోకి తీసుకొచ్చినారు."`
6. Prediction (hedged) `[12:27] "may be future లో దాన్ని ఇంకా తగ్గించొచ్చు లేకుంటే ఆ token size ని కూడా పెంచొచ్చు."`
7. How it works `[12:33] "so పోతున్న కొద్దీ ఏం జరుగుతుంది అంటే వాళ్ళ models కూడా ఇంకా proper గా train అయి వాళ్ళు కూడా మనకి తక్కువకి ఇస్తున్నారు అన్నమాట."`
8. Definition (number) `[12:38] "అంటే 10 cents అంటే ఎంత 0.10 dollars."`
9. Why it matters `[12:44] "so ప్రతి ఒక్క company ఆ model price ని … తగ్గిస్తూ వస్తది. అలా అయితేనే వాళ్ళు race లో ఉంటారు. so that every one can use that."`
10. Prediction (self-callback) `[12:52] "so నేనేం చెప్దాం అనుకుంటున్నా అంటే last videoలో ఒకసారి చెప్పిన అంటే future లో మనం recharge చేసుకున్నంత తక్కువ price లో AI models ని use చేయాల్సి వస్తదని."`
11. Question/CTA `[13:00] "అసలు దీని గురించి మీరేమనుకుంటున్నారో comments లో చెప్పండి."`

**NEWS 9 — Claude finance + ChatGPT business (13:02–14:54)**
1. Bridge + Callback `[13:02] "so next update వచ్చేసి ఇందాਕ చెప్పిన కదా Claude మన bank accounts చదివే capacity దానికి వచ్చేసింది అని."` (the caption really ends this word with the Gurmukhi letter ਕ; read it as ఇందాక)
2. Headline ×2 `[13:07] "so Claude వాళ్ళు finance అని ఒకటి launch చేసినారు. Chat GPT వాళ్ళు business అని launch చేసినారు అన్నమాట."`
3. Context/Opinion (race) `[13:11] "so basic గా ఏమైపోతది అంటే ఒకరు launch చేస్తే ఇంకొకరు launch చేస్తారు. అలానే నడుస్తూ ఉంటది AI race అనేది. ఎందుకంటే race లో ముందుండాలి అంటే అన్ని features అందరూ తీసుకురావాలి."`
4. How it works `[13:18] "so basic గా Claude finance ఏం చేస్తది అంటే మీ bank account ని దీనికి connect చేయొచ్చు అన్నమాట."`
5. Who (access, India) `[13:23] "present ఇది Indiaలో లేదు. US వాళ్ళకి మాత్రమే access ఉంది. next Indiaకి కూడా వస్తుంది."`
6. How it works (repeat) + Example (list, anaphora "ఎక్కడ" ×6) `[13:28] "so ఈ Claude finance ఏం చేస్తది అంటే bank account link చేసిన తర్వాత దాని దగ్గర మనం data మొత్తం ఉంటది. మనం ఎక్కడ spend చేస్తున్నాం, ఎక్కడ ఖర్చు పెడుతున్నాం, I mean ఎక్కడ over spend చేస్తున్నాం, ఎక్కడ credit card limits ఎక్కడ దాకా ఉన్నాయి and ఎక్కడ అవసరం లేని ఖర్చులు ఉన్నాయి everything దానికి తెలుస్తదంట."`
7. Example (role-play, AI voice in నువ్వు) `[13:44] "so next time మనం వెళ్లి దాన్ని ఏమైనా question అడిగితే అది clear గా మనకి bank account నుంచి answers ఇస్తది. నువ్వు ఈ ఖర్చు తగ్గించుకోవచ్చు, ఇక్కడ extra spend చేస్తున్నావ్, ఇక్కడ అవసరం లేని ఖర్చు వచ్చింది, అసలు ఈ పైసలు నువ్వు కట్టినవి కాదు …"`
8. What's new (B) `[14:03] "ఈ ChatGPT business ఏం చేసింది అంటే ChatGPT businesses ఎలా work అయితది అంటే"`
9. Example (2nd person, small business) `[14:06] "for example మీకు ఒక business ఉంది అనుకుందాం. మీ business లో మీరు ఏం చేస్తారు అంటే మీరు mobiles అమ్ముతారు అనుకుందాం."`
10. How it works `[14:12] "ChatGPT business లో మీరు on board అయి మీకు సంబంధించిన data దానికి ఇచ్చేసినాక అది దానింతటదే train అయితది."`
11. Opinion `[14:38] "so ఇది ఎందుకు నేను చెప్తున్నా … ఈ ChatGPT వాళ్ళు ఏం చేస్తున్నారు అంటే ప్రతి చిన్న దాంట్లో కూడా దూరిపోతున్నారు అన్నమాట"` (they're poking into every little thing)
12. Why it matters `[14:47] "so అది Claude finance and ChatGPT business ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి"`
13. Promise `[14:50] "but Indiaలో access ఎప్పుడు వస్తదో లేదు వచ్చిన తర్వాత మళ్ళీ update కూడా ఇస్తా."`

**NEWS 10 — Gemini Omni 1.2 Flash + Robotics 2.5 (14:54–15:30)**
1. Bridge + Headline `[14:54] "so yeah ఇది last update అన్నమాట Gemini వాళ్ళు Omni 1.2 Flash అని ఒకటి launch చేసినారు దాని తర్వాత robotics 2.5 ఈ రెండు కొత్త models అన్నమాట."`
2. What's new `[15:01] "so ఈ Omni 1.2 speciality ఏంటి అంటే ఇది cheapest model అన్నమాట … తక్కువ tokens ని బంద్ [ASR? burn] చేస్తూ మంచి video generation model అన్నమాట ఇది."`
3. Definition `[15:11] "so Gemini robotics 2.5 ఏం చేస్తది అంటే ఇది specially into robotics."`
4. Example `[15:15] "so దీంతో already testలు చేస్తున్నారు అన్నమాట labs లో work చేస్తుంది already కొన్ని cars parts fix చేయడానికి"`
5. Reaction (hearsay) `[15:24] "robotics task లో ఈ robotics 2.5 అనే model నిజంగా crazyగా work చేస్తుందంట."`
6. Close `[15:28] "ఈ రెండు Gemini నుంచి వచ్చిన కొత్త updates."`

**NEWS 11 — LATE INSERT: Gemini Hydrogen (15:30–15:59)**
1. Meta-note `[15:30] "and మళ్ళీ మొత్తం video అయిపోయినాక మళ్ళీ ఇంకొక update కూడా release చేసినారు Google వాళ్ళు అయితే మీరు updates miss అవ్వద్దు అని ఇది కూడా చేసి పెడుతున్న edit కూడా లేకుండా."`
2. Headline `[15:37] "so Google వాళ్ళు Gemini Hydrogen అని ఒకటి release చేసినారు అన్నమాట agentic work flows build చేయడానికి."`
3. Reaction (humour) `[15:41] "మరి నాకు అర్థం కానిది ఏంటంటే Google వాళ్ళు అన్ని element names వాడతున్నారు last time Argon release చేసినారు తర్వాత Carbon release చేసినారు ఇప్పుడు Hydrogen release చేసినారు."`
4. What's new/Why `[15:50] "so yeah ఇది completely agentic work flows ని build చేయడానికి and ఇంకా efficient గా తయారవడానికి Google Hydrogen Gemini Hydrogen help అయితది."`

**DEMO — Fable 5.2 builds (15:59–18:25)**
1. Callback `[15:59] "ఇందాక చెప్పిన కదా Fable వాళ్ళు launch చేసిన కొన్ని crazy things developers build చేసిన కొన్ని crazy things చూపిస్తాను ఒకసారి చూపిస్తా చూడండి."` (the 03:30 promise was "what *I* built"; the pay-off is what *developers* built)
2. Screen cue `[16:05] "so వీళ్ళ first screen మీద చూసుకుంటే three different games ఉన్నాయి అన్నమాట"`
3. Comparison `[16:11] "ఇంతకుముందు ఒక game developer గాని ఒక game company గాని ఒక game తయారు చేయాలి అంటే కొన్ని months కొన్ని companies అయితే సంవత్సరాలు సంవత్సరాలు తీసుకుంటది. similar types of games ని ఇది eight days లో eight hours లో 10 hours లో build చేస్తుంది అన్నమాట."`
4. Clip/Demo 1, Salt Line `[16:26]` + Comparison `[16:30] "call of Duty ఎంత మాండీ [ASR? ఎంతమంది] ఆడుంటారో తెలియదు కానీ same Claude of Duty [ASR? or pun] level లో దింపింది graphics ఆ వర్షం sound లు"`; game audio 16:39–16:43
5. Definition (by contrast) `[16:49] "proper ఇదంతా website లో నడుస్తున్న game ఇది మళ్ళీ."`
6. Clip/Demo 2, Indiranagar 3D `[17:10] "ఇది బెంగళూరులో ఒక person తయారు చేసినారు అన్నమాట ఇందిరా నగర్ బెంగళూరులో famous ఆ place ని మొత్తం … చూడండి metro కూడా కదులుతుంది … చిన్న చిన్న autos bikes … పద్మా Medicals అంట ఆ shop detailing కూడా వచ్చింది అన్నమాట."`
7. Why it matters `[17:33] "so ఇలాంటివి నేను ఏమనుకున్నాను అంటే real estate వాళ్ళకి చాలా బాగా help అయితది … ఇలాంటి miniatures తయారు చేసి clients కి చూపియడం గాని చేయొచ్చు అని నాకైతే అర్థమైంది."`
8. Clip/Demo 3–5 `[17:49] "so the clock makers heart అని ఒకటి ఉంది Tide right అని ఒకటి ఉంది"` + Comparison `[17:54] "ఆ photo చూస్తుంటే ఎక్కడనో some ఆ GT A five లోనో లేకుంటే the last of us ఎక్కడనో PS five లో ఆడినట్టు గుర్తువస్తుంది నాకు"` + "set Sail" (18:01)
9. Reaction `[18:07] "O God"` `[18:08] "see the graphics guys"`
10. Hedge `[18:12] "maybe starting కాబట్టి ఇంకా కొన్ని కొన్ని glitches ఉంటాయి"`
11. Why it matters / Definition `[18:14] "ఇది complete గా website లో నడుస్తున్న game ఇది ఎక్కడ Play store లో లేదు మనం ఎక్కించుకోలేదు install చేసి పెద్ద, పెద్ద 100 GB storage కూడా కాదు. just website లో నడుస్తున్న game ఇది."`

**P05 summary: the most common order**
`[so next update వచ్చేసి] + [Company] వాళ్ళు [Product] అని (ఒకటి) launch చేసినారు (అన్నమాట)` → self-question `[Product] ఏం చేస్తది అంటే …` (What's new / How) → **Who gets it / access** → Example *or* Number → `నేనేం చెప్దాం అనుకుంటున్నా అంటే …` (Opinion) → Why it matters (`future లో …`, `big pictureలో …`) → closer or CTA → bridge.

Beat presence across the 11 news segments:
| Beat | Segments | Note |
|---|---|---|
| Headline | 11/11 | fused with the bridge in 8/11 (one sentence) |
| What's new | 11/11 | usually a self-question: "ఏం చేస్తది అంటే", "speciality ఏంటి అంటే" |
| Reaction/Opinion | 10/11 | the only exception is News 4 (Nvidia scandal), told neutrally |
| Why it matters | 8/11 | missing in 5, 10, 11 (the inserts and quick items) |
| Context | 7/11 | short: about 10 s per item |
| Definition | 7/11 | mostly function definitions and restatements with "అంటే" |
| Example/Analogy | 6/11 | 4 of them in second person or role-play |
| Number | 6/11 | |
| How it works | 5/11 | |
| Who (access/availability) | 5/11 | premium plan, select orgs, defenders, US-only/India later |
| Prediction | 4/11 + outro | |
| Explicit closer line | 5/11 | "so Nvidia గురించి అయితే ఇంతే", "so ఈ రెండు main updates" … |
| CTA as closer | 3/11 | cards, comment-demand, comment-opinion |
| Clip/Demo | 0/11 | all demo material sits in one end block |

### P06 Bridges (every one, verbatim)
| Time | Bridge | Type |
|---|---|---|
| 01:26 | "so first news వచ్చేసి ఇందాక చెప్పిన కదా Claude వాళ్ళు …" | numbered + callback |
| 01:55 | "దాంతో పాటుగా GPT six Astra తో పోల్చుకుంటే" | internal add-on |
| 02:06 | "దాంతో పాటుగా వీళ్ళు Mythos 5.2 అని ఒకటి launch చేశారు." | internal (sub-item) |
| 03:49 | "so second news వచ్చేసి Anthropic వాళ్ళు …" | numbered |
| 05:05 | "so third AI update వచ్చేసి Gemini వాళ్ళు …" | numbered |
| 06:34 | "so next news వచ్చేసి అసలు last four five days నుంచి ప్రతి ఒక్కరు shock లో ఉన్నారు అన్నమాట." | narrative + shock teaser (the only bridge with an emotional teaser) |
| 08:20 | "so Nvidia గురించి అయితే ఇంతే. so guys video మొత్తం edit అయిపోయినాక రెండు news లు వచ్చినాయి అందుకే ఇది edit లేకుండా పెడుతున్న" | close + meta (live insert) |
| 08:24 | "first thing ఏంటి అంటే" | numbered inside the insert |
| 08:39 | "second that [ASR? thing] వచ్చేసి" | numbered inside the insert |
| 08:52 | "so ఈ రెండు main updates. so మళ్ళీ మీరు miss అవ్వద్దు అని ఇది కూడా add చేస్తున్న" | close + FOMO |
| 08:57 | "so next update వచ్చేసి OpenAI వాళ్ళు …" | "next" formula |
| 10:41 | "thank you. so next update ఏంటి అంటే Grok వాళ్ళ bots ఉన్నాయి కదా" | after the CTA; self-question |
| 12:09 | "comments లో demand చేయండి. so next update వచ్చేసి Meta's వాళ్ళ …" | after the CTA |
| 13:01 | "comments లో చెప్పండి. so next update వచ్చేసి ఇందాਕ [= ఇందాక] చెప్పిన కదా Claude …" | after the CTA + callback |
| 14:54 | "so yeah ఇది last update అన్నమాట Gemini వాళ్ళు …" | "last" flag (false: 2 more segments follow) |
| 15:30 | "and మళ్ళీ మొత్తం video అయిపోయినాక మళ్ళీ ఇంకొక update కూడా release చేసినారు" | meta (live insert) |
| 15:59 | "ఇందాక చెప్పిన కదా Fable వాళ్ళు launch చేసిన కొన్ని crazy things … చూపిస్తా చూడండి." | callback to the open loop |
| 16:26 | "so first thing వచ్చేసి salt line అని ఒక …" | numbered inside the demo |
| 17:08 | "and second interesting thing వచ్చేసి" | numbered inside the demo |
| 17:44 | "and ఆ తర్వాత ఇంకా ఇంకొక game గురించి చూసుకుంటే let's see" | demo |
| 18:23 | "so future of games ఎలా ఉండబోతుంది అంటే" | demo → prediction |
- **Formula:** `so + [first/second/third/next/last] + [news/update] + వచ్చేసి | ఏంటి అంటే`. The word **"వచ్చేసి" works as a topic copula ×14** ("X వచ్చేసి Y" = "X is Y": "date వచ్చేసి November ninth" 01:32, "price range వచ్చేసి 70" 04:15, "ఆమె name వచ్చేసి Alice Huang" 06:49).
- Numbered ordinals run for the first 3 items only, then "next". There are no "the next one is even bigger"-type teaser bridges, except the shock line at 06:34. Bridges are flat and functional. Item closers are separate lines ("so Nvidia గురించి అయితే ఇంతే", "ఈ రెండు Gemini నుంచి వచ్చిన కొత్త updates").

### P07 Retention devices
- **Open loops (set-up → pay-off):**
  - 00:16 "valuation ఎంతో తెలుసా?" → 04:04 "1.4 trillion dollarకి" (3 m 48 s)
  - 00:33 Claude reads your bank account → 13:02 explicit callback (12 m 29 s, the longest loop)
  - 03:30 "ఈ video lastలో … చూపిస్తా" → 15:59 demo (12 m 29 s). **Paid off with a change**: he promised what *he* built "in five minutes" and delivered *developers'* builds in 2 m 26 s.
  - 00:31 Grok "shockలు మీద shockలు" → 10:43
  - 00:36 Firefox 81 bugs → **never paid** (GPT six cyber covers the topic, not the claim)
  - 00:47 India ₹23,000 crores → **never paid**
- **Callbacks within the episode:** "ఇందాక చెప్పిన కదా" **×4** (01:28, 02:37, 13:04, 15:59); Mythos is called back in the cyber story (10:19); Argon → Carbon → Hydrogen (15:45).
- **Callbacks to earlier episodes ×4:** "నేను last week కూడా ఒక AI bubble burst అనే ఒక video చేసిన" (03:54); "ఇంకొక videoలో అయితే మాట్లాడిన" (04:10); "ఒక video చేసిన దానికి సంబంధించిన cards లో పెడుతున్న" (04:59); "last videoలో ఒకసారి చెప్పిన" (12:54).
- **Pattern interrupts:** a music sting after "let's go" (01:05); `[సంగీతం]` on a number reveal (10:13); **two unedited "breaking" inserts** (08:20, 15:30); the mid-video CTA opens with an apology (10:27); live screen-share with game audio (16:39, 16:51, 18:03 gaps); "O God" (18:07).
- **Future-content promises (loops beyond the episode):** a calling-agents tutorial "comments లో demand చేయండి" (12:07); "Indiaలో access … వచ్చిన తర్వాత మళ్ళీ update కూడా ఇస్తా" (14:52).

### P08 Outro
- **Week summary?** No. **Final opinion?** Yes: a personal prediction about games (see P16). **CTA in the outro?** None. CTAs live at 01:09 (pre-roll), 10:27 (mid-roll) and in comment prompts at 12:07 and 13:00. **Next-week tease?** None.
- **Sign-off (verbatim):** `[18:48] "and thank you so much for watching signing of [off] tech Boy Deepak."` → stats.md shows `thank you so much` in 7/7 episodes and `signing off tech boy deepak` in 5 episodes, so this is a fixed formula.
- **Outro length:** 29 s (prediction 23 s + sign-off 6 s), at 194 WPM: he exits fast.

---

## B. Explanation

| Item | Term defined | Device (P10) | Example + domain (P11) | Why it matters (P12) | Comparison (P13) | Numbers said as (P14) | Source signal (P15) | Opinion (P16) |
|---|---|---|---|---|---|---|---|---|
| 1 Fable/Mythos | Fable 5.2 speciality; Mythos access; "life sciences"; multi-agent build; OS parts | self-question "speciality ఏముంది అంటే"; inline gloss "ఏంటి అంటే biology మీద"; restatement "అంటే agents ని deploy చేస్తూ"; list of components | "sci-fi movie లా" (cinema, hook); "ఒక OS build చేయాలంటే ఎంతమంది కష్టపడాలి, ఎన్ని months" (work effort) | "answers తీసుకునే దగ్గర నుంచి … projects build చేసే stage వరకు మనం వచ్చేసినం" (everyone who uses AI) | vs GPT six Astra (cheaper, 30x); months vs eight days | "30 x", "1000 agents" ×4, "eight days" ×5, "November ninth", "November 13th", "five days back" | Twitter/Instagram buzz; -అంట ×3; first-hand "నేను కూడా కొన్ని build చేసిన" | strong awe: "నాకు ఆశ్చర్యంగా ఉంది", "నేను నిజంగా shock అయిన" |
| 2 IPO | AI lab (tag); per share (restated); IPO itself NOT defined | tag "అనేది … కదా"; restatement "అంటే ఒక్క share కి" | Nvidia share price as a yardstick (money) | "public … money పెట్టడానికి ముందలికి వస్తున్నారు అది మనకు అయితే ఒక clarity" (investors, public) | $70–75 vs Nvidia $170–180; $2T → $1.4T | "two trillion dollars", "1.4 trillion dollar" ×3, "825 million shares", "70 to 75 dollars per share", "2.3 trillion dollars"; all in USD, no rupees | "public talk"; his own earlier videos; "నాకు తెలిసి" ×2 | conditional superlative: "this is one of the biggest IPOs ever" |
| 3 Gemini Carbon | leader board / bench marks used but not defined | in-use only | "running race" (sport metaphor) | "ఒక company disrupt అయిపోవడానికి ఇప్పుడు weeks days లో" (companies) | Argon vs Carbon; ranking Fable > Opus 5.5 > GPT six > Carbon | ordinals first–fourth; "two weeks", "to [two] days" | "బయట వచ్చిన talk ఏంటి అంటే" | bemused: "నాకు అర్థమైతే లేదు"; borrows the verdict "అంత matter ఏం లేదు" from "talk" |
| 4 Nvidia/Jensen | relationship restated "అంటే Jensen Huang కి already wife ఉంది" | restatement | US–China race (geopolitics) | AI-hardware leader in a US–China race; stock fall | none | no figures in the item; "last four five days" | "reports ప్రకారం", "చెప్తున్నారు" ×2, "అతనే ఒప్పుకున్నాడు … mails రాసి", "so it's proven thing", "ఇంకా reports లో … బయటికి రాలేదు", "talks" | none (neutral reporter) |
| 5 Inserts | — | — | — | "మీరు miss అవ్వద్దు అని" | — | "five trillion dollar కొట్టిన company" | "blog release చేసినారు" ×2 | "చాలా shocking news అందరికీ"; refuses to predict |
| 6 GPT six cyber | GPT six cyber = "extended version"; its function; defenders/red-teaming | one-liner + self-question "ఏం చేస్తది అంటే" + process walk-through with mock orders "hack చెయ్ దీన్ని hack చెయ్" | Binance founder hack "six billion dollar something" (crypto/money news) | "future లో చూసుకుంటే ప్రతి companyకి security అనేది చాలా చాలా important" (companies) | Astra 42 vs cyber 48.5; same goal as Mythos 5.2 | "42 points", "48.5 points" (benchmark unnamed) | "మొన్న recent గా చూసుకుంటే"; "ఇంకా testing లో" | didactic: "మీకు అర్థమై ఉంటది cyber security ఎంత important" |
| 7 Calling bots | bots; calling agents | self-question "ఏం చేస్తున్నాయి అంటే" + example + restatement "అంటే … human లాగానే" | cancelling a Grok plan, "for example Grok లో plan తీసుకున్నారు అనుకోండి" (daily life, 2nd person); a sales team replaced (business/jobs) | "sales people ని తీసేసి ఈ AI calling agents ని use చేస్తున్నారు" (business owners, sales jobs) | AI vs AI; AI vs human | none | "ఇయ్యగలుగుతుందంట" | changed his mind: "first నేనేం అనుకున్న అంటే ఇది work out కాదు … కానీ" |
| 8 Meta Muse Ember | token price in cents (token itself NOT defined) | unit conversion "10 cents అంటే ఎంత 0.10 dollars" | phone recharge, "recharge చేసుకున్నంత తక్కువ price" (Indian daily life, money) | "so that every one can use that" (everyone) | dollars → cents; "అన్నిటికంటే cheapest" | "10 cents", "50 cents", "million input/output tokens", "0.10 dollars" | "ఇస్తున్నారంట" | de-hype: "దీంట్లో పెద్ద matter లేదు" + prediction |
| 9 Claude finance / ChatGPT business | both products, by function | self-question "ఏం చేస్తది అంటే" ×2; "ఎలా work అయితది అంటే for example" (example first) | role-play of the AI adviser "నువ్వు ఈ ఖర్చు తగ్గించుకోవచ్చు" (personal money); a mobile-shop owner "మీరు mobiles అమ్ముతారు అనుకుందాం" (small business) | "ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి"; India access | Claude vs ChatGPT: "ఒకరు launch చేస్తే ఇంకొకరు launch చేస్తారు" | none | "తెలుస్తదంట", "ఉంటదంట" | mild tease: ChatGPT "ప్రతి చిన్న దాంట్లో కూడా దూరిపోతున్నారు" |
| 10 Omni/Robotics | Omni 1.2 (video gen); Robotics 2.5 | one-liners "speciality ఏంటి అంటే", "ఏం చేస్తది అంటే ఇది specially into robotics" | "cars parts fix చేయడానికి" (industry) | none stated | "ఇప్పటిదాకా ఇచ్చిన models లో ఇది తక్కువ tokens" | version numbers only | "చేస్తుందంట" | second-hand hype: "నిజంగా crazyగా work చేస్తుందంట" |
| 11 Hydrogen | agentic work flows (NOT defined) | purpose phrase "build చేయడానికి" | chemical element names (school science) | "ఇంకా efficient గా తయారవడానికి" | Argon → Carbon → Hydrogen | — | "release చేసినారు" | naming joke |
| Demo | browser game | definition by contrast (not on the Play Store, no install, not 100 GB) | Call of Duty, GTA 5, The Last of Us, PS5 (gaming); Indiranagar Bengaluru metro, autos, Padma Medicals (Indian local life); real-estate miniatures (business) | real-estate clients; the future of games | months/years vs eight days/eight hours/10 hours; browser vs a 100 GB install | "eight days లో eight hours లో 10 hours లో", "100 GB" | "బెంగళూరులో ఒక person తయారు చేసినారు", "developers build చేసిన" | "O God", "see the graphics guys"; hedge about glitches |
| Outro | — | — | fighting game, a Ramayana-characters game (gaming, mythology) | everyone designs their own games | — | "next year" | "this is my prediction" | prediction (see below) |

### P09 Context and backstory depth
- Context per item is **short: about 10 s on average.** Heaviest: News 2 (about 25 s: "finally after ఇన్ని గొడవలు", the 2T valuation, last week's crash) and News 4 (about 25 s: wife, US–China, Nvidia's growth). Zero context: News 7, 8, 10.
- **Before → now contrasts ×5:** Argon → Carbon `[05:10] "వీళ్ళు just last timeఏ Gemini Argon … ఇప్పుడు Gemini four Carbon"`; 2T → 1.4T `[04:04] "కానీ ఇప్పుడు ఆ valuation …"`; answers → agents `[03:40] "answers తీసుకునే దగ్గర నుంచి ఇప్పుడు AI ఏ …"`; game dev months → hours `[16:11] "ఇంతకుముందు ఒక game developer …"`; dollars → cents `[12:25] "dollars లో cost అయ్యేది … cents లోకి"`.
- Context markers: "finally" ×2 (00:52, 03:50), "last time" (05:10), "already" ×4, "recentగా/recent గా" ×3, "ఇంతకుముందు" ×2, "last few years నుంచి" (07:47), "మొన్న" (09:31).
- **Knowledge assumed, never explained:** IPO, valuation, leaderboard, benchmark, tokens, agentic workflows, GPU, drivers, SOP, GPT six Astra, Opus 5.5, Binance, Call of Duty, GTA 5. `[00:25] "మీ అందరికీ తెలిసిందే"` and `[07:10] "already మీకు తెలుసు"` say outright that he assumes the viewer follows the news.

### P10 Definition style
- **Devices used (count over the episode):**
  - self-question + అంటే answer ("X ఏం చేస్తది అంటే …", "speciality ఏంటి అంటే …"): 9 definitional uses (01:53, 02:29, 09:11, 10:49, 13:20, 13:28, 14:03/14:05, 15:03, 15:11)
  - restatement "అంటే …" (i.e.): 18 uses, e.g. `[04:17] "అంటే ఒక్క share కి 70 75 dollars."`, `[11:39] "మీ sales people లాగానే అంటే human లాగానే"`
  - one-liner tag: `[09:01] "ఇది GPT six Astra కి extended version అన్నమాట."`, `[04:39] "Anthropic అనేది AI labఏ కదా"`
  - "X అంటే ఏంటి / ఎంత": 2 (`[12:01] "calling agent అంటే ఏంటి"` (deferred to a future video), `[12:40] "10 cents అంటే ఎంత 0.10 dollars"`)
  - example first: `[14:05] "ChatGPT businesses ఎలా work అయితది అంటే for example మీకు ఒక business ఉంది అనుకుందాం"`
  - definition by contrast: `[18:14] "website లో నడుస్తున్న game ఇది ఎక్కడ Play store లో లేదు …"`
  - **"simple గా చెప్పాలి అంటే" = 0 in this episode** (stats.md: ×16 across 5 other episodes). Its stand-in here is **"so basic గా" ×7**.
- Definitions are **functional** (what it does) rather than conceptual (what it is). Typical length is 15–35 words. The longest is the defenders/red-team explanation (09:48–10:06, about 60 words, three "అంటే"/"అన్నమాట" steps and a mock order "hack చెయ్").
- **Defined vs not:** 13 terms explained (see Glossary); about 10 jargon terms left undefined (see P09). He defines *products*, not *concepts*.

### P11 Examples and analogies (all, with domain)
| Time | Example / analogy | Domain | Specific or generic | 2nd person? |
|---|---|---|---|---|
| 00:08 | "ఒక sci-fi movie లా అనిపించింది" | cinema / pop culture | generic | no |
| 03:13 | "ఒక OS build చేయాలంటే ఎంతమంది కష్టపడాలి, ఎన్ని months పడతది" | work effort / tech jobs | generic | inclusive "మనందరికీ తెలుసు కదా" |
| 04:20 | Nvidia share at "170 180 dollars" as a yardstick | money / stock market | named | no |
| 06:21 | "అసలు ఇది running raceఆ" | sport metaphor | generic | no |
| 07:14 | "China కి US కి ఎలాంటి war … race లో ఎవరు ముందు ఉండాలి" | geopolitics | named | "మీకు తెలుసు" |
| 09:31 | Binance founder account hacked, "six billion dollar something" | crypto / money news | named | no |
| 09:58 | "కావాలనే passwords చెప్పి … hack చెయ్ దీన్ని hack చెయ్" | hacking / mock dialogue | generic | no |
| 10:54 | "Grok లో plan తీసుకున్నారు అనుకోండి … cancel" | daily life / subscriptions | named | **yes** ("అనుకోండి") |
| 11:17 | "ఇక్కడ AI call చేస్తుంది అక్కడ AI call ని lift చేస్తుంది" | customer care / daily life | generic | no |
| 11:28 | "sales people ని తీసేసి ఈ AI calling agents" | jobs / business | generic | "మీ sales people" |
| 12:55 | "recharge చేసుకున్నంత తక్కువ price" | money / Indian daily life (mobile recharge) | generic, very local | inclusive "మనం" |
| 13:31–13:55 | spending, credit card limits, auto-pay cuts; the AI speaks to you as "నువ్వు" | personal money | generic | **yes** (role-play) |
| 14:06 | "మీకు ఒక business ఉంది అనుకుందాం … మీరు mobiles అమ్ముతారు" | small business / local shop | generic | **yes** |
| 15:19 | "cars parts fix చేయడానికి" | industry / robotics | generic | no |
| 15:45 | Argon, Carbon, Hydrogen = "element names" | school chemistry (student register) | named | no |
| 16:11 | "game developer … months … సంవత్సరాలు సంవత్సరాలు" | jobs / gaming industry | generic | no |
| 16:34 | Call of Duty | gaming / pop culture | named | "ఎంత మాండీ [ASR?] ఆడుంటారో" |
| 17:13 | Indiranagar Bengaluru, metro, autos, "పద్మా Medicals" | Indian local life | named, very specific | no |
| 17:36 | real-estate miniatures for clients | business / money | generic | no |
| 17:58 | GTA 5, The Last of Us, PS5 | gaming / pop culture | named | first person "గుర్తువస్తుంది నాకు" |
| 18:17 | Play Store, install, 100 GB storage | daily tech life | named | inclusive "మనం ఎక్కించుకోలేదు" |
| 18:33 | "నాకు ఒక fighting game కావాలి" | gaming | generic | first person |
| 18:35 | "రామాయణ లో నుంచి కొన్ని characters తీసుకొని ఒక game" | **mythology** | named | first person |
- **Domain tally (23 examples, one domain each):** money/business 6 · daily life 4 (subscription, customer care, hacking mock-up, Play Store) · jobs/work effort 3 · gaming 3 · cinema 1 · sport 1 · geopolitics 1 · industry 1 · school science 1 · Indian local place 1 · mythology 1.
- **Student/exam/college examples: 0. Telugu cinema: 0. Cricket: 0. Hyderabad: 0.** The imagined viewer in this episode is a **consumer or small-business owner** ("మీకు ఒక business ఉంది అనుకుందాం"), not a student. This contradicts the provisional "student-first" guess for this episode.

### P12 Impact framing ("so what?")
- Lines: `[03:35] "… మనం ఏం అర్థం చేసుకోవాలి big pictureలో అంటే …"`, `[04:41] "అది మనకు అయితే ఒక clarity వచ్చేస్తది అన్నమాట"`, `[06:32] "… అని అర్థమవుతుంది clear గా"`, `[09:20] "ఇప్పుడు మీరు future లో చూసుకుంటే ప్రతి companyకి security అనేది చాలా చాలా important"`, `[10:23] "so మీకు అర్థమై ఉంటది cyber security ఎంత important"`, `[12:51] "so that every one can use that"`, `[14:47] "ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి"`, `[17:36] "real estate వాళ్ళకి చాలా బాగా help అయితది"`.
- **Who is affected:** everyone/"మనం" (Fable, Meta, outro) · companies (Gemini, cyber) · investors/public (IPO) · business owners and sales staff (bots, ChatGPT business) · bank-account owners in the US, India later (Claude finance) · real-estate firms and gamers (demo).
- **India angle ×4:** Claude finance "present ఇది Indiaలో లేదు … next Indiaకి కూడా వస్తుంది" (13:23), "Indiaలో access ఎప్పుడు వస్తదో" (14:50), India stock inflow (00:47, hook only), Indiranagar Bengaluru (17:13).
- **Practical action:** none of the "try it free" kind. Actions offered are *meta*: watch my other video (05:05), demand a tutorial in the comments (12:09), I'll update you when India gets access (14:52).

### P13 Comparisons
- About 14 explicit comparisons: Fable vs GPT six Astra (01:57); OS months vs eight days (03:17); Anthropic vs Nvidia share price (04:20); 2T vs 1.4T (04:06); Carbon vs Argon (05:10, 06:03); leaderboard ranking (05:38–05:50); GPT six Astra 42 vs cyber 48.5 (10:06); GPT cyber vs Mythos (10:19); Grok bots vs ChatGPT bots (10:45); AI vs human caller (11:50); dollars vs cents (12:25); Claude finance vs ChatGPT business as a race (13:11); game studio months vs eight hours (16:11); Salt Line vs Call of Duty (16:34); Tide Right vs GTA 5/The Last of Us (17:54); browser vs 100 GB install (18:17).
- **Picking winners:** rare. He reports the leaderboard order without endorsing it, borrows the "no big deal" verdict on Carbon from "talk", and calls GPT cyber better only by its score. The one clear verdict is a playful jab at ChatGPT ("దూరిపోతున్నారు", 14:42).
- **India vs world:** none, apart from availability (US now, India later).

### P14 Numbers and data handling
- **Script:** English numerals or English number words ("eight days", "two weeks", "November ninth", "GPT six", "Gemini four"). Western scale for global money (million/billion/trillion); **Indian scale only for Indian money** ("23,000 crores", 00:48). **No dollar→rupee conversion anywhere.**
- **Restating for comprehension:** `[04:17] "70 to 75 dollars per share. అంటే ఒక్క share కి 70 75 dollars."`; `[12:40] "10 cents అంటే ఎంత 0.10 dollars."`
- **Approximation and hedging:** `[04:22] "almost around నాకు తెలిసి 170 180 dollars"`; `[09:36] "six billion dollar something"`; `[01:37] "just five days back"` (Nov 9 → 13 is 4); `[16:22] "eight days లో eight hours లో 10 hours లో"` (a range that slides on purpose).
- **Dramatising by repetition:** "1000 (AI) agents" ×4 (00:10, 02:52, 02:54, 03:00); "eight days" ×6; "OS build చేసింది OS build చేసింది" (03:04).
- **Slang with numbers:** `[08:32] "five trillion dollar కొట్టిన company"` (a company that "hit" $5T).
- Benchmark points are given bare ("42 points", "48.5 points") with no benchmark name. Versions are spoken as written ("Fable 5.2", "Omni 1.2", "robotics 2.5", "Opus 5.5").

### P15 Source and credibility signals
- **Hearsay clitic -అంట ×11** (00:06 చేసిందంట … 15:28 చేస్తుందంట): his default marker for "reportedly". It appears even in the hook.
- **Rumour markers:** "talk" ×4 ("public talk అయితే వచ్చింది" 04:02, "బయట వచ్చిన talk ఏంటి అంటే" 05:57, "ఒక talk అయితే వచ్చిందన్నమాట" 06:06, "talks అయితే వస్తున్నాయి" 07:42); "reports ప్రకారం" (07:03); "చెప్తున్నారు" ×2 (07:04, 07:10); "ఇంకా reports లో ఉందన్నమాట. ఇంకా అది బయటికి రాలేదు" (08:03).
- **Confirmed markers:** "fake గా వచ్చిందంటే కాదు. అతనే ఒప్పుకున్నాడు" (07:25); "so it's proven thing" (07:34); "announce చేసేసినారు … ఒక blog release చేసినారు" (08:41).
- **Social proof:** "Twitterలో, Instagramలో ఎక్కడ చూసినా viral" (00:57); "Twitter లో ఎంతమంది … build చేస్తున్నారు" (03:24).
- **First-hand claims:** "నేను కూడా కొన్ని build చేసిన" (03:30), never shown; "first నేనేం అనుకున్న అంటే … కానీ" (11:43) (he changed his mind after the evidence).
- **Honest limits ×4:** "నాకు తెలియదు కానీ" (03:00), "నాకు అర్థమైతే లేదు" (06:23), "నాకు తెలిసి" ×2 (04:22, 04:30).
- **CEO named:** Jensen Huang ×9 (the bigram count in stats.md). No other executives are named.
- He separates rumour from confirmed most carefully in the scandal story (News 4: rumour → confirmed → still unconfirmed, in that order).

### P16 Opinion, verdict and prediction
- **Opinion present in 10/11 news segments** (all except News 4). Opinion lead-ins: "నేను ఏం చెప్పాలి అనుకుంటున్నా అంటే" (06:10), "నేనేం చెప్దాం అనుకుంటున్నా అంటే" ×2 (11:23, 12:52), "first నేనేం అనుకున్న అంటే" (11:43), "నేను ఏమనుకున్నాను అంటే" (17:33), "నేనేమనుకుంటున్నా అంటే" (18:27), "so ఇది ఎందుకు నేను చెప్తున్నా" (14:38). Seven flagged opinions; stats.md shows `ఏం చెప్పాలి అనుకుంటున్నా అంటే` in 3 episodes.
- **Verdict strength:** mostly mild. Strong only on awe (Fable, demo). He **deliberately deflates** twice: `[12:14] "దీంట్లో పెద్ద matter లేదు ఎక్కువ మాట్లాడుకోవడానికి"`, `[05:57] "దీంట్లో అంత matter ఏం లేదు"` (attributed to talk).

#### P16b — Prediction style (the episode ends on one)
**Inventory of every forward-looking line:**
| Time | Line (verbatim) | Certainty | Hedge device |
|---|---|---|---|
| 04:26 | "ఒకవేళ వీళ్ళు అనుకున్న valuation 1.4 trillion dollar గనక hit అయితే నాకు తెలిసి this is one of the biggest IPOs ever" | medium | conditional ఒకవేళ … గనక … అయితే + "నాకు తెలిసి" |
| 06:29 | "ఒక company disrupt అయిపోవడానికి ఇప్పుడు weeks days లో అయిపోతుంది అని అర్థమవుతుంది clear గా" | high | none ("clear గా") |
| 08:38 | "మరి రేపటి నుంచి ఏం జరగబోతుందో ఇంకా ఎవరికీ తెలియదు" | refused | "nobody knows" |
| 09:20 | "ఇప్పుడు మీరు future లో చూసుకుంటే ప్రతి companyకి security అనేది చాలా చాలా important" | high | none; repeated 10:15 |
| 12:27 | "may be future లో దాన్ని ఇంకా తగ్గించొచ్చు లేకుంటే ఆ token size ని కూడా పెంచొచ్చు" | low | "may be" + modal -ఒచ్చు + two alternatives |
| 12:44 | "ప్రతి ఒక్క company ఆ model price ని … తగ్గిస్తూ వస్తది. అలా అయితేనే వాళ్ళు race లో ఉంటారు." | high | causal logic, habitual -తది |
| 12:52 | "last videoలో ఒకసారి చెప్పిన అంటే future లో మనం recharge చేసుకున్నంత తక్కువ price లో AI models ని use చేయాల్సి వస్తదని" | high | **cites his own earlier prediction** |
| 13:26 | "next Indiaకి కూడా వస్తుంది." | high | none |
| 14:50 | "Indiaలో access ఎప్పుడు వస్తదో లేదు" | uncertain timing | "ఎప్పుడు … లేదు" |
| 17:42 | "… clients కి చూపియడం గాని చేయొచ్చు అని నాకైతే అర్థమైంది" | medium | "నాకైతే", modal -ఒచ్చు |
| 18:12 | "maybe starting కాబట్టి ఇంకా కొన్ని కొన్ని glitches ఉంటాయి" | medium | "maybe" (implies it will improve) |
| 18:25–18:48 | closing prediction (below) | mixed | see below |

**The closing prediction, beat by beat (18:25–18:48, 23 s, about 70 words):**
1. Frame as a self-question `[18:25] "so future of games ఎలా ఉండబోతుంది అంటే"` (so how will the future of games be?)
2. Ownership flag in English `[18:27] "నేనేమనుకుంటున్నా అంటే this is my prediction"`
3. Horizon + hedge `[18:28] "may be for the next year."`
4. Claim, general `[18:30] "ఎవరికి ఎలాంటి games కావాలో వాళ్ళ games ని design చేసుకుంటారు అన్నమాట."` (people will design whatever games they want)
5. Personal example with a cultural anchor `[18:32] "for example నాకు ఒక fighting game కావాలి లేకుంటే నాకు రామాయణ లో నుంచి కొన్ని characters తీసుకొని ఒక game కావాలి. నా సొంతంగా నేను game తయారు చేసుకొని ఆడుకుంటా."`
6. Restated with certainty `[18:40] "so future అయితే ఇలానే ఉండబోతుంది."` (the future WILL be like this)
7. Restated softly `[18:41] "ఎవరికి ఏ game కావాలో వాళ్ళు తయారు చేసి ఆడుకుంటారు అనుకుంటున్నా."` (I think)
8. Accountability clause `[18:43] "నా prediction right అయితదో wrong అయితదో may be తర్వాత చూద్దాం"` (whether I'm right or wrong, we'll see later)
9. Ownership close `[18:46] "but this is my thing"` → straight into the sign-off.

**What his prediction style is:**
- **Evidence, then extrapolation:** the prediction comes right after 2.5 minutes of on-screen proof (five browser games, "eight hours లో 10 hours లో"). He never predicts cold.
- **Claim said three times in 13 s** (18:30, 18:40, 18:41): repetition stands in for argument.
- **Certainty swings inside one breath:** certain future "ఉండబోతుంది" and fact-marker "అన్నమాట" sit next to "may be" ×2 and "అనుకుంటున్నా" ×2. The hedges frame the claim; the core claim is stated as fact.
- **English for commitment, Telugu for content:** "this is my prediction", "this is my thing", "may be for the next year" are English; the scenario is Telugu.
- **Personal and consumer-scale, with a short horizon:** "next year", "నాకు … కావాలి", a Ramayana game. No market numbers, no industry-scale claims.
- **Optimistic, empowering, risk-free:** he compared studios' "months … సంవత్సరాలు సంవత్సరాలు" to AI's hours (16:11) but never says what happens to game developers' jobs. Downsides are left out.
- **Accountability habit:** "right అయితదో wrong అయితదో … తర్వాత చూద్దాం" here, and at 12:52 he *cites his own earlier prediction* ("last videoలో ఒకసారి చెప్పిన"). He keeps a running prediction track record across episodes.
- **Selective:** he predicts about technology and prices; he **refuses** to predict about people or scandal ("రేపటి నుంచి ఏం జరగబోతుందో ఇంకా ఎవరికీ తెలియదు", 08:38).
- **No viewer hand-off at the end:** unlike 13:00 ("మీరేమనుకుంటున్నారో comments లో చెప్పండి"), the closing prediction does not ask for comments. It ends on "this is my thing".

---

## C. Language

### P17 Code-mix
Token classes: Te = Telugu-script word, En = Latin-script word, Hy = hybrid (English root + Telugu clitic, e.g. `basicగా`), numerals counted apart.
| Sample | Te | En | Hy | Num | English share (En+Hy) | Notes |
|---|---|---|---|---|---|---|
| 1 — Hook 00:00–01:00 | 71 | 80 | 11 | 8 | **56%** | headline nouns: Anthropic, Gemini Carbon, Nvidia CEO Jensen Huang, operating system, stock market, Firefox, bugs |
| 2 — News 3 05:05–06:06 | 94 | 86 | 1 | 4 | **48%** | ranking words: first, second, third, fourth, place, position, top, leader board |
| 3 — News 9 13:02–14:02 | 130 | 74 | 2 | 0 | **37%** | explanation run: Telugu grammar + money nouns (bank account, credit card limits, auto pay, spend) |
| Whole episode | 1871 | 1369 | 47 | 81 | **43%** (stats.md Latin share 42%) | |
- **Rule seen:** English share **drops from hook to explanation**: 56% → 48% → 37%. Headlines are noun-heavy (English); explanations are verb- and particle-heavy (Telugu).
- **Always English:** proper nouns; tech nouns (agents, operating system, bugs, tokens, model, leader board, bench marks, bank account, data); verb stems carried by a Telugu light verb (`launch చేసినారు` ×13, build, deploy, compare, connect, link, cancel, replace, decide అయితది, perform, release, hack, test, train అయితది, integrate, design, shoot); evaluative adjectives (crazy, cheapest, premium, particular, specialized, informative, efficient, proper, clear, fast, cheaper); ordinals and quantities; discourse connectors (**so** ×75, **and** ×22, **but** ×11, just ×7, yeah ×6, I mean ×3, finally ×2, already ×4); fixed English chunks.
- **Hybrids ×47:** English root + Telugu clitic: case (`AIకి`, `IPOకి`, `Indiaలో`, `Twitterలో`, `videoని`), adverbial గా (`basicగా`, `recentగా`, `crazyగా`, `interestingగా`), emphatic ఏ (`OSఏ`, `systemఏ`, `botఏ`, `labఏ`, `timeఏ`), question ఆ (`raceఆ`), plural లు (`shockలు`, `testలు`).
- **Always Telugu:** verb inflection, case markers, pronouns, deictics (ఈ, ఆ, ఇది, ఇక్కడ), quantifiers (ప్రతి, మొత్తం, కొన్ని, చాలా), question words, discourse particles (అన్నమాట, అంటే, కదా, అసలు, అయితే, కూడా, ఇంకా), Telugu intensifiers (నిజంగా, ఆశ్చర్యంగా), negation (లేదు, కాదు), and core verbs (వచ్చింది, తయారు చేసింది, పడిపోయింది, ఆడుకుంటా).
- **Doublets (the same idea in both languages, side by side):** `[13:31] "మనం ఎక్కడ spend చేస్తున్నాం, ఎక్కడ ఖర్చు పెడుతున్నాం"`; "build చేసింది" / "తయారు చేసింది" used interchangeably (03:04–03:13; తయారు చేస- ×18, build ×20); "ఈ week" (00:00) / "ఈ వారం" (01:03).
- **Full English sentences/chunks (about 16):** "welcome to AI news week five." (00:00) · "one of the worst days stock market" (00:43) · "let's go." (01:05) · "so please do subscribe." (01:18) · "this is one of the biggest IPOs ever" (04:32) · "but at the same time" (06:56) · "so it's proven thing." (07:34) · "thank you." (10:41) · "so that every one can use that." (12:51) · "similar types of games" (16:19) · "let's see" (17:48) · "O God" (18:07) · "see the graphics guys" (18:08) · "this is my prediction may be for the next year." (18:27) · "but this is my thing" (18:46) · "and thank you so much for watching signing of tech Boy Deepak." (18:48). English full sentences cluster at **openings, CTAs, reactions and the close**, not in explanations.

### P18 Phrases and verbal tics (with counts)
| Phrase | Count | Per min | First | Note |
|---|---|---|---|---|
| so (connector) | 75 | 4.0 | 01:18 | 0 in the hook; sentence-initial in the body |
| అంటే (standalone) | 69 | 3.7 | 01:21 | 43 self-Q/A, 18 restatement, 6 conditional, 2 "X అంటే ఏంటి/ఎంత" |
| -ంటే fused forms | 28 | — | 00:34 | చూసుకుంటే ×6, లేకుంటే ×6, ఏంటంటే ×2 … |
| అన్నమాట (all forms) | 54 | 2.9 | 01:32 | 41 standalone + 13 fused (చేసినారన్నమాట …); 40 sentence-final; **0 in the hook** |
| "అన్నమాట. so" | 11 | — | — | stats.md: `అన్నమాట so` in 7/7 episodes |
| అసలు (emphatic "really/at all") | 20 | 1.1 | 00:02 | his real "actually" |
| ఇంకా | 21 | — | — | |
| కూడా | 33 | — | — | |
| కదా | 9 | 0.5 | 01:28 | 4 of them in "ఇందాక చెప్పిన కదా" |
| so basic గా | 7 | 0.4 | 02:00 | always after "so"; replaces "simple గా చెప్పాలి అంటే" (0) |
| general గా | 6 | — | 03:13 | |
| వచ్చేసి (copula) | 14 | 0.7 | 01:28 | "X వచ్చేసి Y" |
| launch చేసినారు (+ fused) | 13 | — | 00:19 | stats.md: `launch చేసినారు` ×36 in 6 eps |
| <Company> వాళ్ళు | 26 | — | — | companies spoken of as people: Google ×5, Anthropic ×5, Claude ×4 … |
| ఇందాక చెప్పిన కదా | 4 | — | 01:28 | one instance ends in the Gurmukhi letter ਕ (13:04 "ఇందాਕ"), so n-gram tools count 3 |
| ఏంటి అంటే | 7 | — | 02:29 | |
| ఏం చేస్తది అంటే | 4 | — | 09:11 | stats.md: ×21 in 5 eps |
| twist ఏంటి అంటే | 2 | — | 05:31 | reveal device |
| అని ఒకటి / అనే ఒక | 9 | — | 00:38 | naming device: "Muse Ember అనే ఒక model" |
| actually · literally | 0 · 0 | — | — | |
| I mean | 3 | — | 02:46 | self-repair |

### P19 Address
| Form | Count | Per min | Notes |
|---|---|---|---|
| మీరు / మీ / మీకు / మీరే / మీరేమనుకుంటున్నారో | 13 / 11 / 8 / 1 / 1 = **34** | 1.8 | polite plural throughout |
| మనం / మన / మనకి / మనకు / మనందరికీ / మనకైతే | 13 / 7 / 3 / 2 / 1 / 1 = **27** | 1.4 | inclusive "we"; also "మన page", "మన video" (the channel as a shared thing) |
| మా / మాకు / మమ్మల్ని (team) | 4 | — | "మా team", "మా video", "support మాకు చాలా అవసరం", "మమ్మల్ని motivate" (excluding Anthropic's "మా దాంట్లో" at 08:47) |
| నేను / నాకు / నా / నేనేం / నాకైతే / నేనేమనుకుంటున్నా | 11 / 11 / 3 / 3 / 1 / 1 = **30** | 1.6 | minus Jensen's quoted apology (07:30–07:34, 3) and a viewer voice (10:30, 1) = 26 his own |
| నువ్వు / -ావ్ | 3 | — | **only** when voicing the Claude-finance AI (13:48–13:54) |
| guys | 2 | 0.1 | 08:20 "so guys", 18:08 "see the graphics guys" |
| friends · bro · anna | 0 · 0 · 0 | — | |
| Imperatives to the viewer (-ండి) | 10 | 0.5 | చూడండి ×5, ఆలోచించండి, వేసుకోండి, అనుకోండి, చెప్పండి, demand చేయండి |
- **Viewer voicing:** `[10:28] "మీకు మా video నిజంగా informative అనిపించి ప్రతి week నాకు help అవుతుంది అనిపిస్తే"`: he speaks the viewer's own thought in the first person.
- Second-person share of sentences (hand estimate on two samples): 1 of 24 sentences in News 3, 2 of 12 in News 7, about 10% overall.
- **Big-brother moves:** an offer to teach (`[11:56] "… మీకు ఏమైనా special video కావాలి అంటే నేను కచ్చితంగా … detail video చేస్తా"`), a promise to follow up (14:52), didactic checks (`[10:23] "so మీకు అర్థమై ఉంటది …"`), and "ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి" (14:49). **No career, exam or job advice to students in this episode.**

### P20 Questions
- **"?" in the captions:** 3 (00:18 "ఎంతో తెలుసా?", 00:47 "ఏం జరిగిందో తెలుసా?", 01:05 "మొదలుపెడదామా?"), all in the hook/intro.
- **Self-posed question + అంటే answer:** **46** (43 standalone అంటే + 3 fused: ఏంటంటే ×2, తయారు చేస్తుందంటే ×1) = **2.4 per minute**. This is the episode's main explanatory engine. Openers: ఏంటి అంటే ×7 · ఏం చేస్తది అంటే ×4 · ఏం + other verb (చేసింది/చేస్తారు/చేస్తున్నాయి/చేస్తున్నారు/చేస్తాయి/అర్థం చేసుకోవాలి) అంటే ×6 · ఏం జరిగింది/జరుగుతుంది అంటే ×2 · ఎంత/ఎంతమంది/ఎంతకు … అంటే ×7 · ఎవరికి/ఎవరికైతే/ఎవరు … అంటే ×3 · ఎలా/ఎట్లా … అంటే ×3 · ఏముంది/ఏమేమి/ఏమంటున్నారు/ఏమైపోయింది/ఏమైపోతది … అంటే ×5 · "నేను(నేనేం) … అనుకుంటున్నా/అనుకున్న/ఏమనుకున్నాను అంటే" ×6 (= 43) · fused ఏంటంటే ×2 + తయారు చేస్తుందంటే ×1 (= 46).
- ఎందుకు ×2 (04:57 embedded, 14:38 "ఇది ఎందుకు నేను చెప్తున్నా"); ఎలా ×4 + ఎలాంటి ×3; ఎట్లా ×5.
- **Direct questions/prompts to the viewer: 7** (0.37/min): "valuation ఎంతో తెలుసా?" (00:16), "ఏం జరిగిందో తెలుసా?" (00:47), "ఇక మొదలుపెడదామా?" (01:03), "ఒక్కసారి మీరే ఆలోచించండి situation ఎలా ఉందో" (06:12), "అసలు ఇది running raceఆ" (06:21), "… special video కావాలి అంటే … comments లో demand చేయండి" (11:56), "అసలు దీని గురించి మీరేమనుకుంటున్నారో comments లో చెప్పండి" (13:00).
- **Tag questions "కదా":** 9 (0.5/min).
- **Total question-like moves:** 46 + 7 + 9 = 62 → **3.3 per minute**.
- **Types:** curiosity gap ("…తెలుసా?") · explanatory self-Q ("ఏం చేస్తది అంటే") · twist reveal ("twist ఏంటి అంటే" ×2) · reflective ("మీరే ఆలోచించండి") · disbelief ("running raceఆ") · opinion prompt ("మీరేమనుకుంటున్నారో") · demand prompt ("comments లో demand చేయండి").
- **Comment prompts sit mid-body (12:07, 13:00),** right after his two opinion-heavy items (calling agents, prices). There are none in the outro.

### P21 Rhythm
- **Words per sentence** (hand-segmented): News 3 (05:07–06:34) n=24, **mean 11.1, median 10**, range 4–23 · News 7 (10:43–11:23) n=12, **mean 10.7, median 9.5**, range 3–24 · Outro (18:25–18:54) n=8, **mean 11.9, median 11**, range 5–19. Typical sentence: about 10–12 words, with one 20+ word run-on per minute strung together by "అంటే".
- **Fragments:** "అసలు ఇది running raceఆ" (06:21) · "O God" (18:07) · "see the graphics guys" (18:08) · "let's see" (17:48) · "so it's proven thing." (07:34) · "but" alone after a 4 s pause (07:46).
- **Repetition for emphasis ×15:** "crazy crazy" (00:02) · "shockలు మీద shockలు" (00:31) · "ఎంత ఎంత storage" (02:56) · "OS build చేసింది OS build చేసింది" (03:04) · "different different" ×2 (03:26, 11:28) · "ఎవరు ముందు ఉండాలి, ఎవరు ముందు ఉండాలి" (07:16) · "పెద్ద పెద్ద" ×3 (09:29, 17:37, 18:19) · "చాలా చాలా important" (09:24) · "AI కి AI కి communication" (11:20) · "సంవత్సరాలు సంవత్సరాలు" (16:18) · "చిన్న చిన్న autos" (17:26) · "కొన్ని కొన్ని glitches" (18:14).
- **Lists of three (or more):** "games తయారు చేస్తున్నారు, softwares build చేస్తున్నారు, OS ఏ build చేస్తుంది" (01:44) · "drivers install చేసింది, file storage తయారు చేసింది, Windows ఇంకా login screen" (03:07) · Fable > Opus > GPT six (05:38) · Argon, Carbon, Hydrogen (15:45) · "eight days లో eight hours లో 10 hours లో" (16:22) · "ఎట్లా build … ఎట్లా use … ఎట్లా help" (12:01) · anaphora "ఎక్కడ …" ×6 (13:31–13:41).
- **Sentence-final particles:** అన్నమాట. ×40 · కదా ×9 · -అంట ×11 · emphatic -ఏ on English nouns.
- **Self-repair and restarts (unscripted feel):** "next days కే next few days కే" (05:20) · "generalగా గా అంటే" (03:59) · "just అంటే fourth position" (06:26) · "ChatGPT business the అంటే ఈ ChatGPT వాళ్ళు" (14:39) · "salt line అని ఒక salt line అని ఒక gate అన్నమాట game అన్నమాట" (16:26) · "వేరే వాళ్ళు cut చేసిన వేరే వాళ్ళు cut చేసుకున్నారు" (13:53) · "I mean" ×3. He talks; he does not read a polished script.

### P22 Register and dialect
| Marker | Count | Standard counterpart | Count | Example |
|---|---|---|---|---|
| 3pl past -ినారు (చేసినారు ×22, ఇచ్చినారు, పెట్టినారు, కొట్టేసినారు, తీసుకొచ్చినారు, చేసేసినారు) + fused -ినారన్నమాట ×4 | **32** | -ారు/-శారు | 1 (`చేశారు` 02:10) | `[00:19] "Gemini Carbon launch చేసినారు"` |
| neuter pl past -ినాయి | 5 | -ాయి past | 0 | `[00:04] "వచ్చినాయి"` |
| 3sg masc past -ిండు / -ినాడు | 1 / 1 | -ాడు | — | `[08:27] "resign చేసిండు"`, `[17:18] "3D building చేసినాడు"` |
| habitual/future -తది/-టది (అయితది ×6, చేస్తది ×5, ఉంటది ×4, అయితదో ×2, వస్తది, ఇస్తది, తెలుస్తదంట, ఉంటదంట, చదువుతదంట, తీసుకుంటది, పడతది, ఏమైపోతది, వచ్చేస్తది, వస్తదని, వస్తదో) | **28** | -తుంది | 39 (mostly present-progressive sense) | `[13:47] "answers ఇస్తది"` |
| 1sg past clipped -ిన / progressive -ున్న | **16** (+1 in Jensen's quoted apology) | -ాను | 1 (`ఏమనుకున్నాను` 17:33) | `[03:30] "నేను కూడా కొన్ని build చేసిన"`, `[08:24] "edit లేకుండా పెడుతున్న"` |
| 1pl past -ినం | 1 | -ాం | 0 | `[03:49] "వచ్చేసినం"` |
| ఇయ్య- for ఇవ్వ- | 2 | ఇవ్వ- | 2 | `[02:13] "access ఇయ్యలేదన్నమాట"` |
| ఎట్లా | 5 | ఎలా | 4 (+ఎలాంటి 3) | `[11:48] "ఇది ఎట్లా తయారైంది అంటే"` |
| -తోని (with) | 5 | -తో | 6 | `[06:49] "ఆమెతోని"` |
| -నాక (after doing) | 3 | -ాక/-న తర్వాత | — | `[08:22] "edit అయిపోయినాక"`, `[14:16] "ఇచ్చేసినాక"` |
| Lexical/colloquial: ముందలికి (04:43), పైసలు (13:51), దాకా ×2, ఎక్కడనో ×2, చూపియడం (17:42), ఎక్కించుకోలేదు (18:19), గుర్తువస్తుంది (18:01), వాడతున్నారు (15:45) | 11 | | | |
| Slang verbs: కొట్టేసినారు "stole" (09:36), కొట్టిన "hit" (08:34), దింపింది "pulled off" (16:37), దూరిపోతున్నారు "poking in" (14:42), హల్చల్ "commotion" (01:41) | 5 | | | |
| Hearsay -అంట | 11 | — | | `[00:06] "తయారు చేసిందంట"` |
- **Register:** colloquial spoken Telugu with Telangana/Rayalaseema-type verb morphology (-ినారు, -ిండు, -తది, -నాక, clipped 1sg -ిన). This fits a Hyderabad speaker. Bookish forms are almost absent (one "చేశారు").
- **Respect level:** మీరు (polite plural) for the viewer 100% of the time. నువ్వు only in role-play. No "రా", no "mama/bro".

---

## D. Emotion and pace

### P23 Arc (one emotion per section, in order)
00:00 HOOK lead **awe** → 00:16 montage **shock/excitement** → 01:01 INTRO **excitement** → 01:09 CTA **warm plea** → 01:26 Fable/Mythos **awe** → 03:49 IPO **curiosity + caution** → 05:07 Gemini Carbon **bemused disbelief → urgency** → 06:34 Nvidia scandal **shock + concern** (the darkest point) → 08:20 insert **shock/urgency** (peak of shock: "చాలా shocking news అందరికీ") → 08:57 GPT cyber **concern → reassurance** → 10:27 mid-CTA **apologetic warmth** → 10:43 calling bots **amused wonder → opportunity** → 12:10 Meta **calm/matter-of-fact → optimism** → 13:02 Claude finance/ChatGPT business **practical curiosity** → 14:54 Omni/Robotics **brisk mild awe** → 15:30 Hydrogen **humour** → 15:59 DEMO **awe/delight** (peak of awe: "O God see the graphics guys") → 18:25 OUTRO **hopeful wonder**.
- **Shape:** awe at the open → money and race tension → **dark middle** (scandal + hackers, 06:34–10:27) → lighter, practical, playful → **bright awe peak at the end** → optimistic close. It ends in hope, not alarm.

### P24 Category → emotion
| News category | Emotion used | Evidence |
|---|---|---|
| Frontier model launch with a capability leap | awe, astonishment | `[02:52] "అసలు వినడానికే నాకు ఆశ్చర్యంగా ఉంది"` |
| Model launch / leaderboard churn | bemused disbelief, urgency | `[06:21] "అసలు ఇది running raceఆ"` |
| Incremental or quick model launch | neutral, brisk; borrowed hype | `[15:26] "నిజంగా crazyగా work చేస్తుందంట"` |
| Money / IPO / markets | curiosity + caution | `[04:30] "… గనక hit అయితే నాకు తెలిసి this is one of the biggest IPOs ever"` |
| Scandal / leadership / geopolitics | shock + concern, carefully sourced, no opinion | `[07:25] "fake గా వచ్చిందంటే కాదు. అతనే ఒప్పుకున్నాడు"` |
| Cyber security | concern → reassurance (defenders) | `[09:26] "ఈ AI వల్ల hackers కూడా పెరుగుతున్నారు"` |
| Agents replacing jobs (sales, call centres) | amused wonder → business opportunity (**no fear**) | `[11:28] "sales people ని తీసేసి ఈ AI calling agents ని use చేస్తున్నారు"` |
| Pricing | matter-of-fact → optimism | `[12:14] "దీంట్లో పెద్ద matter లేదు"` → `[12:55] "recharge చేసుకున్నంత తక్కువ price"` |
| Consumer/business product | practical usefulness; mild teasing of Big Tech | `[14:41] "ప్రతి చిన్న దాంట్లో కూడా దూరిపోతున్నారు"` |
| Product naming | humour | `[15:43] "Google వాళ్ళు అన్ని element names వాడతున్నారు"` |
| Demo / creative output | awe, delight | `[18:07] "O God"` |
| Future prediction | hopeful, empowering | `[18:40] "so future అయితే ఇలానే ఉండబోతుంది"` |

### P25 Hype words
- **Lexicon counts:** crazy ×8 · shock/shocking ×5 · నిజంగా ×6 · biggest ×4 · cheapest ×2 · interesting ×2 · worst ×1 · ఆశ్చర్యంగా ×1 · హల్చల్ ×1 · viral ×1 · sci-fi ×1 · O God ×1 · చాలా చాలా ×1 = **34 → 1.8 per minute**. Adding the emphatic **అసలు ×20 gives 54 → 2.9 per minute**.
- **Never used:** insane, next level, mind-blowing, amazing, awesome, అదరగొట్టేసిర్.
- **Where hype concentrates:** hook **7.9/min** (9.8 with అసలు) · Gemini Omni/Robotics 5.0/min (in 36 s) · mid-CTA 3.8/min · insert A 3.2/min · News 1 2.5/min · demo 2.1/min (4.1 with అసలు). **Zero hype words** in News 3 (Gemini Carbon), News 7 (calling bots), News 9 (Claude/ChatGPT), insert B and the outro.
- **The body is far calmer than the title and hook** (hook about 5× body density).
- **Deliberate holding back ×5:** `[05:57] "దీంట్లో అంత matter ఏం లేదు"` · `[12:14] "దీంట్లో పెద్ద matter లేదు ఎక్కువ మాట్లాడుకోవడానికి"` · `[08:03] "ఇంకా అది బయటికి రాలేదు"` · `[16:56] "maybe sound effects కొంచెం ఆ glitch వస్తుంది"` · `[18:12] "maybe starting కాబట్టి ఇంకా కొన్ని కొన్ని glitches ఉంటాయి"`.
- "చాలా" ×15 is mostly a plain quantifier, not hype ("చాలా మంచి support", "చాలా మందికి").

### P26 Humour
| Time | Type | Quote |
|---|---|---|
| 06:21 | exasperated rhetorical | "అసలు ఇది running raceఆ అసలు ఏం జరుగుతుందో నాకు అర్థమైతే లేదు." |
| 11:17 | irony / absurdity | "అంటే ఇక్కడ AI call చేస్తుంది అక్కడ AI call ని lift చేస్తుంది. AI కి AI కి communication జరుగుతుంది" |
| 13:48 | playful role-play | "నువ్వు ఈ ఖర్చు తగ్గించుకోవచ్చు, ఇక్కడ extra spend చేస్తున్నావ్ … అసలు ఈ పైసలు నువ్వు కట్టినవి కాదు" |
| 14:41 | teasing Big Tech | "ChatGPT వాళ్ళు … ప్రతి చిన్న దాంట్లో కూడా దూరిపోతున్నారు అన్నమాట" |
| 15:30 | running gag (news won't stop) | "and మళ్ళీ మొత్తం video అయిపోయినాక మళ్ళీ ఇంకొక update కూడా release చేసినారు" |
| 15:43 | observational naming joke | "మరి నాకు అర్థం కానిది ఏంటంటే Google వాళ్ళు అన్ని element names వాడతున్నారు" |
| 16:35 | possible pun [ASR?] + slang | "same Claude of Duty level లో దింపింది" |
| 18:07 | genuine outburst | "O God" |
- **7–8 moments, all observational or ironic.** There are **no Telugu movie dialogues, no meme references and no self-deprecation** beyond the "I don't get it" confessions. Humour comes from his reaction, not from planted jokes.

### P27 Pace
- **Overall 179 WPM** (stats.md). Pace curve: m0 178 · m1 173 · m2 170 · m3 186 · m4 176 · m5 183 · m6 169 · m7 170 · m8 172 · m9 170 · m10 193 · m11 184 · m12 190 · **m13 212 (fastest minute: Claude finance lists and role-play)** · m14 194 · m15 175 · m16 167 · m17 164 · m18 165.
- **Per section:** fastest = mid-CTA **218** and pre-roll CTA **201** (CTAs are rattled off) · News 9 199 · outro 194 · News 7/8 190. Slowest = intro 112 (includes the music sting) · **News 4 (scandal) 164** · hook lead 165 · demo 168. Body news average about 180.
- **He speeds up** for CTAs, lists and the role-play, and **slows down** for the sensitive scandal story, the hook's first claim and the live demo.
- **Pauses:** stats.md reports 0 (its line-level method cannot see pauses). Hand count of 4 s line gaps: **8**: 01:05 (music sting), 07:42 (beat before "but", a pivot), 09:41 (mid-sentence, likely an edit), 16:30, 16:39, 16:51, 17:54, 18:03 (game audio and looking at the screen in the demo). He shows no dramatic pauses before reveals; reveals come through "అంటే", not silence.

### P28 Stance on AI
- **Acceleration thesis:** `[06:29] "ఒక company disrupt అయిపోవడానికి ఇప్పుడు weeks days లో అయిపోతుంది"`. This matches the series title formula "AI is Evolving Too FAST".
- **Progress thesis:** `[03:40] "AI కి use చేసుకొని దాని నుంచి answers తీసుకునే దగ్గర నుంచి ఇప్పుడు AI ఏ coordinates చేసుకొని projects build చేస్తూ … stage వరకు మనం వచ్చేసినం"`.
- **Risk:** `[09:26] "ఈ AI వల్ల hackers కూడా పెరుగుతున్నారు"`, resolved by "defenders" testing first.
- **Democratisation:** `[12:51] "so that every one can use that"`, `[12:55] "recharge చేసుకున్నంత తక్కువ price"`, and the closing prediction (anyone can make their own game).
- **Jobs:** displacement is reported as a business fact, with no reassurance and no alarm (`[11:28] "sales people ని తీసేసి"`). He offers a how-to video instead.
- **Resolution:** practical optimism plus wonder. Alarm is limited to cyber security and markets. There is **no explicit "don't panic, learn AI" moral** in this episode.

---

## E. Packaging

### P29 Title promise
- Title: "😱 13+ AI Updates this week -05 ( Must Know ) | Full Video."
- **"13+":** **not spoken** in the hook or the intro (the only "13" is "November 13th", 01:36). He delivers volume implicitly: 9 teasers in 61 s. **The count is honest at product level** (13 new stories + 2 follow-ups = 15) but not at segment level (11).
- **😱:** paid off by 00:33 ("shockలు మీద shockలు ఇస్తుంది").
- **"Must Know":** never said; paid off later as "మీరు miss అవ్వద్దు అని" ×2 (08:54, 15:34) and "ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి" (14:49).
- **Series name mismatch:** spoken "AI news week five" vs title "AI Updates … -05".
- The title is a count-promise title, not the "AI is <state>" formula of EP03/04/05b/06. Its body thesis (acceleration, 06:29) still matches that formula.

### P30 Screen cues
- **News segments 1–11: only 1 spoken screen cue** (`[04:59] "cards లో పెడుతున్న"`) plus the UI cues in the CTAs (`[01:23] "subscribe button click చేసి"`, `[10:34] "three Dots click చేసి hype చేస్తే"`). Everything else is talking head, or B-roll he doesn't mention.
- **Demo (15:59–18:25): 13 cue lines (18 cue words: screen ×4, కనిపిస్తుంది ×1, చూపిస్తా/చూపిస్తాను ×4, చూడండి ×4, see ×4, photo ×1)**: "చూపిస్తాను ఒకసారి చూపిస్తా చూడండి" (16:04) · "వీళ్ళ first screen మీద చూసుకుంటే three different games ఉన్నాయి" (16:05) · "ఇప్పుడు నేను మీకు చూపిస్తా చూడండి" (16:25) · "మీకు ఒకసారి చూపిస్తా చూడండి" (16:39) · "మీరు screen మీద చూస్తున్నారు కదా game see" (16:43) · "see shoot చేయొచ్చు" (16:59) · "ఇక్కడ screen మీద కనిపిస్తుంది కదా" (17:10) · "చూడండి metro కూడా కదులుతుంది" (17:20) · "ఇక్కడ screen మీద చూసుకుంటే" (17:23) · "let's see" (17:48) · "ఆ photo చూస్తుంటే" (17:54) · "see the graphics guys" (18:08) …
- **Cue vocabulary:** "screen మీద చూసుకుంటే/కనిపిస్తుంది కదా", "చూపిస్తా చూడండి", "see", "let's see".
- One demo block with 5 showcased builds (Salt Line, Indiranagar 3D, Clockmaker's Heart, Tide Right, Set Sail). Game audio plays in the gaps.

---

## Surprises / one-offs (C1)
- **Two unedited late-breaking inserts** ("video మొత్తం edit అయిపోయినాక … edit లేకుండా పెడుతున్న", 08:20; 15:30). He keeps the stale line (News 4: CEO status unknown) and appends the correction (resigned). Rawness used as freshness.
- **Publish-date stamp inside the recording:** "ఈ video live లోకి వచ్చేది November 13th రోజు" (01:36).
- **Ordinal numbering abandoned after "third"**, and "ఇది last update" (14:54) is followed by two more segments.
- **Promise drift:** "what I built … five minutes" (03:30) → "what developers built", 2 m 26 s (15:59).
- **Two hook teasers never paid:** Firefox "81 bugs" (00:41) and India "23,000 crores" (00:48). **Hook/body mismatch:** Gemini fell to "top two/top three" (00:21) vs "fourth place" (05:35).
- **"simple గా చెప్పాలి అంటే" = 0** here, against ×16 in 5 other episodes. Replaced by "so basic గా" ×7.
- **0 student/exam/college examples.** The imagined viewer is a business owner or consumer.
- **News 4 is the only item with no personal opinion**: scandal is handled as pure reporting.
- Caption encoding glitch: Gurmukhi consonants inside Telugu words: "ఇందాਕ" ends in ਕ (13:04, reading copy), and "వెల్కਮ" ends in ਮ (00:00, ASR file). N-gram tools undercount "ఇందాక చెప్పిన కదా" (3 instead of 4).
- **ASR garble list:** 01:13 "videos చేస్తున్నారు" [చూస్తున్నారు?] · 01:41 "Fable 5. point తోని" · 04:46 "to trillion" (two) · 06:14/06:17/06:29 "to days/to weeks" (two) · 05:24 "Claude wall/GPT wall" [వాళ్ళ?] · 06:48 "mega speed" [company name?] · 08:39 "second that" [thing?] · 09:57 "tempt" · 10:47 "Dots Grok" [bots?] · 12:10 "Meta's వాళ్ళ" · 15:09 "బంద్ చేస్తూ" [burn?] · 16:34 "ఎంత మాండీ" [ఎంతమంది] · 16:35 "Claude of Duty" [Call of Duty, or a pun] · 17:51 "Tide right" · 17:54 "GT A five" (GTA 5) · 18:51 "signing of" (off).

---

## Extra A. News list
| # | Company: what | Category | hero/quick | start–end | seconds | emotion | his verdict in one line |
|---|---|---|---|---|---|---|---|
| 1a | Anthropic: Claude Fable 5.2 (30x faster, cheaper than GPT six Astra; 1000 agents built an OS in 8 days) | model launch / agents | hero | 01:26–02:06 + 02:37–03:49 | 112 | awe | "AI ఏ coordinates చేసుకొని projects build … stage వరకు మనం వచ్చేసినం" (we've reached AI running agents to build projects) |
| 1b | Anthropic: Mythos 5.2 (only cyber-security and life-science orgs) | model launch (restricted) / cyber | quick | 02:06–02:37 | 31 | intrigue | "ఇది కూడా చాలా interestingగా ఉండబోతుంది" |
| 2 | Anthropic: IPO, valuation cut $2T → $1.4T, 825M shares at $70–75 | money / IPO | hero | 03:49–05:07 | 78 | curiosity + caution | if it hits $1.4T, "one of the biggest IPOs ever" and proof the public trusts AI labs |
| 3 | Google: Gemini 4 Carbon (leaderboard #1 → #4 in two weeks) | model launch / leaderboard race | hero | 05:07–06:34 | 87 | bemused → urgency | it's a running race; companies now get disrupted in weeks, even days |
| 4 | Nvidia: Jensen Huang affair, alleged China info leak, stock fall | scandal / leadership / geopolitics | hero | 06:34–08:20 | 106 | shock + concern | affair "proven" (he admitted it); China angle still unconfirmed; no verdict |
| 5a | Nvidia: Jensen Huang resigns (insert) | leadership follow-up | quick | 08:20–08:39 | 19 | shock | "చాలా shocking news అందరికీ"; nobody knows what's next |
| 5b | Anthropic: IPO officially announced, revenue blog (insert) | money follow-up | quick | 08:39–08:57 | 18 | informational | one of the "రెండు main updates" you shouldn't miss |
| 6 | OpenAI: GPT six cyber (cyber-security GPT six Astra variant, 48.5 vs 42) | model launch / cyber security | hero | 08:57–10:27 | 90 | concern → reassurance | security will matter for every company because AI is creating more hackers |
| 7 | xAI Grok + ChatGPT: customer-care bots, AI-to-AI calls, AI calling agents | agents / jobs / business | hero | 10:43–12:10 | 87 | amused wonder → opportunity | calling agents really work now, they sound human; I'll teach you if you ask |
| 8 | Meta: Muse Ember, cheapest model ($0.10/M input, $0.50/M output tokens) | pricing | quick | 12:10–13:02 | 52 | matter-of-fact → optimism | not a big deal by itself, but AI will get as cheap as a phone recharge |
| 9a | Anthropic: Claude finance (connect your bank account; US-only) | consumer product / money | hero | 13:02–14:03 | 61 | practical curiosity | everyone should know it; India will get it next |
| 9b | OpenAI: ChatGPT business (businesses onboard data; customers ask ChatGPT) | business product | quick (paired) | 14:03–14:54 | 51 | practical, mildly critical | ChatGPT is poking into every little use case |
| 10a | Google: Gemini Omni 1.2 Flash (cheapest video-generation model) | model launch / video gen | quick | 14:54–15:11 | 17 | neutral | cheapest, uses fewer tokens |
| 10b | Google: Gemini Robotics 2.5 (lab tests, fixing car parts) | robotics | quick | 15:11–15:30 | 19 | mild awe (hearsay) | "నిజంగా crazyగా work చేస్తుందంట" |
| 11 | Google: Gemini Hydrogen, for agentic workflows (insert) | model launch / agents | quick | 15:30–15:59 | 29 | humour | why is Google naming everything after chemical elements? |
| D | Demo: Fable 5.2 community builds (5 browser games/3D scenes) | demo / creative | hero | 15:59–18:25 | 146 | awe, delight | console-level games in a browser, built in hours; good for real-estate miniatures |
| — | Outro prediction | prediction | — | 18:25–18:48 | 23 | hope | next year everyone will design their own games |
Totals: 15 stories in 857 s (mean 57 s, median 52 s) + demo 146 s. Hero stories ≥ 60 s: 7; quick: 8.

---

## Extra B. Phrase candidates
Format: `verbatim Tinglish` — English meaning — ×count in this episode — [first mm:ss]

**Hook openers**
- `welcome to AI news week five.` — welcome to AI news week five — ×1 — [00:00]
- `ఈ week అసలు crazy crazy AI updates వచ్చినాయి.` — this week we got really crazy crazy AI updates — ×1 — [00:00]
- `ఒక AIకి empty folder ఇస్తే అది operating system తయారు చేసిందంట.` — give an AI an empty folder and it apparently built an OS — ×1 — [00:04]
- `అసలు ఇది చూడడానికి ఒక sci-fi movie లా అనిపించింది.` — it honestly felt like watching a sci-fi movie — ×1 — [00:08]
- `… ఎంతో తెలుసా?` / `… ఏం జరిగిందో తెలుసా?` — do you know how much / what happened? — ×2 — [00:16]
- `మీ అందరికీ తెలిసిందే …` — as you all know … — ×1 — [00:25]
- `… ఏం జరిగిందో మనం ఈరోజు చూడబోతున్నాం.` — today we'll see what happened with … — ×1 — [00:27]
- `నిజంగా shockలు మీద shockలు ఇస్తుంది.` — it's really giving shock after shock — ×1 — [00:31]
- `నాకు అర్థం కాని విషయం ఏంటంటే …` — the thing I don't get is … — ×1 (+ variant `నాకు అర్థం కానిది ఏంటంటే` 15:43) — [00:33]
- `… ఎక్కడ చూసినా viral అవుతుంది.` — it's viral wherever you look — ×1 — [00:59]
- `దాని capabilities గురించి చెప్తా.` — I'll tell you about its capabilities — ×1 — [01:01]

**Greetings / intro lines**
- `ఇవి ఈ వారం చెప్పబోయే AI updates.` — these are this week's AI updates — ×1 — [01:01]
- `ఇక మొదలుపెడదామా? let's go.` — shall we start? let's go — ×1 — [01:03]
- `first thing videoలోకి వెళ్ళే ముందు …` — first thing, before we get into the video … — ×1 — [01:09]

**Count promises** (no global count is spoken; only local counts)
- `ఈ రెండు main updates.` — these two main updates — ×1 — [08:52]
- `రెండు news లు వచ్చినాయి` — two news items came in — ×1 — [08:23]
- `ఈ రెండు కొత్త models అన్నమాట` — these two new models — ×1 — [14:59]
- `ఈ రెండు Gemini నుంచి వచ్చిన కొత్త updates.` — these are the two new updates from Gemini — ×1 — [15:28]
- `three different games ఉన్నాయి అన్నమాట` — there are three different games — ×1 — [16:07]

**Bridges between news items**
- `so first news వచ్చేసి …` — so the first news is … — ×1 — [01:26]
- `so second news వచ్చేసి …` — so the second news is … — ×1 — [03:49]
- `so third AI update వచ్చేసి …` — so the third AI update is … — ×1 — [05:05]
- `so next news వచ్చేసి …` — so the next news is … — ×1 — [06:34]
- `so next update వచ్చేసి …` — so the next update is … — ×3 — [08:57]
- `so next update ఏంటి అంటే …` — so what's the next update? … — ×1 — [10:41]
- `so yeah ఇది last update అన్నమాట` — so yeah, this is the last update — ×1 — [14:54]
- `దాంతో పాటుగా …` — along with that … — ×2 — [01:55]
- `so <X> గురించి అయితే ఇంతే.` — so that's it about X — ×1 — [08:20]
- `video మొత్తం edit అయిపోయినాక … అందుకే ఇది edit లేకుండా పెడుతున్న` — after the whole video was edited … so I'm putting this in unedited — ×2 (08:20, 15:30) — [08:20]
- `so మళ్ళీ మీరు miss అవ్వద్దు అని ఇది కూడా add చేస్తున్న` — so you don't miss it, I'm adding this too — ×1 — [08:54]; variant `మీరు updates miss అవ్వద్దు అని ఇది కూడా చేసి పెడుతున్న edit కూడా లేకుండా` — ×1 — [15:34]
- `ఇందాక చెప్పిన కదా …` — remember I said earlier … — ×4 — [01:28]
- `first thing ఏంటి అంటే …` / `second … వచ్చేసి` — first thing is … / second is … — ×2 — [08:24]
- `and ఆ తర్వాత ఇంకా ఇంకొక … గురించి చూసుకుంటే` — and after that, if we look at another … — ×1 — [17:44]

**Definition lead-ins**
- `<X> ఏం చేస్తది అంటే …` — what X does is … — ×4 — [09:11]
- `<X> speciality ఏంటి / ఏముంది అంటే …` — X's speciality is … — ×2 — [01:53]
- `… ఏంటి అంటే …` — what … is, is … — ×7 — [02:29]
- `so basic గా …` — so basically … — ×7 — [02:00]
- `అంటే …` (restatement) — that is / meaning … — ×18 — [01:37]
- `ఇది <Y> కి extended version అన్నమాట.` — it's basically an extended version of Y — ×1 — [09:01]
- `… ఇది specialized అన్నమాట.` — it's specialized for … — ×1 — [09:20]
- `<X> అంటే ఏంటి` / `<X> అంటే ఎంత` — what is X / how much is X — ×2 — [12:01]
- `… ఎలా work అయితది అంటే for example …` — how it works is, for example … — ×1 — [14:05]
- `<Company> అనేది <type>ఏ కదా` — Company is a <type>, right — ×1 — [04:39]
- `general గా …` — generally … — ×6 — [03:13]

**Example lead-ins**
- `for example …` — for example … — ×4 — [10:54]
- `… అనుకోండి` / `… అనుకుందాం` — suppose … / let's say … — ×3 — [10:56]
- `generalగా మనందరికీ తెలుసు కదా …` — we all generally know, right … — ×1 — [03:13]
- `మొన్న recent గా చూసుకుంటే …` — if you look at the recent case … — ×1 — [09:31]
- `ఇక్కడ twist ఏంటి అంటే …` / `twist ఏంటి అంటే …` — here's the twist … — ×2 — [05:31]

**"Why it matters" lines**
- `మనం ఏం అర్థం చేసుకోవాలి big pictureలో అంటే …` — what we should understand in the big picture is … — ×1 — [03:35]
- `అది మనకు అయితే ఒక clarity వచ్చేస్తది అన్నమాట.` — that gives us some clarity — ×1 — [04:44]
- `… అని అర్థమవుతుంది clear గా.` — that's clearly what it means — ×1 — [06:32]
- `ఇప్పుడు మీరు future లో చూసుకుంటే … చాలా చాలా important.` — if you look at the future, … is very very important — ×1 (+ `so future లో …` 10:15) — [09:20]
- `so మీకు అర్థమై ఉంటది … ఎంత important` — so you'll have understood how important … is — ×1 — [10:23]
- `so that every one can use that.` — so that everyone can use it — ×1 — [12:51]
- `ప్రతి ఒక్కరు దీని గురించి తెలుసుకోవాలి` — everyone should know about this — ×1 — [14:49]
- `… వాళ్ళకి చాలా బాగా help అయితది` — it will really help them — ×1 — [17:36]

**Reaction exclamations**
- `అసలు వినడానికే నాకు ఆశ్చర్యంగా ఉంది.` — I'm amazed just hearing it — ×1 — [02:52]
- `నేను నిజంగా shock అయిన.` — I was honestly shocked — ×1 — [03:28]
- `అసలు ఇది running raceఆ` — is this a running race or what — ×1 — [06:21]
- `అసలు ఏం జరుగుతుందో నాకు అర్థమైతే లేదు.` — I just don't understand what's going on — ×1 — [06:21]
- `చాలా shocking news అందరికీ.` — very shocking news for everyone — ×1 — [08:36]
- `అసలు ఎంత … అంటే …` — just how … it is … — ×5 — [01:41]
- `ఇది కూడా చాలా interestingగా ఉండబోతుంది.` — this is going to be very interesting too — ×1 — [02:10]
- `O God` / `see the graphics guys` — O God / look at the graphics, guys — ×1 each — [18:07]
- `<X> build చేసింది <X> build చేసింది` — it built X, it built X — ×1 — [03:04]

**Opinion lead-ins**
- `నేను ఏం చెప్పాలి అనుకుంటున్నా అంటే …` — what I want to say is … — ×1 — [06:10]
- `నేనేం చెప్దాం అనుకుంటున్నా అంటే …` — what I want to say is … — ×2 — [11:23]
- `first నేనేం అనుకున్న అంటే … కానీ …` — at first I thought … but … — ×1 — [11:43]
- `so ఇలాంటివి నేను ఏమనుకున్నాను అంటే …` — what I thought about things like this is … — ×1 — [17:33]
- `నేనేమనుకుంటున్నా అంటే this is my prediction` — what I think is, this is my prediction — ×1 — [18:27]
- `so ఇది ఎందుకు నేను చెప్తున్నా …` — why am I telling you this … — ×1 — [14:38]
- `నాకు తెలిసి …` — as far as I know … — ×2 — [04:22]
- `… అని నాకైతే అర్థమైంది.` — that's what I understood, at least — ×1 — [17:42]
- `ఒక్కసారి మీరే ఆలోచించండి …` — just think about it yourself … — ×1 — [06:12]

**Rumour / source markers**
- `-అంట` (`చేసిందంట`, `ఇస్తున్నారంట` …) — reportedly — ×11 — [00:06]
- `reports ప్రకారం ఏమేమి చెప్తున్నారు అంటే …` — according to reports, what they're saying is … — ×1 — [07:03]
- `… public talk అయితే వచ్చింది.` — there was public talk that … — ×1 — [04:02]
- `బయట వచ్చిన talk ఏంటి అంటే …` — the talk outside is … — ×1 — [05:57]
- `… అనే ఒక talks అయితే వస్తున్నాయి అన్నమాట.` — there are talks that … — ×1 — [07:42]
- `… fake గా వచ్చిందంటే కాదు. అతనే ఒప్పుకున్నాడు` — it's not fake; he admitted it himself — ×1 — [07:25]
- `so it's proven thing.` — so it's a proven thing — ×1 — [07:34]
- `ఇంకా reports లో ఉందన్నమాట. ఇంకా అది బయటికి రాలేదు.` — it's still in the reports, not out yet — ×1 — [08:03]
- `ఒక blog release చేసినారు.` — they released a blog — ×2 — [08:43]

**Questions to viewer**
- `… తెలుసా?` — do you know …? — ×2 — [00:16]
- `ఇక మొదలుపెడదామా?` — shall we begin? — ×1 — [01:03]
- `… కదా` (tag) — right? — ×9 — [01:28]
- `మీరు screen మీద చూస్తున్నారు కదా` — you're seeing it on screen, right — ×1 — [16:43]
- `అసలు దీని గురించి మీరేమనుకుంటున్నారో comments లో చెప్పండి.` — tell me in the comments what you think about this — ×1 — [13:00]
- `… మీకు ఏమైనా special video కావాలి అంటే … comments లో demand చేయండి.` — if you want a special video on … ask for it in the comments — ×1 — [11:56]

**CTA lines**
- `90% of the viewers మన page ని subscribe చేసుకోకుండా videos చేస్తున్నారు [ASR? చూస్తున్నారు].` — 90% of viewers watch without subscribing — ×1 — [01:09]
- `మీరు చేసే ప్రతి చిన్న subscribe మమ్మల్ని motivate చేసి …` — every small subscribe from you motivates us … — ×1 — [01:13]
- `so please do subscribe.` — so please do subscribe — ×1 — [01:18]
- `ఈ videoని like చేసి ఒక చిన్న subscribe button click చేసి పెట్టుకుంటే ఇలాంటి crazy content ఇంకా చాలా తీసుకొస్తాం.` — like this video and hit that small subscribe button, and we'll bring much more crazy content like this — ×1 — [01:21]
- `video middle లో interrupt చేస్తున్నందుకు sorry.` — sorry for interrupting mid-video — ×1 — [10:27]
- `ఈ videoని pause చేసి ఒక చిన్న like వేసుకోండి.` — pause the video and drop a small like — ×1 — [10:32]
- `three Dots click చేసి hype చేస్తే మన video చాలా మందికి reach అయితది.` — click the three dots and hype it, and our video reaches many people — ×1 — [10:34]
- `మీ అందరి support మాకు చాలా అవసరం. thank you.` — we really need all your support. thank you — ×1 — [10:40]
- `దానికి సంబంధించిన cards లో పెడుతున్న … ఆ video కూడా మీరు చూడండి.` — I'm putting it in the cards … watch that video too — ×1 — [04:59]
- `నేను కచ్చితంగా దాని మీద ఒక dedicated video చేసి …` — I'll definitely make a dedicated video on it — ×1 — [11:58]
- `వచ్చిన తర్వాత మళ్ళీ update కూడా ఇస్తా.` — once it comes, I'll give you an update — ×1 — [14:52]

**Sign-offs**
- `నా prediction right అయితదో wrong అయితదో may be తర్వాత చూద్దాం but this is my thing` — whether my prediction is right or wrong, we'll see later, but this is my take — ×1 — [18:43]
- `and thank you so much for watching signing of [off] tech Boy Deepak.` — thank you so much for watching, signing off, Tech Boy Deepak — ×1 — [18:48]

---

## Extra C. Glossary
| term | [mm:ss] | device | verbatim explanation | English gist |
|---|---|---|---|---|
| Fable 5.2 (speciality) | [01:50] | self-question + comparison | "మరి ఈ Fable 5.2 లో అంత speciality ఏముంది అంటే ఇది ఇంకా 30 x fast గా perform చేస్తుంది. దాంతో పాటుగా GPT six Astra తో పోల్చుకుంటే cheaper గా" | 30x faster, and cheaper than GPT six Astra |
| Mythos 5.2 (restricted model) | [02:11] | one-liner (access) | "కాకుంటే దీన్ని ప్రతి ఒక్కరికి access ఇయ్యలేదన్నమాట. చాలా కొంతమందికే ఎవరికి ఇచ్చినారు అంటే cyber security organizations వాళ్ళకి, life science organizations వాళ్ళకి ఇచ్చినారన్నమాట." | given only to cyber-security and life-science organisations |
| life sciences | [02:29] | inline gloss "ఏంటి అంటే" | "ఆ life sciencesలో ఏంటి అంటే biology మీద, ఆ DNA మీద what ever biology మీద work చేయడానికి" | work on biology and DNA |
| multi-agent build (1000 agents) | [02:46] | process description | "వీళ్ళకి దీనికి ఒక prompt ఇచ్చేసి ఒక project SOP తయారు చేసి ఇచ్చేస్తే eight days తీసుకొని 1000 agents ని deploy చేసిందంట." | from one prompt + SOP, it deployed 1000 agents for eight days |
| agents (big picture) | [03:42] | restatement "అంటే" | "ఇప్పుడు AI ఏ coordinates చేసుకొని projects build చేస్తూ అంటే agents ని deploy చేస్తూ projects build చేసే stage వరకు మనం వచ్చేసినం" | AI now coordinates agents to build whole projects |
| operating system (what was built) | [03:06] | list of parts | "OS build చేయడమే కాదు దాంట్లో drivers install చేసింది, file storage తయారు చేసింది, Windows ఇంకా login screen, install ప్రతి ఒక్కటి తయారు చేసిందంట." | drivers, file storage, windows, login screen, installer |
| per share price | [04:17] | restatement "అంటే" | "price range వచ్చేసి 70 to 75 dollars per share. అంటే ఒక్క share కి 70 75 dollars." | each share costs $70–75 |
| AI lab | [04:39] | tag "అనేది … కదా" | "Anthropic అనేది AI labఏ కదా" | Anthropic is an AI lab |
| leaderboard / benchmarks | [05:24] | in-use (implicit) | "Claude wall తో ఇంకా GPT wall తో bench marks ని compare చేసుకొని ఇది leader board లో first కి వచ్చింది." | ranked first after benchmark comparison with Claude and GPT |
| GPT six cyber | [09:01] | one-liner | "ఇది GPT six Astra కి extended version అన్నమాట." | an extended version of GPT six Astra |
| GPT six cyber (function) | [09:11] | self-question "ఏం చేస్తది అంటే" | "cyber security లో ఏమేమి threats ఉన్నాయి or bugs ఏమున్నాయి కనిపెట్టడానికి లేకుంటే ఆ software లో ఉన్న loop holes ని కనిపెట్టడానికి ఇది specialized అన్నమాట." | specialised in finding threats, bugs and loopholes |
| defenders / red-team testing | [09:48] | process walk-through + restatement chain + mock order | "first defenders కి ఇస్తారు అన్నమాట. అంటే ప్రతి ఒక్కళ్ళకి access చేయకుండా defenders కి access ఇస్తారు. … అంటే వీళ్ళకి ఈ models కి కావాలనే passwords చెప్పి లేకుంటే loop holes చెప్పి దాన్ని hack చెయ్ దీన్ని hack చెయ్ చెప్పడానికి. ఇది దాన్ని తట్టుకో గలుగుతుందా లేదా అని చూస్తారు అన్నమాట." | defenders get it first and deliberately try to make it hack things, to see if it resists |
| AI customer-care bots | [10:49] | self-question + 2nd-person example | "so ఈ bots ఏం చేస్తున్నాయి అంటే customer callings ని replace చేస్తున్నాయి అన్నమాట. ఇప్పుడు ఎవరైనా for example Grok లో plan తీసుకున్నారు అనుకోండి …" | bots replace customer-care calls, e.g. cancelling your plan |
| AI calling agents | [11:34] | restatement "అంటే" | "అంటే మన తరపున మీ sales people తరపున ఈ AI agent ఏ call చేసి మీ sales people లాగానే అంటే human లాగానే మాట్లాడి customers ని close చేస్తుంది." | an AI agent calls customers for your sales team, sounding human, and closes them |
| calling agent (deferred) | [12:01] | promised future video | "అసలు calling agent అంటే ఏంటి దాన్ని ఎట్లా build చేయాలి దాన్ని మీ business కి ఎట్లా use చేసుకోవాలి" | definition postponed to a tutorial |
| token pricing | [12:17] / [12:38] | number + unit conversion | "10 cents లో input tokens million input tokens ని just 50 cents లో million output tokens ని ఇస్తున్నారంట" … "10 cents అంటే ఎంత 0.10 dollars." | $0.10 per million input, $0.50 per million output; 10 cents = $0.10 (the token itself is not defined) |
| Claude finance | [13:18] | self-question + list + role-play | "Claude finance ఏం చేస్తది అంటే మీ bank account ని దీనికి connect చేయొచ్చు అన్నమాట. … మనం ఎక్కడ spend చేస్తున్నాం, ఎక్కడ ఖర్చు పెడుతున్నాం …" | connect your bank account; it knows your spending and answers money questions |
| ChatGPT business | [14:05] | example first, "ఎలా work అయితది అంటే for example" | "for example మీకు ఒక business ఉంది అనుకుందాం. … ChatGPT business లో మీరు on board అయి మీకు సంబంధించిన data దానికి ఇచ్చేసినాక అది దానింతటదే train అయితది." | onboard your business data; ChatGPT trains itself and answers customers |
| Gemini Omni 1.2 Flash | [15:03] | one-liner via self-question | "speciality ఏంటి అంటే ఇది cheapest model అన్నమాట … తక్కువ tokens ని బంద్ [ASR?] చేస్తూ మంచి video generation model అన్నమాట ఇది." | cheapest, token-light video-generation model |
| Gemini Robotics 2.5 | [15:11] | one-liner + example | "ఏం చేస్తది అంటే ఇది specially into robotics. … already కొన్ని cars parts fix చేయడానికి" | a robotics model already used in labs, e.g. fixing car parts |
| Gemini Hydrogen / agentic workflows | [15:37] | purpose phrase (concept not defined) | "Gemini Hydrogen అని ఒకటి release చేసినారు అన్నమాట agentic work flows build చేయడానికి." | a model for building agentic workflows |
| browser game | [18:14] | definition by contrast | "ఇది complete గా website లో నడుస్తున్న game ఇది ఎక్కడ Play store లో లేదు మనం ఎక్కించుకోలేదు install చేసి పెద్ద, పెద్ద 100 GB storage కూడా కాదు." | runs in a website; no Play Store, no install, no 100 GB |
| 3D miniature (real-estate use) | [17:36] | use-case | "real estate వాళ్ళకి చాలా బాగా help అయితది … ఇలాంటి miniatures తయారు చేసి clients కి చూపియడం గాని చేయొచ్చు" | real-estate firms can show clients 3D miniatures |
**Not explained:** IPO, valuation, tokens (as a concept), benchmark, agentic workflow, GPU, drivers, SOP, Opus 5.5, GPT six Astra. **"simple గా చెప్పాలి అంటే" is used 0 times.**

---

## Extra D. Top 10 signature moves
1. **Self-question, then "అంటే", then the answer, about 2.4 times a minute (46 in total).** He never states a feature flatly; he asks it first. `[09:11] "so ఈ GPT six cyber ఏం చేస్తది అంటే cyber security లో ఏమేమి threats ఉన్నాయి …"`
2. **"అన్నమాట" as the full stop: 54 uses, 40 sentence-final, and "అన్నమాట. so" ×11 as the hinge into the next sentence.** It is entirely absent from the hook. `[01:32] "launch చేసినారన్నమాట. date వచ్చేసి November ninth రోజు launch చేసినారు."`
3. **One-sentence bridge+headline formula with "వచ్చేసి" as a copula (×14).** `[08:57] "so next update వచ్చేసి OpenAI వాళ్ళు GPT six cyber అని launch చేసినారు అన్నమాట."`
4. **Companies spoken of as people, "<Company> వాళ్ళు" (×26).** AI labs sound like neighbours doing things. `[15:43] "Google వాళ్ళు అన్ని element names వాడతున్నారు"`
5. **The hook is a greeting plus a 9-teaser montage, chained with "and" and hearsay "-అంట", with no count.** `[00:00] "welcome to AI news week five. ఈ week అసలు crazy crazy AI updates వచ్చినాయి."`
6. **Liveness: unedited breaking inserts and a publish-date stamp, framed as "so you don't miss it".** `[08:20] "so guys video మొత్తం edit అయిపోయినాక రెండు news లు వచ్చినాయి అందుకే ఇది edit లేకుండా పెడుతున్న"`
7. **Confessing bewilderment as emphasis (×4).** "I don't get it" signals that something is big. `[06:21] "అసలు ఇది running raceఆ అసలు ఏం జరుగుతుందో నాకు అర్థమైతే లేదు."`
8. **Flagged opinions ("నేనేం చెప్దాం అనుకుంటున్నా అంటే" and variants, 7 times) plus honest changes of mind.** `[11:43] "first నేనేం అనుకున్న అంటే ఇది work out కాదు … కానీ ఇది ఎట్లా తయారైంది అంటే same human లాగానే మాట్లాడగలుగుతుంది"`
9. **A memory web: "ఇందాక చెప్పిన కదా" ×4 inside the episode and self-callbacks to earlier videos and predictions ×4.** `[12:52] "last videoలో ఒకసారి చెప్పిన అంటే future లో మనం recharge చేసుకున్నంత తక్కువ price లో AI models ని use చేయాల్సి వస్తదని."`
10. **Second-person "what if you…" scenarios and role-play (the AI speaking to you as "నువ్వు"), plus an "access/India" beat.** `[13:48] "నువ్వు ఈ ఖర్చు తగ్గించుకోవచ్చు, ఇక్కడ extra spend చేస్తున్నావ్ …"` / `[13:23] "present ఇది Indiaలో లేదు. US వాళ్ళకి మాత్రమే access ఉంది. next Indiaకి కూడా వస్తుంది."`

*Runners-up:* the dialect "-ినారు" ×32 vs "-శారు" ×1 (`[00:19] "launch చేసినారు"`); deliberate de-hype (`[12:14] "దీంట్లో పెద్ద matter లేదు"`); a diminutive CTA (`[10:32] "ఒక చిన్న like వేసుకోండి"`); a prediction he owns in English and holds himself to (`[18:45] "నా prediction right అయితదో wrong అయితదో may be తర్వాత చూద్దాం but this is my thing"`).
