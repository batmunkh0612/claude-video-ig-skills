"""Check every picture's anchor `word` against the recorded lines.json, the way src/timeline.ts anchorFrames does it
(case-sensitive prefix of a caption word, each looked for at or after the previous match), so a bad anchor is found
in a second instead of when the render reaches that story.

  EDITION=mongol python3 tools/check_anchors.py

Exits 1 when an anchor is never said.
"""

import json
import sys

import edition

lines = {l["line"]: l for l in json.loads(edition.LINES.read_text())}
stories = json.loads((edition.DIR / "stories.json").read_text())
bad = 0
for s in stories:
    line = len(stories) + 1 - s["rank"]  # line 1 is the lowest rank, as in src/timeline.ts
    words = [w["text"] for w in lines[line]["words"]]
    after = 0
    for k, m in enumerate(s["media"]):
        if not m["word"]:
            continue
        i = next((i for i in range(after, len(words)) if words[i].startswith(m["word"])), -1)
        if i < 0:
            bad += 1
            print(f"#{s['rank']} media {k} {m['file']}: waits for {m['word']!r}, which line {line} never says")
        else:
            after = i
print("all anchors found" if not bad else f"{bad} anchor(s) never said")
sys.exit(1 if bad else 0)
