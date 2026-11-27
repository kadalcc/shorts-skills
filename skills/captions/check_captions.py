#!/usr/bin/env python3
"""Check an SRT or VTT caption file for reading speed, line length and time on screen.

    python3 check_captions.py captions.srt
    python3 check_captions.py captions.vtt --kids        # 17 characters a second instead of 20
    python3 check_captions.py captions.srt --follows-voice   # captions that light each word as it is said

Limits (change them with --max-cps, --max-line, --max-lines, --min-per-word):
  20 characters a second (17 for children's programmes), 42 characters a line, 2 lines:
     Netflix, English (USA) Timed Text Style Guide.
  0.3 seconds a word at least: BBC Subtitle Guidelines (160 to 180 words a minute).
Characters are counted the way subtitle tools count them: spaces and punctuation in, line breaks out.
With --follows-voice the time-a-word minimum is skipped (each line lasts as long as it takes to say),
and a fast line is reported as a fast stretch of narration, which is where the fix belongs.
Python 3 only, no packages.
"""
import argparse
import re
import statistics
import sys
from pathlib import Path

TIME = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})[,.](\d{1,3})")
TAG = re.compile(r"<[^>]*>|\{\\[^}]*\}")


def seconds(stamp):
    found = TIME.match(stamp.strip())
    if not found:
        raise ValueError(f"cannot read the time {stamp.strip()!r}")
    h, m, s, ms = found.groups()
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def cues(raw):
    for block in re.split(r"\n\s*\n", raw.replace("\r\n", "\n").replace("﻿", "")):
        lines = [l for l in block.strip().split("\n") if l.strip()]
        at = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if at is None:
            continue
        start, end = lines[at].split("-->")
        text = [TAG.sub("", l).strip() for l in lines[at + 1 :]]
        text = [t for t in text if t]
        if not text:
            continue
        try:
            yield seconds(start), seconds((end.split() or [""])[0]), text
        except ValueError as e:
            # One broken cue should not hide what is wrong with the rest of the file.
            print(f"skipped the cue at {lines[at].strip()!r}: {e}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--kids", action="store_true", help="use 17 characters a second")
    ap.add_argument("--max-cps", type=float)
    ap.add_argument("--max-line", type=int, default=42)
    ap.add_argument("--max-lines", type=int, default=2)
    ap.add_argument("--min-per-word", type=float, default=0.3)
    ap.add_argument("--follows-voice", action="store_true", help="captions light each word as it is spoken")
    a = ap.parse_args()
    max_cps = a.max_cps or (17 if a.kids else 20)

    rows, speeds, prev_end = [], [], None
    for n, (start, end, text) in enumerate(cues(Path(a.file).read_text(encoding="utf-8")), 1):
        dur = end - start
        chars = sum(len(t) for t in text) + len(text) - 1  # a line break reads as a space
        words = sum(len(t.split()) for t in text)
        cps = chars / dur if dur > 0 else float("inf")
        speeds.append(cps)
        issues = []
        if cps > max_cps:
            fix = ": the voice is fast here; slow it or say less" if a.follows_voice else ""
            issues.append(f"{cps:.1f} characters a second (limit {max_cps:g}){fix}")
        if not a.follows_voice and dur < a.min_per_word * words:
            issues.append(f"{dur:.2f} s for {words} words (at least {a.min_per_word * words:.2f} s)")
        if len(text) > a.max_lines:
            issues.append(f"{len(text)} lines (limit {a.max_lines})")
        for t in text:
            if len(t) > a.max_line:
                issues.append(f"a line of {len(t)} characters (limit {a.max_line})")
        if prev_end is not None and start < prev_end - 0.001:
            issues.append("starts before the last caption ends")
        prev_end = end
        rows.append((n, start, dur, " / ".join(text), cps, issues))

    if not rows:
        sys.exit(f"No captions found in {a.file}. Is it SRT or VTT?")
    flagged = [r for r in rows if r[5]]
    for n, start, dur, text, cps, issues in flagged:
        print(f"#{n} at {start:.2f} s, {dur:.2f} s on screen: {text}")
        for i in issues:
            print(f"    {i}")
    print(
        f"\n{len(rows)} captions, {len(flagged)} to fix. Reading speed: median {statistics.median(speeds):.1f}, "
        f"fastest {max(speeds):.1f} characters a second (limit {max_cps:g})."
    )
    sys.exit(1 if flagged else 0)


if __name__ == "__main__":
    main()
