#!/bin/sh
# The daily cycle up to the human gate: find news (no AI), write and fact-check the set (any AI, tools/llm.py), find
# and frame free pictures (no AI), write the post texts, render silent previews. Spends no ElevenLabs credits.
# Usage: tools/auto_daily.sh mongol   (or world). launchd runs it every morning (tools/news-reel.plist).
# Then read research/auto/<date>/<kind>-review.md, watch out/<kind>-N-preview-noVO.mp4, and run tools/auto_finish.sh.
set -eu
kind=${1:-mongol}
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$HOME/.nvm/versions/node/v24.21.0/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
day=$(TZ=Asia/Ulaanbaatar date +%Y-%m-%d)
mkdir -p "research/auto/$day" out
exec >>"out/auto-$kind-$day.log" 2>&1
echo "== $(date) auto_daily $kind"
note() { osascript -e "display notification \"$1\" with title \"News reel\"" 2>/dev/null || true; }
trap 'note "$kind: алдаа гарлаа, out/auto-$kind-$day.log"' EXIT

prev=$(sed -n 's/.*"asOf": "\([0-9.]*\).*/\1/p' "editions/$kind-1/edition.json" | tr . -)
arch="archive/$kind-${prev:-old}"
if [ ! -d "$arch" ]; then
  mkdir -p "$arch/editions" "$arch/photos" "$arch/photos-src" "$arch/vo" "$arch/out"
  for n in 1 2 3; do
    ed=$kind-$n
    cp -R "editions/$ed" "$arch/editions/"
    [ -d "public/photos/$ed" ] && mv "public/photos/$ed" "$arch/photos/"
    [ -d "photos-src/$ed" ] && mv "photos-src/$ed" "$arch/photos-src/"
    [ -d "public/audio/vo/$ed" ] && mv "public/audio/vo/$ed" "$arch/vo/"
    for f in out/$ed.mov out/$ed-master.mp4 out/$ed-preview-noVO.mp4 out/$ed-story.mp4 out/published/$ed.json; do [ -f "$f" ] && mv "$f" "$arch/out/"; done
  done
  echo "archived the previous set to $arch"
fi

uv run -q tools/find_news.py "$kind"
if [ "${LLM:-gemini}" = gemini ]; then secret run gemini_api_key -- uv run -q tools/auto_script.py "$kind"; else uv run -q tools/auto_script.py "$kind"; fi
for n in 1 2 3; do
  ed=$kind-$n
  export EDITION=$ed
  uv run -q tools/find_photos.py
  uv run -q tools/frame_photos.py
  python3 tools/placeholder_lines.py
  python3 tools/check_anchors.py
  python3 tools/credits.py
  python3 tools/post_texts.py
  sh tools/render.sh "$ed"
  ffmpeg -v error -y -i "out/$ed.mov" -an -c:v copy "out/$ed-preview-noVO.mp4"
done
trap - EXIT
note "$kind: 3 видео бэлэн. review.md-г шалгаад auto_finish ажиллуул."
open "research/auto/$day/$kind-review.md" out/"$kind"-1-preview-noVO.mp4 2>/dev/null || true
echo "== $(date) done"
