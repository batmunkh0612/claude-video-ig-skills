"""Write the edition's lines.json with estimated timings from its script.txt, so the video can be built and checked
before the voice-over exists (no audio files; tools/vo_mn.py replaces it with the real take). Lines spoken as
"@world" take the world edition's recorded line.

  EDITION=mongol python3 tools/placeholder_lines.py
"""

import json

import edition

PER_WORD = 0.36  # seconds, about the pace of the Mongolian ElevenLabs takes so far


def main() -> None:
    # a line already recorded with the same caption keeps its take, such as the world hook and outro other editions reuse
    old = {l["line"]: l for l in json.loads(edition.LINES.read_text())} if edition.LINES.exists() else {}
    lines, kept = [], 0
    for n, caption, spoken in edition.script():
        if spoken == edition.REUSE:
            lines.append(edition.reused(n))
            continue
        if old.get(n, {}).get("file") and old[n]["caption"] == caption:
            lines.append(old[n])
            kept += 1
            continue
        words, t = [], 0.08
        for w in caption.split():
            d = PER_WORD * max(0.6, min(1.8, len(w) / 6))
            words.append({"text": w, "start": round(t, 3), "end": round(t + d, 3)})
            t += d
        lines.append({"line": n, "file": "", "caption": caption, "duration": round(t + 0.25, 3), "words": words})
    edition.LINES.write_text(json.dumps(lines, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(lines)} lines, {kept} of them kept from the recorded take, {sum(l['duration'] for l in lines):.1f} s of speech")


if __name__ == "__main__":
    main()
