#!/bin/sh
# After the human gate: voice, align, render, master and check one edition, then cut its story clip.
# Usage: tools/auto_finish.sh mongol-1            uses the take you saved at public/audio/vo/mongol-1/full-take.mp3
#        tools/auto_finish.sh mongol-1 <voice-id> makes the take through the API first (spends credits)
# Alignment always costs about 150 credits. Runs on the elevenlabs_3 key.
set -eu
ed=$1
voice=${2:-}
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$HOME/.nvm/versions/node/v24.21.0/bin:/opt/homebrew/bin:$PATH"
export EDITION=$ed
take="public/audio/vo/$ed/full-take.mp3"
python3 tools/credits.py
if [ -n "$voice" ]; then
  ELEVENLABS_VOICE=$voice secret run elevenlabs_3 -- sh -c 'ELEVENLABS_API_KEY="$elevenlabs_3" uv run -q tools/tts_api.py'
fi
[ -f "$take" ] || { echo "no take at $take: save the ElevenLabs MP3 there, or pass a voice id"; exit 1; }
secret run elevenlabs_3 -- sh -c "ELEVENLABS_API_KEY=\"\$elevenlabs_3\" uv run -q tools/vo_mn.py $take"
python3 tools/check_anchors.py
sh tools/render.sh "$ed"
sh tools/master.sh "out/$ed.mov" "out/$ed-master.mp4" 3.0
uv run tools/check_master.py "out/$ed-master.mp4" "out/$ed.mov"
sh tools/story.sh "$ed"
