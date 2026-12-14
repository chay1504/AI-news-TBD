#!/usr/bin/env python3
"""
Measure the parts of the style that can be counted, from timestamped transcripts.

    python3 tools/transcript_stats.py transcripts/raw/*.json            # print report
    python3 tools/transcript_stats.py transcripts/raw/*.json --out analysis/stats.md

For each episode it reports:
  - length, word count, words per minute (WPM), and WPM per minute (the pace curve)
  - per-section time and WPM, if the section-marker table in transcripts/<ep>-<id>.md is filled in
  - script mix: share of Telugu-script tokens vs Latin (English) tokens
  - pauses: gaps between caption lines longer than 1.5 s (rough breathing/emphasis proxy)
  - the most frequent 2-, 3- and 4-word phrases (candidates for signature phrases)
Then it repeats the phrase counts across all episodes, so phrases that recur
in several episodes stand out.

Caveats:
  - YouTube auto-captions have no punctuation, so questions and exclamations cannot be counted here.
    Count those by hand from the audio or a human transcript.
  - Telugu auto-captions often write English words in Telugu script, so the script-mix figure
    understates the English share. Treat it as a lower bound.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

TELUGU = re.compile(r"[ఀ-౿]")
LATIN = re.compile(r"[A-Za-z]")
TOKEN = re.compile(r"[ఀ-౿]+|[A-Za-z][A-Za-z'\-]*|\d+(?:[.,]\d+)*")
ROW = re.compile(r"^\|\s*([^|]+?)\s*\|\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*\|\s*(\d{1,2}:\d{2}(?::\d{2})?)?\s*\|")


def ts(s: str) -> float:
    t = 0
    for p in s.split(":"):
        t = t * 60 + int(p)
    return float(t)


def mmss(x: float) -> str:
    x = int(x)
    return f"{x // 60:02d}:{x % 60:02d}"


def load_sections(md_path: Path, end_time: float) -> list:
    if not md_path.exists():
        return []
    rows = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        m = ROW.match(line)
        if m and not m.group(1).startswith("Section"):
            start = ts(m.group(2))
            end = ts(m.group(3)) if m.group(3) else None
            rows.append([m.group(1), start, end])
    rows.sort(key=lambda r: r[1])
    for i, r in enumerate(rows):  # missing end = next section's start (or video end)
        if r[2] is None:
            r[2] = rows[i + 1][1] if i + 1 < len(rows) else end_time
    return [r for r in rows if r[2] > r[1]]


def ngrams(tokens: list, n: int) -> Counter:
    return Counter(" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1))


def analyse(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    segs = data["segments"]
    end = segs[-1]["start"] + (segs[-1].get("duration") or 0)
    all_tokens, per_min = [], Counter()
    tel = lat = 0
    pauses = []
    for i, s in enumerate(segs):
        toks = TOKEN.findall(s["text"].lower())
        all_tokens += toks
        per_min[int(s["start"] // 60)] += len(toks)
        for t in toks:
            if TELUGU.search(t):
                tel += 1
            elif LATIN.search(t):
                lat += 1
        if i + 1 < len(segs):
            gap = segs[i + 1]["start"] - (s["start"] + (s.get("duration") or 0))
            if gap > 1.5:
                pauses.append((s["start"], round(gap, 1)))
    md = path.parent.parent / f"{path.stem}.md"
    sections = load_sections(md, end)
    sec_stats = []
    for name, a, b in sections:
        words = sum(len(TOKEN.findall(s["text"])) for s in segs if a <= s["start"] < b)
        sec_stats.append((name, a, b, words, words / ((b - a) / 60) if b > a else 0))
    return data, end, all_tokens, per_min, tel, lat, pauses, sec_stats


def main(argv: list) -> None:
    out = None
    if "--out" in argv:
        i = argv.index("--out"); out = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
    files = [Path(a) for a in argv]
    if not files:
        sys.exit(__doc__)
    report, cross = [], {2: Counter(), 3: Counter(), 4: Counter()}
    cross_eps = {2: {}, 3: {}, 4: {}}
    for f in files:
        data, end, toks, per_min, tel, lat, pauses, secs = analyse(f)
        mins = end / 60 if end else 1
        report += [f"## {data['episode'].upper()} — {data['video_id']}", "",
                   f"- Length **{mmss(end)}**, words **{len(toks)}**, overall **{len(toks) / mins:.0f} WPM**",
                   f"- Script mix: Telugu-script tokens **{tel}**, Latin tokens **{lat}** "
                   f"(Latin share {lat / max(tel + lat, 1):.0%}; a lower bound, see caveats)",
                   f"- Pauses > 1.5 s: **{len(pauses)}** "
                   + (f"(first few: {', '.join(f'{mmss(a)} ({g}s)' for a, g in pauses[:8])})" if pauses else ""),
                   "", "**Pace curve (words per minute, by minute):** "
                   + " · ".join(f"m{m}:{per_min[m]}" for m in sorted(per_min)), ""]
        if secs:
            report += ["| Section | Start | End | Length | Words | WPM |", "|---|---|---|---|---|---|"]
            report += [f"| {n} | {mmss(a)} | {mmss(b)} | {mmss(b - a)} | {w} | {r:.0f} |" for n, a, b, w, r in secs]
            report.append("")
        else:
            report += ["_No section markers filled in yet; per-section timing skipped._", ""]
        for n in (2, 3, 4):
            c = ngrams(toks, n)
            cross[n] += c
            for g in c:
                cross_eps[n].setdefault(g, set()).add(data["episode"])
            top = [f"`{g}` ×{k}" for g, k in c.most_common(12) if k > 1]
            report.append(f"- Top {n}-word phrases: " + (", ".join(top) or "none repeated"))
        report.append("")
    if len(files) > 1:
        report += ["## Across all episodes — phrases that recur in 2 or more episodes", ""]
        for n in (2, 3, 4):
            rows = [(g, k, len(cross_eps[n][g])) for g, k in cross[n].most_common(400)
                    if len(cross_eps[n][g]) >= 2][:20]
            report.append(f"**{n}-word:** " + (", ".join(f"`{g}` ×{k} in {e} eps" for g, k, e in rows) or "none"))
            report.append("")
    text = "# Transcript statistics\n\n" + "\n".join(report)
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(text, encoding="utf-8")
        print(f"wrote {out}")
    else:
        print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
