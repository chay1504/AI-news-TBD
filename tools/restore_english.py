#!/usr/bin/env python3
"""
Make the reading copy of a transcript: the exact YouTube captions, with every English
word he spoke turned back into English letters. Telugu words stay in Telugu script.

YouTube's Telugu speech recognition writes English words in Telugu letters
(గాయస్ = guys, అప్డేట్స్ = updates). The word map transcripts/te-en-wordmap.json lists
each such caption word and its restored form. This tool only swaps whole words through
that map. It never adds, drops or reorders words, so the reading copy stays word-for-word
faithful to the captions.

    python3 tools/restore_english.py                    # every transcript in transcripts/asr/
    python3 tools/restore_english.py ep04-o3XhPd5DrvI   # one episode

Writes transcripts/<ep>-<id>.md. If that file already has a filled-in section-marker
table, the table is kept and only the transcript body is regenerated.
The map file also lists reviewed_telugu: caption words checked and found to be Telugu.
Words in neither list (new words from a new episode) are listed at the end for review.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASR = ROOT / "transcripts" / "asr"
OUT = ROOT / "transcripts"
MAP = ROOT / "transcripts" / "te-en-wordmap.json"
PHRASE_FIXES = []  # [regex, replacement] pairs from the map file, for names split across two words
EDGE = re.compile(r"^([\"'(\[]*)(.*?)([.,?!\"')\]:;]*)$")
TELUGU = re.compile(r"[ఀ-౿]")

MARKERS = """## Section markers

| Section | Start | End | Note |
|---------|-------|-----|------|
| HOOK (cold open) | 00:00 | | |
| INTRO (greeting, series framing) | | | |
| NEWS 1 — <topic> | | | |
| OUTRO / CTA | | | |
"""


def restore_line(text: str, wmap: dict, telugu: set, unknown: Counter) -> str:
    out = []
    for tok in text.split():
        lead, core, trail = EDGE.match(tok).groups()
        if core in wmap:
            core = wmap[core]
        elif TELUGU.search(core) and core not in telugu:
            unknown[core] += 1
        out.append(lead + core + trail)
    line = " ".join(out)
    for pattern, repl in PHRASE_FIXES:
        line = re.sub(pattern, repl, line)
    return line


def main(argv: list) -> None:
    data = json.loads(MAP.read_text(encoding="utf-8"))
    wmap, telugu = data["map"], set(data.get("reviewed_telugu", []))
    PHRASE_FIXES[:] = data.get("phrase_fixes", [])
    files = [ASR / f"{a}.md" for a in argv] if argv else sorted(ASR.glob("ep*.md"))
    unknown = Counter()
    for f in files:
        lines = f.read_text(encoding="utf-8").splitlines()
        body_start = lines.index("## Transcript")
        header = lines[:body_start]
        body = []
        for line in lines[body_start + 1:]:
            m = re.match(r"^(\[\d{1,2}:\d{2}(?::\d{2})?\]) (.*)$", line)
            body.append(f"{m.group(1)} {restore_line(m.group(2), wmap, telugu, unknown)}" if m else line)
        target = OUT / f.name
        markers = MARKERS
        if target.exists():  # keep a filled-in marker table
            old = target.read_text(encoding="utf-8")
            m = re.search(r"## Section markers\n.*?(?=\n## Transcript)", old, re.S)
            if m:
                markers = m.group(0).rstrip() + "\n"
        title = header[0]
        meta = [l for l in header[1:] if l.startswith("- Source")]
        text = "\n".join([
            title, "",
            *meta,
            "- Reading copy: the captions word for word, with English words restored to English letters",
            f"  through transcripts/te-en-wordmap.json. Exact captions: transcripts/asr/{f.name}",
            "", markers, "## Transcript", *body,
        ]) + "\n"
        target.write_text(text, encoding="utf-8")
        print(f"wrote transcripts/{f.name}")
    if unknown:
        print(f"\n{len(unknown)} new Telugu-script words were never reviewed (kept as they are). Add them to the"
              " map (English) or to reviewed_telugu (Telugu). Most frequent:")
        print(", ".join(f"{w}×{c}" for w, c in unknown.most_common(40)))


if __name__ == "__main__":
    main(sys.argv[1:])
