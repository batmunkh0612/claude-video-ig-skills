"""The files of one edition: EDITION=mongol picks the Mongolian news, the world news is the default.

A script line whose spoken part is "@world" reuses that line of the world edition's take (the hook and the outro),
so a new edition's take holds only its stories.
"""

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = os.environ.get("EDITION", "world")
DIR = ROOT / "editions" / NAME
SCRIPT = DIR / "script.txt"
PASTE = DIR / "elevenlabs-paste.txt"
LINES = DIR / "lines.json"
AUDIO = ROOT / "public" / "audio" / "vo" / NAME
REUSE = "@world"


def script() -> list[tuple[int, str, str]]:
    """(line, caption, spoken text with its [tags]) for every line of the script."""
    rows = []
    for raw in SCRIPT.read_text().splitlines():
        m = re.match(r"\s*(\d+):\s*(.*)", raw)
        if m and not raw.lstrip().startswith("#"):
            caption, _, spoken = m.group(2).partition(" | ")
            rows.append((int(m.group(1)), caption.strip(), (spoken or caption).strip()))
    return rows


def reused(line: int) -> dict:
    """That line of the world edition's lines.json."""
    return next(l for l in json.loads((ROOT / "editions" / "world" / "lines.json").read_text()) if l["line"] == line)


def write_stories(stories: list[dict], path: Path = DIR / "stories.json") -> None:
    """A stories file (the edition's stories.json by default), one story per line and one picture per line under it."""
    media = lambda s: "[\n" + ",\n".join("    " + json.dumps(m, ensure_ascii=False) for m in s["media"]) + "\n  ]" if s["media"] else "[]"
    text = ",\n".join("  " + json.dumps({k: v for k, v in s.items() if k != "media"}, ensure_ascii=False)[:-1] + f', "media": {media(s)}}}' for s in stories)
    path.write_text(f"[\n{text}\n]\n")
