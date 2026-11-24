# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///
"""Make the voice-over take through the ElevenLabs API (uses credits).

  secret exec -- uv run tools/tts_api.py
  EDITION=mongol secret exec -- uv run tools/tts_api.py

Sends the edition's elevenlabs-paste.txt as one Eleven v4 take and saves public/audio/vo/<edition>/full-take.mp3. The free plan's API refuses
library voices such as Russ (402), so this uses the premade voice Brian with the settings of the Russ take.
"""

import os

import requests

import edition

VOICE = os.environ.get("ELEVENLABS_VOICE", "nPczCjzI2devNBz1zQrb")  # Brian, premade, unless another premade voice is named

text = edition.PASTE.read_text().strip()
if text != "\n\n".join(s for _, _, s in edition.script() if s != edition.REUSE).strip():
    raise SystemExit("elevenlabs-paste.txt does not match script.txt: run tools/credits.py, which rewrites it and prints the cost")

r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", params={"output_format": "mp3_44100_128"},
                  headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}, timeout=600, json={
                      "text": text, "model_id": "eleven_v4", "language_code": "mn",
                      "voice_settings": {"stability": 1.0, "similarity_boost": 1.0, "speed": 1.1}})
if not r.ok:
    raise SystemExit(f"{r.status_code}: {r.text[:300]}")
edition.AUDIO.mkdir(parents=True, exist_ok=True)
out = edition.AUDIO / "full-take.mp3"
out.write_bytes(r.content)
print(f"saved {out.relative_to(edition.ROOT)} ({len(r.content)} bytes)")
