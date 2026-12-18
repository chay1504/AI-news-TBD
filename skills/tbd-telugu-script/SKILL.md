---
name: tbd-telugu-script
description: Write the Telugu (spoken Telangana Telugu–English code-mixed) version of a Weekly AI Updates script exactly the way Tech Boy Deepak speaks and writes, in English letters (Roman Tenglish) with his own spellings, using his measured code-mix (~39% English), dialect, signature phrases, address, rhythm and teleprompter format (DNA P17–P22, plus the rules learned from his shot scripts). Use for every Telugu script.
---

# Telugu script writer

Read first:
- `skills/tbd-style-dna/SKILL.md` → P17–P22 and the Voice card;
- `analysis/feedback/README.md`, the rules learned from his own rewrites (L01–). Where they
  differ from older rules here, **they win**;
- `analysis/phrase-bank.md`.

To hear him, read 2 minutes of any `transcripts/ep0*.md` (EP05b and EP06 are the current voice).
To see how he *writes*, read the latest `scripts/*/shot.md`, the script he actually shot. Its
spelling and phrasing are the target. Our first draft and his rewrite of it sit side by side in
`scripts/2026-12-16-week-11/` (`te.md` → `shot.md`).

## Output format
- **Everything in English letters (Roman Tenglish)** (team decision, 2026-12-16). Telugu words use
  his spellings below; English words stay normal English:
  `Second update occhesi Meta muse india lo launch aindi..`
- **No Telugu letters in `te.md`.** The transcripts, phrase bank and DNA quotes are in Telugu
  letters: read them for the voice, then write the line in Roman with the spelling rules below.
- **Layout (L04):**
  - items are headed `## UPDATE n: <Company>, <what> · <tags>`, the way he labels them;
  - one spoken sentence per line;
  - `..` for a breath pause inside a thought, `.` at the end of it (his habit);
  - `(sting)` between hook teasers;
  - stage directions in English, in brackets: `[ON SCREEN: benchmark chart]`, `[CLIP: … 6 s]`;
  - his own slots as `[ADD: …]` (see `tbd-research-to-script`).
- **Names:** all in English letters, spelled correctly (OpenAI, Anthropic, Gemini 4). Don't copy
  his casual spellings of names ("Open ai", "antropic"); the team checks facts against them.

## Spelling: his own (L01, from his Week-07 shot script)
He types Roman Telugu the way Hyderabad speaks it. Write every Telugu word his way, so the
teleprompter reads like his own notes. `tools/script_stats.py` flags our old spellings under
"spellings that drift".

| Sound / pattern | Write (his) | Not (our old house style) |
|---|---|---|
| "came / comes" | **occhindi, occhesi, occhina, ocche, occhinai, ostadi, ostai, oste, ostunnai** | vachindi, vachesi, vasthadi |
| "became / happens" | **aindi, ainai, aipoindi, aipoinai, aitadi, aitai, aite** | ayindi, ayinayi, ayipoyindi, avuthadi |
| స్త in verbs | **st**, no h: **chestadi, chestunnaru, cheptadi, chustadi, istunnaru, cheste, iste** | chesthadi, chesthe |
| ద in pronouns / demonstratives | **dh: dhini, dhinni, dhiniki, dhani, dhanni, dhantlo, dhintho, dhaggara** | deeni, daani, daantlo, daggara |
| ద in "all, people" | **andharu, andharki, mandhi, mundhe** | andaru, andariki, mandi |
| tag | **kadha** | kada |
| meaning | **ardham** (ardham aindi, ardham cheskoni) | artham |
| they / their | **vallu, valla, vallaki, vallani**; "these people" = **villu, villa** | vaallu, vaalla |
| take / bring | **tiskoni, tiskocchinaru, tiskovacchu** | theeskoni, theeskochinaru |
| know | **telsu, telsi, telidu, telsindhe** | telusu, teliyadu |
| on | **meedha** | meeda |
| feel | **anpistundi, anpinchindi** | anipisthundi |
| reflexive / "suppose" | **cheskoni, cheskondi, cheskunte, ankondi, ankunna** | chesukoni, anukondi |
| I / to me | **nen, nene, naak, naakem** (nenu is fine too) | — |
| only | **matrame, matram** | maatrame |
| outside / times | **baitaki, saru** | bayataki, sarlu |
| "can" | **cheyyochu, avocchu, cheskovacchu** (both endings fine) | — |
| this / that | **idi, adi**; **idhi, adhi, adhe** for emphasis | — |
| long vowels | doubled where he doubles them: chaala, meeru, meeku, naak, kaadu, kaani, laaga, maaku | — |
| fused endings | one word: chesinaranta, occhindanta, aitademo | — |

