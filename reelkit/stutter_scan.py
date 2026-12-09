"""List voiced stretches between whisper words (likely stutters, 'eh', restarts) in one take.

Usage: stutter_scan.py <wav> <words.json> [min_gap]
Prints one JSON line per candidate: [from, to, rms_db, word_before, word_after] in source seconds.
Check each by ear (or a short re-transcribe), then put the real ones in edit.json "drop".
"""
import json
import re
import subprocess
import sys


def rms(wav, a, b):
    err = subprocess.run(["ffmpeg", "-ss", f"{a}", "-t", f"{b - a}", "-i", wav, "-af", "astats=metadata=0", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"RMS level dB: (-?[\d.]+|-inf)", err)
    return float(m[-1]) if m and m[-1] != "-inf" else -99.0


def main():
    wav, words = sys.argv[1], json.load(open(sys.argv[2]))
    min_gap = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
    for p, n in zip(words, words[1:]):
        a, b = p[2], n[1]
        if b - a >= min_gap:
            r = rms(wav, a + 0.04, b - 0.04)
            if r > -34:
                print(json.dumps([round(a, 2), round(b, 2), round(r, 1), p[0], n[0]], ensure_ascii=False))


if __name__ == "__main__":
    main()
