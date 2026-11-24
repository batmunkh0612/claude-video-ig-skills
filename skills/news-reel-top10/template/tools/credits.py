"""Write the edition's elevenlabs-paste.txt from its script.txt and say what a take of it costs: the API bills every
character sent, [tags] and blank lines included. With the key in the environment it also prints the credits left,
which costs nothing.

  EDITION=mongol python3 tools/credits.py
  EDITION=mongol secret exec -- python3 tools/credits.py
"""

import json
import os
import subprocess
from datetime import datetime

import edition

ALIGN = 150  # credits the forced alignment of a full take cost so far

text = "\n\n".join(spoken for _, _, spoken in edition.script() if spoken != edition.REUSE)
edition.PASTE.write_text(text + "\n")
print(f"{edition.PASTE.relative_to(edition.ROOT)}: {len(text)} characters; a take costs about {len(text)} credits and its alignment about {ALIGN}")
key = os.environ.get("ELEVENLABS_API_KEY")
if key:
    # curl, since the macOS system Python's SSL fails here; the key goes in on stdin, so no process list shows it
    out = subprocess.run(["curl", "-s", "-H", "@-", "https://api.elevenlabs.io/v1/user/subscription"], input=f"xi-api-key: {key}\n",
                         capture_output=True, text=True, check=True).stdout
    s = json.loads(out)
    if "character_limit" not in s:
        raise SystemExit(f"no balance in the answer: {out[:200]}")
    left = s["character_limit"] - s["character_count"]
    need = len(text) + ALIGN
    reset = datetime.fromtimestamp(s.get("next_character_count_reset_unix") or 0).strftime("%Y-%m-%d")
    print(f"plan {s.get('tier')}: {left} credits left until {reset}; " + ("enough" if left >= need else f"{need - left} short"))
