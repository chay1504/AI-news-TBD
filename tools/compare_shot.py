#!/usr/bin/env python3
"""Compare the script we sent (te.md) with the script he actually shot (shot.md).

Usage:
    python3 tools/compare_shot.py scripts/YYYY-MM-DD-week-NN/te.md scripts/YYYY-MM-DD-week-NN/shot.md

Both files use "## " headings between the two "---" lines and one sentence per line (see
skills/tbd-feedback-loop). Each of his lines is matched to the closest line anywhere in ours, after
both are reduced to a rough sound skeleton, so his spelling (occhindi, chestadi, kadha) does not
count as a change:

    kept    his line is ours, respelled or lightly trimmed   (similarity >= 0.72)
    edited  his line is clearly built on one of ours         (0.50 to 0.72)
    new     his own line                                       (below 0.50)

Then the other way: each of our lines with no match in his script was dropped.
Prints, per section of his script, which of our sections it drew from, and the share of his words
that were kept, edited or new. The "kept + edited" share by words is the number to watch from week
to week: it should rise as the skills learn his edits.
"""
import difflib
import pathlib
import re
import sys

KEPT, EDITED = 0.72, 0.50


def sections(path):
    txt = pathlib.Path(path).read_text(encoding="utf-8")
    parts = txt.split("\n---\n")
    body = parts[1] if len(parts) >= 3 else txt
    out = []
    for sec in re.split(r"^## ", body, flags=re.M)[1:]:
        title = sec.splitlines()[0].split(" · ")[0].strip()
        lines = [l.strip() for l in sec.splitlines()[1:]
                 if l.strip() and not l.strip().startswith(("[", "(", "#", "-"))]
        out.append((title, lines))
    return out


def skeleton(s):
    s = s.lower()
    s = re.sub(r"\[[^\]]*\]", " ", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = s.replace("h", "")
    s = re.sub(r"(.)\1+", r"\1", s)
    for a, b in (("vac", "oc"), ("vas", "os"), ("ayi", "ai"), ("artam", "ardam"), ("tes", "tis"),
                 ("anuk", "ank"), ("cesuk", "cesk"), ("anip", "anp"), ("maatr", "matr")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def best(line, pool):
    k = skeleton(line)
    top = (0.0, None)
    for title, other in pool:
        r = difflib.SequenceMatcher(None, k, skeleton(other), autojunk=False).ratio()
        if r > top[0]:
            top = (r, (title, other))
    return top


def short(title):
    m = re.match(r"(NEWS|UPDATE)\s+(\d+)", title)
    return f"{m.group(1)[0]}{m.group(2)}" if m else title.split()[0]


def main(ours_path, his_path):
    ours = sections(ours_path)
    his = sections(his_path)
    our_lines = [(t, l) for t, ls in ours for l in ls]
    his_lines = [(t, l) for t, ls in his for l in ls]
    tot = {"kept": 0, "edited": 0, "new": 0}
    new_lines = []
    print(f"{'his section':48s} {'words':>5s}  kept edited  new   drew on")
    for title, lines in his:
        c = {"kept": 0, "edited": 0, "new": 0}
        src = {}
        for l in lines:
            r, m = best(l, our_lines)
            w = len(l.split())
            kind = "kept" if r >= KEPT else "edited" if r >= EDITED else "new"
            c[kind] += w
            if kind == "new":
                new_lines.append((title, l))
            else:
                src[short(m[0])] = src.get(short(m[0]), 0) + w
        words = sum(c.values()) or 1
        for k in tot:
            tot[k] += c[k]
        drew = ", ".join(k for k, _ in sorted(src.items(), key=lambda x: -x[1])[:3]) or "nothing of ours"
        print(f"{title[:48]:48s} {words:5d}  {100 * c['kept'] / words:3.0f}% {100 * c['edited'] / words:5.0f}% "
              f"{100 * c['new'] / words:4.0f}%   {drew}")
    all_w = sum(tot.values()) or 1
    print(f"\nHIS SCRIPT {all_w} words: kept {100 * tot['kept'] / all_w:.0f}% · edited {100 * tot['edited'] / all_w:.0f}% "
          f"· new {100 * tot['new'] / all_w:.0f}%  → kept + edited {100 * (tot['kept'] + tot['edited']) / all_w:.0f}%")

    print("\nOUR SECTIONS: share of our words he used (kept or edited), the rest was dropped")
    for title, lines in ours:
        used = sum(len(l.split()) for l in lines if best(l, his_lines)[0] >= EDITED)
        words = sum(len(l.split()) for l in lines) or 1
        print(f"  {title[:60]:60s} {words:5d} w   used {100 * used / words:3.0f}%")

    print("\nHIS NEW LINES (his own additions; read these for the feedback log)")
    for title, l in new_lines:
        print(f"  [{short(title)}] {l}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
