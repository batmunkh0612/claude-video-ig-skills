#!/bin/sh
# Render the picture in two halves, so only one half's frames sit on disk at a time (a whole reel's JPEG frames take
# about 4 GB), join them, and add the sound, rendered once on its own.
# Usage: tools/render.sh world   or   tools/render.sh mongol
set -eu
ed=${1:-world}
half=2000
picture="--codec=h264 --crf=18 --pixel-format=yuv420p --color-space=bt709 --image-format=jpeg --jpeg-quality=95 --muted --concurrency=4 --timeout=120000"
props="--props={\"edition\":\"$ed\"}"
tmp="out/$ed-parts"
mkdir -p "$tmp"
total=$(npx remotion compositions src/index.ts "$props" 2>/dev/null | awk '$1 == "NewsTop10" {print $4}')
[ "$total" -gt $((half + 30)) ] || half=$((total / 2))  # a five-story reel is shorter than one half
npx remotion render src/index.ts NewsTop10 "$tmp/a.mp4" $picture "$props" --frames=0-$((half - 1))
npx remotion render src/index.ts NewsTop10 "$tmp/b.mp4" $picture "$props" --frames=$half-
npx remotion render src/index.ts NewsTop10 "$tmp/sound.wav" --codec=wav "$props"
printf "file '%s'\nfile '%s'\n" "$PWD/$tmp/a.mp4" "$PWD/$tmp/b.mp4" > "$tmp/parts.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$tmp/parts.txt" -i "$tmp/sound.wav" -map 0:v -map 1:a -c:v copy -c:a pcm_s16le "out/$ed.mov"
rm -r "$tmp"
