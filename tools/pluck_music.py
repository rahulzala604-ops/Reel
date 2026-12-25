#!/usr/bin/env python3
"""A quiet, sneaky plucked-string bed made from numbers: original, free, no licence questions.

  python3 tools/pluck_music.py 29 projects/NN_name/audio/music.wav [--seed 3]

The seed changes the tune, so every short can have its own. Use it as "music" in shots.json.
"""
import argparse
import wave

import numpy as np

RATE = 44100


def pluck(freq, seconds, rng, soft):
    n, size = int(RATE * seconds), int(RATE / freq)
    ring = np.convolve(rng.uniform(-1, 1, size), np.ones(soft) / soft, "same")
    out = np.empty(n)
    for start in range(0, n, size):                      # a string: each round trip is a bit duller and quieter
        part = min(size, n - start)
        out[start:start + part] = ring[:part]
        ring = .988 * .5 * (ring + np.roll(ring, 1))
    return out * np.exp(-np.arange(n) / RATE * 5) * np.minimum(1, (n - np.arange(n)) / 800)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("seconds", type=float)
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    beat = 60 / 104 / 2                                  # eighth notes
    mix = np.zeros(int(RATE * (a.seconds + 3)))
    scale = [0, 3, 5, 7, 10, 12, 15]                     # minor pentatonic
    tune = [rng.choice(scale) if rng.random() < p else None for p in (.9, .3, .6, .5, .8, .3, .7, .4) * 2]
    roots = [0, 0, -4, -2]
    for i in range(int(a.seconds / beat)):
        at, root = int(i * beat * RATE), roots[i // 8 % 4]
        notes = []
        if i % 4 == 0:
            notes.append((110 * 2 ** ((root + (7 if i % 8 else 0)) / 12), .5, 14))
        if tune[i % 16] is not None:
            notes.append((440 * 2 ** (tune[i % 16] / 12), .3, 5))
        for freq, loud, soft in notes:
            s = pluck(freq, .9, rng, soft)
            mix[at:at + len(s)] += s / np.abs(s).max() * loud
    mix = mix[:int(RATE * a.seconds)]
    mix[-RATE:] *= np.linspace(1, 0, RATE)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((mix / np.abs(mix).max() * .7 * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    main()