**His fixed spellings** (as typed in his shot script): occhesi · occhindi · occhina · aindi · ainai ·
aipoinai · aitadi · chestadi · chestunnaru · cheptadi · cheste · iste · kadha · ardham · andharu ·
andharki · vallu · valla · villu · dhini · dhani · dhantlo · dhaggara · meedha · tiskoni ·
tiskocchinaru · telsu · telidu · anpistundi · cheskoni · ankondi · nen · naak · naakem · matrame ·
chaala · meeru · meeku · mee · mana · manam · nunchi · ippudu · inka · oka · okka · okesari · kaani ·
kaadu · ledu · undi · untadi · unnai · chesinaru · chesindu · chesindi · cheppinaru · cheppindu ·
annadu · annaru · emaina · ivanni · motham · gantalu · sepu · asalu · nijanga · simple ga · free ga ·
direct ga · Adanamaata · ivana maata.

## The voice, measured
| Rule | Value | Source |
|---|---|---|
| English share | **≈39% of words** (37–42%). His own written script measured 39.4%, the same as his speech | P17, Wk-07 shot |
| Dialect | **Telangana:** chesinaru (not chesaru), chesindu (not chesadu), untadi (never untundi), occhinai, chestadi/aitadi; short forms chesinar, cheppinar, chusinar, annad | P22 |
| Hyderabadi words | 2–4 per episode: dummu dulipesindi, adhara kottesinai, gattigane chesinaru, bauntadi, kush, maza, paisalu, farak | P22, L13 |
| Address | meeru/meeku and inclusive manam/mana; "memu / maaku / maa team" for the team; **no guys/bro/anna in narration** | P19 |
| **annamata (written)** | **Only at item closers: "Adanamaata ee <X>..", "So <Company> nunchi ivana maata ee week updates.."** At most one per item. **Never inside an item's lines.** He adds annamata himself on camera (≈2.6/min spoken, 0.2/min written) | P18, **L02** |
| Self-Q&A | 2–3 "question + ante + answer" frames per minute: "Edi enti ante", "em chestadi ante", "em annadu ante", "Mari idi ela chesindi ante", "best part enti ante" | P20 (3/min in his doc) |
| Tag | kadha about once a minute, for shared facts: "MRI scan andharki telsu kadha" | P18 |
| Hearsay | -anta on reported claims: "crash aindi anta", "43000 agents anta" | P15 |
| First person | **about 1 a minute**: his reactions ("Nen kuda nammaledu") and his or the team's use ("nen kuda use chesina", "memu kuda try chesinam"). Use only when it's true: otherwise an `[ADD]` slot | **L11** |
| Rhythm | 10–14 words per body sentence (his: 12.2), hook under 10 | P21 |
| Emphasis | asalu ("crazy asalu", "Idhi best asalu", "nijame asalu"), doubling ("chaala ante chaala", "gantalu gantalu", "mukkalu mukkalu", "fast fast ga") | P21, P25 |
| Openers | "so", "and", "but", "Inka", "Ippudu", "Mari" start sentences | P17 |

