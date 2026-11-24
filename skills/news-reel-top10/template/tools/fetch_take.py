# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///
"""Fetch the voice-over take from the ElevenLabs history (read-only, no credits).

  secret exec -- uv run tools/fetch_take.py        # list recent takes and how well each matches the paste file
  secret exec -- uv run tools/fetch_take.py <id>   # save that take as public/audio/vo/<edition>/full-take.mp3

EDITION=mongol in front picks the Mongolian edition's paste file and folder.
"""

import difflib
import os
import sys
from datetime import datetime
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import edition  # noqa: E402

API = "https://api.elevenlabs.io/v1/history"
HEAD = {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}


def get(url: str, **kw) -> requests.Response:
    r = requests.get(url, headers=HEAD, timeout=120, **kw)
    if not r.ok:
        sys.exit(f"{r.status_code}: {r.text[:300]}")
    return r


def main() -> None:
    if len(sys.argv) > 1:
        edition.AUDIO.mkdir(parents=True, exist_ok=True)
        out = edition.AUDIO / "full-take.mp3"
        out.write_bytes(get(f"{API}/{sys.argv[1]}/audio").content)
        print(f"saved {out.relative_to(edition.ROOT)} ({out.stat().st_size} bytes)")
        return
    paste = " ".join(edition.PASTE.read_text().split())
    for h in get(API, params={"page_size": 10}).json()["history"]:
        text = " ".join((h.get("text") or " ".join(d.get("text", "") for d in h.get("dialogue") or [])).split())
        match = difflib.SequenceMatcher(None, paste, text, autojunk=False).ratio()
        when = datetime.fromtimestamp(h["date_unix"]).strftime("%m-%d %H:%M")
        print(f"{h['history_item_id']}  {when}  {h.get('voice_name')}  {h.get('model_id')}  {len(text)} chars  match {match:.1%}")
        if 0.8 < match < 1:
            a, b = paste.split(), text.split()
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                if op != "equal":
                    print(f"    {op}: {' '.join(a[i1:i2])!r} -> {' '.join(b[j1:j2])!r}")


if __name__ == "__main__":
    main()
