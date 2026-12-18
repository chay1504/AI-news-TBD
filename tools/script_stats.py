#!/usr/bin/env python3
"""Measure a weekly script written in Roman Tenglish (Telugu in English letters).

Usage:
    python3 tools/script_stats.py scripts/YYYY-MM-DD-week-NN/te.md

Reports, per section and in total: words, estimated seconds at 175 WPM, English share and how
many numbers the section says. Then the style counts that tbd-script-qa checks: annamata per
minute, "ante" frames per minute, kadha, hearsay -anta, first-person lines, forbidden
coastal/slang forms, spellings that drift from his own (see tbd-telugu-script), sentence lengths,
and any annamata that ends two sentences in a row inside a section.

Body sections are the ones headed "## UPDATE n" (or the older "## NEWS n"). It also reads his own
shot scripts (scripts/*/shot.md), so the two can be compared line for line.

English vs Telugu: a word counts as English if it appears in English letters in his transcripts
(transcripts/ep*.md), or in tools/roman_english_words.txt, or is a number. Everything else counts
as Telugu. The last line lists the most common words counted as Telugu, so an English word that
was missed can be added to tools/roman_english_words.txt.
"""
import collections
import glob
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WPM = 175

# Roman-Telugu words that are also English dictionary words; always count them as Telugu.
TELUGU_ALWAYS = set("ante idi adi idhi adhi adhe ela kada kadha anta em enti emi oka okka ga lo ki ni "
                    "tho naa mee manam mana ee aa inka kaani kaadu ledu undi untadi annamata "
                    "annamaata ala alage".split())
ANNAMATA = r"na+\s?ma+ta"          # annamata, adannamata, Adanamaata, ivana maata
KADHA = r"\bkadh?a\b"
FIRST_PERSON = r"\b(nen|nenu|nene|naak|naaku|naakem|memu|maaku|maa|mem)\b"
# Spellings he does not use (his shot scripts, from Week-07 on) → the form he writes.
DRIFT = {r"\bvach": "occh-/vocch- (occhindi, occhesi, occhina)", r"\bvasth": "ost- (ostadi, ostai, oste)",
         r"\bayi(nd|n|p|nay)": "ai- (aindi, ainai, aipoindi, aipoinai)", r"\b(evar)?ayith": "aite / Evar aite",
         r"[a-z]sth(a|u|e)": "-st- without h (chestadi, chestunnaru, cheste)",
         r"\bkada\b": "kadha", r"\barth": "ardham", r"\bvaall?": "vallu / valla / vallaki",
         r"\bdeen": "dhini / dhinni", r"\bdaan": "dhani / dhanni / dhantlo", r"\bandar": "andharu / andharki",
         r"\btheesk|\btheesuk": "tisk- (tiskoni, tiskocchinaru)", r"\btelusu\b": "telsu",
         r"\bmeeda\b": "meedha", r"\banipist|\banipinch": "anpistundi / anpinchindi",
         r"\bchesuk": "chesk- (cheskoni, cheskondi)", r"\banukond": "ankondi", r"\bmaatram": "matram / matrame",
         r"\bbayat": "baita-", r"\bevaraith": "Evar aite"}
FORBIDDEN = [r"\bchesaru\b", r"\bchesadu\b", r"\buntundi\b", r"\bayyaru\b", r"\bguys\b", r"\bbro\b",
             r"\binsane\b", r"next level", r"\bamazing\b", r"\bawesome\b", r"game.?changer"]


def english_vocab():
    eng = set()
    for f in glob.glob(str(ROOT / "transcripts" / "ep*.md")):
        for t in re.findall(r"[A-Za-z][A-Za-z'\-\.]*", pathlib.Path(f).read_text(encoding="utf-8")):
            eng.add(t.lower().strip("."))
    extra = ROOT / "tools" / "roman_english_words.txt"
    if extra.exists():
        for line in extra.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                eng.add(line.strip().lower())
    return eng - TELUGU_ALWAYS


