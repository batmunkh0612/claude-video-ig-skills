"""Word timings for the caption words from the words the aligner heard, for tools/vo_mn.py.

Caption words are diffed against the heard words. Matching words take their heard times; a run that differs ("1,363"
heard as "мянга гурван зуун жаран гурван") takes the span of the heard run, by index when the counts agree and shared
out by character length when they don't.
"""

import difflib
import re


def norm(word: str) -> str:
    # letters of any script, so Mongolian Cyrillic words still compare
    return re.sub(r"[\W_]+", "", word.lower())


def spread(words: list[str], start: float, end: float) -> list[dict]:
    total = sum(len(w) for w in words)
    out, t = [], start
    for w in words:
        d = (end - start) * len(w) / total
        out.append({"text": w, "start": round(t, 3), "end": round(t + d, 3)})
        t += d
    return out


def align(caption: str, heard: list[dict]) -> list[dict]:
    words = caption.split()
    diff = difflib.SequenceMatcher(a=[norm(w) for w in words], b=[norm(h["word"]) for h in heard], autojunk=False)
    out = []
    for _, i1, i2, j1, j2 in diff.get_opcodes():
        if i1 == i2:
            continue
        if i2 - i1 == j2 - j1:
            out += [{"text": w, "start": h["start"], "end": h["end"]} for w, h in zip(words[i1:i2], heard[j1:j2])]
        elif j1 < j2:
            out += spread(words[i1:i2], heard[j1]["start"], heard[j2 - 1]["end"])
        else:
            # not heard at all: squeeze into the gap where it should have been
            out += spread(words[i1:i2], heard[j1 - 1]["end"] if j1 else heard[0]["start"], heard[j1]["start"] if j1 < len(heard) else heard[-1]["end"])
    return out


if __name__ == "__main__":
    heard = lambda *ws: [{"word": w, "start": i, "end": i + 1} for i, w in enumerate(ws)]
    assert [w["start"] for w in align("a bb", heard("a", "bb"))] == [0, 1]
    assert [w["start"] for w in align("six-digit code", heard("6-digit", "code"))] == [0, 1]
    assert [w["start"] for w in align("say UNICTRL. now", heard("say", "Uni", "Control.", "now"))] == [0, 1, 3]
    assert align("aa bb", [{"word": "aabb", "start": 0, "end": 3}])[1]["start"] == 1.5
    print("align ok")
