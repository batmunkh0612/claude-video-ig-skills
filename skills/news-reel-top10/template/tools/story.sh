#!/bin/sh
set -eu
ed=${1:?usage: sh tools/story.sh <edition>}
props="--props={\"edition\":\"$ed\"}"
card="out/$ed-story-end.png"
frames=$(npx remotion compositions src/index.ts "$props" 2>/dev/null | awk '$1 == "StoryEnd" {print $4}')
[ -n "$frames" ] || { echo "remotion lists no StoryEnd composition for $ed"; exit 1; }
end=$(awk "BEGIN {print $frames / 30}")
npx remotion still src/index.ts StoryEnd "$card" "$props"
ffmpeg -hide_banner -loglevel error -y -i "out/$ed-master.mp4" -loop 1 -framerate 30 -i "$card" \
  -filter_complex "[1:v]format=rgba,fade=in:st=$(awk "BEGIN {print $end - 3}"):d=0.3:alpha=1,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[card];[0:v][card]overlay=format=yuv420[v]" \
  -map "[v]" -map 0:a -af "afade=t=out:st=$(awk "BEGIN {print $end - 0.2}"):d=0.2" \
  -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$end" "out/$ed-story.mp4"
rm "$card"
echo "out/$ed-story.mp4: $end s"