def main(path):
    eng = english_vocab()
    txt = pathlib.Path(path).read_text(encoding="utf-8")
    parts = txt.split("\n---\n")
    body = parts[1] if len(parts) >= 3 else txt
    sections = re.split(r"^## ", body, flags=re.M)[1:]
    total_w = total_e = 0
    unknown = collections.Counter()
    sentences = []
    twice = []
    for sec in sections:
        title = sec.splitlines()[0].split(" · ")[0]
        lines = [l for l in sec.splitlines()[1:] if l.strip() and not l.startswith(("[", "("))]
        prev = False
        for l in lines:
            cur = bool(re.search(ANNAMATA, l, flags=re.I))
            if cur and prev:
                twice.append(f"{title[:20]}: {l[:60]}")
            prev = cur
        text = re.sub(r"\[[^\]]*\]", " ", " ".join(lines))
        toks = [t.rstrip(".,:;!?") for t in re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.%,:]*", text)]
        e = 0
        for t in toks:
            tl = t.lower()
            tl = tl[:-2] if tl.endswith("'s") else tl
            if re.match(r"^[0-9]", t) or tl in eng or tl == "so":
                e += 1
            else:
                unknown[tl] += 1
        sents = [s for s in re.split(r"(?<=[\.\?!])\s+", text) if s.strip()]
        sentences += [(title, s) for s in sents]
        total_w += len(toks)
        total_e += e
        nums = len(re.findall(r"(?<![A-Za-z])[0-9][0-9,\.]*", text))
        print(f"{title[:56]:56s} {len(toks):5d} w {len(toks) / WPM * 60:5.0f} s   English {100 * e / max(len(toks), 1):3.0f}%   numbers {nums:2d}")
    if not total_w:
        sys.exit("No sections found: expected '## ' headings between the two '---' lines.")
    mins = total_w / WPM
    full = " ".join(s for _, s in sentences)

    def count(p):
        return len(re.findall(p, full, flags=re.I))

    body_s = [s for t, s in sentences if t.startswith(("NEWS", "UPDATE"))]
    hook_s = [s for t, s in sentences if t.startswith("HOOK")]
    ann = count(ANNAMATA)
    print(f"\nTOTAL {total_w} words · {mins:.1f} min at {WPM} WPM · English {100 * total_e / total_w:.1f}% (target ≈39, 30–48)")
    print(f"annamata {ann} ({ann / mins:.2f}/min, target ≈2.6) · 1 in {len(body_s) / max(ann, 1):.1f} body sentences (target ≈6)")
    print(f"'ante' {count(r'\bante\b')} ({count(r'\bante\b') / mins:.2f}/min, self-Q&A target ≈2, includes restatements)")
    print(f"kadha {count(KADHA)} ({count(KADHA) / mins:.2f}/min, target ≈1) · hearsay -anta {count(r'anta\b')} · first person {count(FIRST_PERSON)}")
    if hook_s:
        print(f"hook: annamata {sum(bool(re.search(ANNAMATA, s, flags=re.I)) for s in hook_s)} (target 0) · mean {sum(len(s.split()) for s in hook_s) / len(hook_s):.1f} words per sentence (target <10)")
    if body_s:
        print(f"body: {len(body_s)} sentences · mean {sum(len(s.split()) for s in body_s) / len(body_s):.1f} words (target 10–14)")
    bad = {p: count(p) for p in FORBIDDEN if count(p)}
    print("forbidden forms:", bad or "none")
    drift = collections.defaultdict(collections.Counter)
    for tok in re.findall(r"[A-Za-z]+", full):
        for p, h in DRIFT.items():
            if re.search(p, tok, flags=re.I):
                drift[h][tok.lower()] += 1
    print("spellings that drift from his:", "none" if not drift else "")
    for h, words in drift.items():
        print(f"   {', '.join(f'{w} ×{n}' for w, n in words.most_common(6))}  →  {h}")
    print("annamata on two lines in a row (fine only at a closer → bridge):", twice or "none")
    print("most common words counted as Telugu:", [w for w, _ in unknown.most_common(60)])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
