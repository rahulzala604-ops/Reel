#!/usr/bin/env python3
"""Short 1-3 word captions (fact-short style), timed from the finished voice lines. No API, no AI model.

Reads the lines file and the reel's shots.json, writes cues.txt for tools/assemble_reel.py.

Lines file, one row per voice line (the Hindi column is what the voice speaks):
  NN|हिंदी टेक्स्ट|Roman Hinglish caption
A shot uses line NN when its "voice" file name starts with NN (audio/01_narr.mp3 -> 01).

Usage:
  python3 tools/short_captions.py projects/NN_name/voice_lines.txt projects/NN_name/shots.json [-o cues.txt]

How the timing works: a comma or full stop in the caption is snapped to the real pause in the
audio; between two pauses each word gets time by its number of letters. Checked against whisper
word times: Piper Hindi, 242 words: half within 0.05 s, 90% within 0.13 s; ElevenLabs narrator with
dramatic pauses, 37 words: half within 0.14 s, 90% within 0.31 s. Fix a late one by hand in cues.txt.
Write numbers as words ("teen litre", not "3 litre"); digits are only guessed.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PAUSE = 0.25        # seconds a comma takes when no real silence is found near it
MAX_WORDS, MAX_CHARS = 3, 15


def ffmpeg_silences(audio):
    """(duration, [(start, end), ...]) of the pauses in a voice file."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(audio), "-af",
                        "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", p.stderr)
    if p.returncode or not m:
        sys.exit(f"cannot read voice file {audio}")
    dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    starts = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", p.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", p.stderr)]
    return dur, list(zip(starts, ends + [dur] * (len(starts) - len(ends))))


def weight(word):
    return max(1, len(re.sub(r"\W", "", word)) + 3 * len(re.findall(r"\d", word)))


def split_phrases(words):
    phrases, cur = [], []
    for w in words:
        cur.append(w)
        if w[-1] in ",.?!…":
            phrases.append(cur)
            cur = []
    return phrases + ([cur] if cur else [])


def word_times(text, dur, silences):
    """[(word, start, end)] for one voice line."""
    phrases = split_phrases(text.split())
    lead = silences[0][1] if silences and silences[0][0] <= 0.02 else 0.0
    tail = silences[-1][0] if silences and silences[-1][1] >= dur - 0.06 else dur
    inner = [s for s in silences if s[0] > lead and s[1] < tail]
    total = sum(weight(w) for p in phrases for w in p)
    rate = max(0.01, (tail - lead - PAUSE * (len(phrases) - 1)) / total)

    spans, start = [], lead
    for i, p in enumerate(phrases):
        end = start + rate * sum(weight(w) for w in p)
        nxt = end + PAUSE
        if i == len(phrases) - 1:
            end = nxt = tail
        else:
            near = [s for s in inner if s[0] > start and abs((s[0] + s[1]) / 2 - (end + PAUSE / 2)) < 0.7]
            if near:                               # snap to the real pause
                end, nxt = min(near, key=lambda s: abs((s[0] + s[1]) / 2 - (end + PAUSE / 2)))
        spans.append((p, start, max(end, start + 0.05)))
        start = nxt
        left = sum(weight(w) for q in phrases[i + 1:] for w in q)
        if left:                                   # re-spread what is left
            rate = max(0.01, (tail - start - PAUSE * (len(phrases) - i - 2)) / left)

    out = []
    for p, a, b in spans:
        r, t = (b - a) / sum(weight(w) for w in p), a
        for w in p:
            out.append((w, t, t + r * weight(w)))
            t += r * weight(w)
    return out


def chunk(phrase):
    """Best split of one phrase into groups of 1-3 words, about 10 letters each."""
    n = len(phrase)
    best = [(0, None)] + [(float("inf"), None)] * n
    for j in range(1, n + 1):
        for i in range(max(0, j - MAX_WORDS), j):
            size = len(" ".join(w[0] for w in phrase[i:j]))
            cost = best[i][0] + (size - 10) ** 2 + (400 if size > MAX_CHARS and j - i > 1 else 0)
            if cost < best[j][0]:
                best[j] = (cost, i)
    groups, j = [], n
    while j:
        i = best[j][1]
        groups.insert(0, phrase[i:j])
        j = i
    return groups


def stamp(t):
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lines")
    ap.add_argument("shots")
    ap.add_argument("-o", "--output", help="default: cues.txt next to shots.json")
    a = ap.parse_args()

    text = {}
    for row in Path(a.lines).read_text(encoding="utf-8").splitlines():
        if row.strip() and not row.startswith("#"):
            cols = [c.strip() for c in row.split("|")]
            if len(cols) < 3 or not cols[2]:
                sys.exit(f"no Roman caption column in: {row}")
            text[cols[0]] = cols[2]

    base = Path(a.shots).resolve().parent
    shots = json.loads(Path(a.shots).read_text(encoding="utf-8"))["shots"]
    cues, offset, used = [], 0.0, set()
    for shot in shots:
        num = re.match(r"\d+", Path(shot.get("voice") or "").name)
        if num and num[0] in text:
            dur, silences = ffmpeg_silences(base / shot["voice"])
            if dur > shot["duration"] + 0.05:
                sys.exit(f"voice {shot['voice']} is {dur:.2f}s but its shot is only {shot['duration']}s")
            words = word_times(text[num[0]], dur, silences)
            i = 0
            for p in split_phrases(text[num[0]].split()):
                for g in chunk(words[i:i + len(p)]):
                    label = " ".join(w[0] for w in g).rstrip(",.…")
                    cues.append([offset + g[0][1], offset + g[-1][2], label])
                i += len(p)
            used.add(num[0])
        offset += shot["duration"]
    if not cues:
        sys.exit("no shot has a voice file whose name starts with a line number from the lines file")

    # hold each caption up to the next one, but not through a long silence
    for cue, nxt in zip(cues, cues[1:] + [[offset, offset, ""]]):
        cue[1] = min(cue[1] + 0.35, nxt[0])
    out = Path(a.output) if a.output else base / "cues.txt"
    out.write_text("".join(f"{stamp(s)} --> {stamp(e)} {t}\n" for s, e, t in cues), encoding="utf-8")
    missing = sorted(set(text) - used)
    print(f"{out}  {len(cues)} captions, {sum(len(c[2].split()) for c in cues) / len(cues):.1f} words each"
          + (f"  (lines without a shot: {', '.join(missing)})" if missing else ""))


if __name__ == "__main__":
    main()
