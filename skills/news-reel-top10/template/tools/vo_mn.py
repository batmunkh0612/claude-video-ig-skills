# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///
"""Cut the Mongolian voice-over (one ElevenLabs take of the whole script) into lines with word timings.

  secret exec -- uv run tools/vo_mn.py public/audio/vo/world/full-take.mp3
  EDITION=mongol secret exec -- uv run tools/vo_mn.py public/audio/vo/mongol/full-take.mp3

Reads the edition's script.txt ("N: caption | spoken text with [tags]"), force-aligns the spoken text to the take
with the ElevenLabs forced-alignment API, cuts each line between the pauses into public/audio/vo/<edition>/line-XX.wav
and writes the edition's lines.json, with the timings on the caption words. A line spoken as "@world" is taken from
the world edition instead. The aligner's answer is kept next to the take (full-take.align.json), so cutting the same
take again makes no API call.
"""

import json
import os
import re
import subprocess
import sys
import wave
from array import array
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from align import align  # noqa: E402
import edition  # noqa: E402

LEAD, TAIL = 0.08, 0.25  # seconds kept before the first word and after the last one
RATE = 44100


def script() -> list[tuple[int, str, str]]:
    """(line, caption, spoken words without the [tags]) of every line the take holds; reused lines are left out."""
    return [(n, caption, " ".join(re.sub(r"\[[^\]]*\]", " ", spoken).replace('"', "").split()))
            for n, caption, spoken in edition.script() if spoken != edition.REUSE]


def onsets(take: Path) -> list[tuple[float, float]]:
    """(start, speech onset) of the start of the take and of every pause quieter than -50 dB for 0.1 s or more. The
    onset is the first 20 ms after the pause that reaches -35 dB, so a breath before the next word does not count."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(take), "-af", "silencedetect=n=-50dB:d=0.1", "-f", "null", "-"],
                         capture_output=True, text=True, check=True).stderr
    pcm = array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", str(take), "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"],
                                    capture_output=True, check=True).stdout)
    floor = (32768 * 10 ** (-35 / 20)) ** 2 * int(0.02 * RATE)

    def onset(t: float) -> float:
        while t < len(pcm) / RATE and sum(v * v for v in pcm[int(t * RATE):int(t * RATE) + int(0.02 * RATE)]) < floor:
            t += 0.005
        return t

    pauses = zip(map(float, re.findall(r"silence_start: (\S+)", log)), map(float, re.findall(r"silence_end: (\S+)", log)))
    return [(s0, onset(s1)) for s0, s1 in [(0.0, 0.0), *pauses]]


def alignment(take: Path, text: str) -> list[dict]:
    cache = take.with_suffix(".align.json")
    if not cache.exists() or cache.stat().st_mtime < take.stat().st_mtime:
        with take.open("rb") as f:
            r = requests.post("https://api.elevenlabs.io/v1/forced-alignment", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                              files={"file": (take.name, f, "audio/mpeg")}, data={"text": text}, timeout=300)
        r.raise_for_status()
        cache.write_text(r.text)
    return [w for w in json.loads(cache.read_text())["words"] if w["text"].strip()]


def main(take: Path) -> None:
    rows = script()
    heard = alignment(take, "\n".join(s for _, _, s in rows))
    counts = [len(s.split()) for _, _, s in rows]
    assert len(heard) == sum(counts), f"aligned {len(heard)} words, script has {sum(counts)}"
    # the aligner can start the word after a pause much too late (0.36 s on a spelled-out WNBA), so the lines are cut
    # around the measured onsets, and a word that the aligner starts over 0.1 s after its onset is moved to it
    before = {}
    for s0, t in onsets(take):
        i = next((i for i, w in enumerate(heard) if w["start"] > s0), len(heard))
        if i < len(heard) and abs(heard[i]["start"] - t) < 0.5:
            before[i] = (s0, t)
            if heard[i]["start"] - t > 0.1:
                heard[i]["start"] = t

    def gap(i: int) -> tuple[float, float]:
        """The silence before word i: the measured pause, else the space between the aligned words."""
        if i in before:
            return before[i]
        if i == 0:
            return 0.0, 0.0
        if i == len(heard):
            return heard[-1]["end"], heard[-1]["end"] + 2 * TAIL
        return heard[i - 1]["end"], heard[i]["start"]

    out_dir = edition.AUDIO
    out_dir.mkdir(parents=True, exist_ok=True)
    lines, first = [], 0
    for (k, caption, _), n in zip(rows, counts):
        words = heard[first:first + n]
        a = max(gap(first)[1] - LEAD, sum(gap(first)) / 2)
        b = min(gap(first + n)[0] + TAIL, sum(gap(first + n)) / 2)
        first += n
        wav = out_dir / f"line-{k:02d}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(take), "-af",
                        f"atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,areverse,afade=t=in:d=0.04,areverse",
                        "-ar", str(RATE), str(wav)], check=True)
        with wave.open(str(wav)) as w:
            duration = w.getnframes() / w.getframerate()
        rel = [{"word": w["text"], "start": round(w["start"] - a, 3), "end": round(w["end"] - a, 3)} for w in words]
        lines.append({"line": k, "file": f"audio/vo/{edition.NAME}/{wav.name}", "caption": caption, "duration": round(duration, 3),
                      "words": align(caption, rel)})
    lines += [edition.reused(n) for n, _, spoken in edition.script() if spoken == edition.REUSE]
    lines.sort(key=lambda l: l["line"])
    edition.LINES.write_text(json.dumps(lines, ensure_ascii=False, indent=2) + "\n")
    for line in lines:
        print(f"{line['line']:2d} {line['duration']:5.2f}s  " + " ".join(f"{w['text']}@{w['start']:.2f}" for w in line["words"]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
