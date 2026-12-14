#!/usr/bin/env python3
"""
Fetch or import timestamped transcripts for the Weekly AI Updates series.

YouTube blocks transcript requests from cloud servers. Run this on your
own laptop or desktop, then commit the files it writes.

    pip install youtube-transcript-api
    python3 tools/fetch_transcripts.py              # all videos listed in VIDEOS
    python3 tools/fetch_transcripts.py ep04         # only one episode

If YouTube blocks your network too, use the manual route instead:
  1. Open the video on YouTube, click "...more", then "Show transcript".
  2. Select all the transcript text and copy it into a file such as
     transcripts/paste/ep04.txt. Lines look like "0:12" then the text,
     or "0:12 text" on one line.
  3. Run:  python3 tools/fetch_transcripts.py --from-paste transcripts/paste/ep04.txt ep04

If you already have YouTube caption files in json3 format (e.g. saved with yt-dlp
--sub-format json3), import them, keeping word-level timings:
    python3 tools/fetch_transcripts.py --from-json3 <file.json3> ep04

Outputs, per episode:
  transcripts/raw/<ep>-<id>.json   [{start, duration, text, words}]  (machine-readable, exact captions)
  transcripts/asr/<ep>-<id>.md     [mm:ss] text lines, exactly as captioned (never edit)
The reading copy transcripts/<ep>-<id>.md (English words restored to Latin script,
section markers filled in) is made from the asr copy; see skills/tbd-transcript-ingest.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "transcripts" / "raw"
OUT = ROOT / "transcripts" / "asr"

# Keep in sync with transcripts/videos.md
VIDEOS = {
    "ep01": "vxVUjNy6WoY",
    "ep02": "1JSTYuxi6So",
    "ep03": "46SM18Yg9Ms",
    "ep04": "o3XhPd5DrvI",
    "ep05a": "GJSzwIRg6II",
    "ep05b": "ehr5slC3yZ0",
    "ep06": "vvVu4jzGXDw",
}

# Prefer human captions, then auto-generated; Telugu first, then English, then Hindi.
LANG_PREFERENCE = ["te", "en", "en-IN", "hi"]


def fmt_ts(seconds: float) -> str:
    s = int(seconds)
    h, rem = divmod(s, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def parse_ts(ts: str) -> float:
    parts = [int(p) for p in ts.strip().split(":")]
    total = 0
    for p in parts:
        total = total * 60 + p
    return float(total)


def write_outputs(ep: str, vid: str, segments: list, source: str, lang: str) -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    stem = f"{ep}-{vid}"
    (RAW / f"{stem}.json").write_text(
        json.dumps({"episode": ep, "video_id": vid, "source": source, "language": lang,
                    "segments": segments}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    end = segments[-1]["start"] + segments[-1].get("duration", 0) if segments else 0
    lines = [
        f"# {ep.upper()} — https://youtu.be/{vid}",
        "",
        f"- Source: {source} | Caption language: {lang} | Length: {fmt_ts(end)} | Lines: {len(segments)}",
        "- Exact captions, unedited. The reading copy with English words restored and",
        "  section markers is transcripts/" + stem + ".md (see skills/tbd-transcript-ingest/SKILL.md).",
        "",
        "## Transcript",
        "",
    ]
    for seg in segments:
        text = re.sub(r"\s+", " ", seg["text"]).strip()
        if text:
            lines.append(f"[{fmt_ts(seg['start'])}] {text}")
    (OUT / f"{stem}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  wrote transcripts/asr/{stem}.md and transcripts/raw/{stem}.json ({len(segments)} lines)")


def fetch(ep: str, vid: str) -> None:
    from youtube_transcript_api import YouTubeTranscriptApi  # imported lazily

    api = YouTubeTranscriptApi()
    tlist = api.list(vid)
    available = [(t.language_code, t.is_generated) for t in tlist]
    print(f"{ep} {vid}: available {available}")
    chosen = None
    for want_generated in (False, True):
        for lang in LANG_PREFERENCE:
            for t in tlist:
                if t.language_code == lang and t.is_generated == want_generated:
                    chosen = t
                    break
            if chosen:
                break
        if chosen:
            break
    if chosen is None:
        chosen = next(iter(tlist))
    fetched = chosen.fetch()
    segments = [{"start": round(s.start, 2), "duration": round(s.duration, 2), "text": s.text}
                for s in fetched]
    kind = "auto-generated" if chosen.is_generated else "manual"
    write_outputs(ep, vid, segments, f"youtube-transcript-api ({kind})", chosen.language_code)


def from_paste(path: str, ep: str) -> None:
    """Parse YouTube's 'Show transcript' panel text (timestamp on its own line or inline)."""
    vid = VIDEOS[ep]
    raw = Path(path).read_text(encoding="utf-8").splitlines()
    ts_only = re.compile(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s*$")
    ts_inline = re.compile(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s+(.*\S)\s*$")
    segments, cur_start, buf = [], None, []

    def flush():
        if cur_start is not None and buf:
            segments.append({"start": cur_start, "duration": 0.0, "text": " ".join(buf)})

    for line in raw:
        if not line.strip():
            continue
        m_only, m_in = ts_only.match(line), ts_inline.match(line)
        if m_only:
            flush(); cur_start, buf = parse_ts(m_only.group(1)), []
        elif m_in:
            flush(); cur_start, buf = parse_ts(m_in.group(1)), [m_in.group(2)]
        elif cur_start is not None and not re.fullmatch(r"\d+ (seconds?|minutes?)(, \d+ seconds?)?", line.strip()):
            buf.append(line.strip())
    flush()
    for a, b in zip(segments, segments[1:]):
        a["duration"] = round(b["start"] - a["start"], 2)
    if not segments:
        sys.exit(f"No timestamped lines found in {path}")
    write_outputs(ep, vid, segments, "manual paste from YouTube 'Show transcript'", "as pasted")


def from_json3(path: str, ep: str) -> None:
    """Import a YouTube json3 caption file (auto or manual), keeping word-level offsets."""
    vid = VIDEOS[ep]
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    segments = []
    for ev in data.get("events", []):
        segs = ev.get("segs")
        if not segs:
            continue
        text = "".join(s.get("utf8", "") for s in segs)
        if not text.strip():
            continue  # line-break append events
        start = ev["tStartMs"] / 1000
        words = [[round((ev["tStartMs"] + s.get("tOffsetMs", 0)) / 1000, 2), s.get("utf8", "").strip()]
                 for s in segs if s.get("utf8", "").strip()]
        segments.append({"start": round(start, 2), "duration": round(ev.get("dDurationMs", 0) / 1000, 2),
                         "text": text.replace("\n", " "), "words": words})
    for a, b in zip(segments, segments[1:]):  # rolling captions overlap; end each line where the next starts
        a["duration"] = round(min(a["duration"], b["start"] - a["start"]), 2)
    if not segments:
        sys.exit(f"No caption lines found in {path}")
    asr = "auto-generated" if any("acAsrConf" in s for ev in data.get("events", []) for s in ev.get("segs", []) or []) else "manual"
    write_outputs(ep, vid, segments, f"YouTube captions json3 ({asr})", Path(path).suffixes[0].lstrip(".") if len(Path(path).suffixes) > 1 else "?")


def main(argv: list) -> None:
    if argv and argv[0] == "--from-json3":
        if len(argv) != 3 or argv[2] not in VIDEOS:
            sys.exit("usage: fetch_transcripts.py --from-json3 <file.json3> <ep id, e.g. ep04>")
        from_json3(argv[1], argv[2])
        return
    if argv and argv[0] == "--from-paste":
        if len(argv) != 3 or argv[2] not in VIDEOS:
            sys.exit("usage: fetch_transcripts.py --from-paste <file.txt> <ep id, e.g. ep04>")
        from_paste(argv[1], argv[2])
        return
    targets = argv or list(VIDEOS)
    failed = []
    for ep in targets:
        if ep not in VIDEOS:
            sys.exit(f"unknown episode {ep}; choose from {', '.join(VIDEOS)}")
        try:
            fetch(ep, VIDEOS[ep])
        except Exception as e:  # keep going for the other videos
            print(f"{ep}: FAILED — {type(e).__name__}: {str(e).splitlines()[0] if str(e) else ''}")
            failed.append(ep)
    if failed:
        print(f"\nFailed: {', '.join(failed)}. Use the --from-paste route for these (see top of file).")


if __name__ == "__main__":
    main(sys.argv[1:])