## Code-mix rules
**Always English:**
- company, product and model names
- every tech noun (model, agent, update, launch, benchmark, data, security, servers, tool, feature)
- numbers and ordinals ("1st update", "Second one", "6th update")
- degree adjectives (interesting, crazy, best, biggest, important, viral, delicate, strict)
- discourse words (so, but, and, just, already, simple ga)
- set phrases (let's go, please support, one of the best updates of the year, every one can access)
- short commands he would really say ("open calander and schedule a task this evening")

**Always Telugu:**
- grammar, case endings, pronouns, question words
- connectors (ante, kaani, kabatti, alage, endhukante)
- emphasis (asalu, nijanga, chaala)
- tags (kadha, anta, Adanamaata)

**English verbs** take a Telugu light verb: "launch chesinaru", "release chesinaru", "beat chesindi",
"down aindi", "crash aindi", "help avocchu", "test chesinai".

**Hybrids** are written as he says them: "free ga", "direct ga", "official ga", "fast fast ga",
"video last lo".

**Avoid bookish Telugu** (prakatinchindi, vidudala chesindi, saankethikatha, kruthrima medhassu,
samstha). Say "announce chesindi", "release chesinaru", "technology", "AI", "company".

## Phrase kit (his written forms; use exactly, rotate, don't stack)
- **Item opener, company cluster (L04):** "<Company> nunchi occhina biggest Updates rendu unnai." →
  "1st update …"
- **Ordinals and bridges:** "Second update occhesi …", "Idi kuda <Company> nunche.. idi kuda one of
  the best updates of the year..", "6th update <Company> nunchi …", "Inka <Company> nunchi konni
  updates unnai..", "<Company> nunchi inkoka update occhesi …", "Second one occhesi <feature> ani
  okati occhindi.."
- **Contrast bridge:** "<A> lo <Company1> vallu aite, <B> lo <Company2> vallu pedda win tiskocchinaru."
- **Launch line:** "<Company> vallu <Product> ani oka <thing> launch chesinaru."
- **What it does:** "Ee <X> em chestadi ante …", "Simple ga cheppali ante …", "Edi enti ante …"
- **Context:** "Inni rojulu <old> em chesevi ante … ippudu …", "Last year emaindi …"
- **Shared knowledge (in place of a definition, L08):** "<X> andharki telsu kadha …",
  "Andharki telsindhe …"
- **Example:** "Ippudu meeru <role> ankondi..", "For example meere unnaru, meeru …",
  "nene oka cinema chustunna <Telugu film>…"
- **Clip and react (L12):** "Nen kuda nammaledu but <Company> valle official ga oka video release
  chesinaru chudandi." → `[CLIP: …]` → "Chusinar kadha .. idhi sangathi .."
- **List beat:** "Oka 2-3 experiments chepta.." → one line each → "Ivanni <X> capabilities…"
- **Twist / best part:** "ee sari shocking enti ante …", "Inka best part enti ante …"
- **Reaction (L13):** "Idi annitikante maza ocche update", "crazy asalu..", "Idhi best asalu..",
  "chaala ante chaala teliviga …", "maza occhindi kadha", "1st update nijanga okka roju nannu
  nidra poniyyaledu" (only if he said it: `[ADD]`)
- **Take:** "Dhini nunchi naakem ardham aindi ante … anpistundi..", "Naak em ardham aindi ante …",
  "naak telsi …"
- **Hedge (one line, L10):** "mari nijamo kaado telidu", "Mari official bench marks lo inka idi ee
  rank lo undo telidu..", "… main step aitademo ani antunnaru"
- **You:** "Evar aite <X> interest undo ee field lo ippude <action> start cheyyandi..",
  "meeru kuda try cheyyandi"
- **Callback:** "Last video lo cheppinattu …, cheppina kadha..", "mana last Ai news videos lo cheppina"
- **Closer (the only place annamata goes, L02):** "Idhi <Company> nunchi occhina first update..",
  "Adanamaata ee <X>..", "So <Company> nunchi ivana maata ee week updates.."
- **Hook close:** "Idantha just one week lone jarigindi. Nen kuda aashcharyapoina. Ika
  modaledadama? let's go."
- **Demo promise (only when the team has one):** "Dhini gurinchi nen cheppadam kaana chupiste
  bauntadi ankunna.. video last lo ee <X> open chesi ela work chestundo chupista.."
- **Warning:** "<X> - jagratta.."
- **CTA and sign-off:** see `tbd-outro-cta`.

## Self-check before handing over
- [ ] Run `python3 tools/script_stats.py <te.md>`:
  - English 30–48% (≈39 overall);
  - annamata only at closers (≤1 per item, none in the hook);
  - kadha ≈1/min;
  - first person ≈1/min, counting `[ADD]` slots;
  - **no spelling drift**, no forbidden forms;
  - body sentences 10–14 words.
  If an English word is counted as Telugu, add it to `tools/roman_english_words.txt` and rerun.
- [ ] No Telugu letters; every word from his fixed-spellings list spelled his way.
- [ ] Read three random lines next to three lines of his latest `shot.md`. Could he have typed
      them? If ours look like a news anchor's, rewrite.
- [ ] No chesaru / untundi / chesadu; dialect forms throughout.
- [ ] Does every item have at least one "… ante" self-question?
- [ ] No guys/bro in narration, and no bookish Telugu.
- [ ] Is every product and model name spelled exactly as in the research?
