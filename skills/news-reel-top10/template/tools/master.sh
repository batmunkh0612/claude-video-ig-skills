#!/bin/sh
# Two-pass loudness normalisation of the rendered reel to -14 LUFS (what Reels plays back at). The -2 dBTP ceiling
# leaves room for the AAC encode, which overshoots by about 0.6 dB (more on a bright voice, so a -3 dB limiter
# catches the few peaks loudnorm lets through), so the file stays under -1 dBTP.
# The input is Remotion's PCM .mov: an AAC render plays the audio 42.7 ms late, so the AAC is written here. Its JPEG
# frames come out with the BT.601 matrix under a BT.709 tag, so the picture is converted to real BT.709 here too.
# Usage: tools/master.sh out/world.mov out/world-master.mp4 [width]
# width scales the side signal (1 = as rendered); the centred voice is untouched, music and panned effects open up.
set -eu
in=$1
out=$2
width=${3:-1}
target="I=-14:TP=-2:LRA=11"
stats=$(ffmpeg -hide_banner -i "$in" -af "extrastereo=m=$width,loudnorm=$target:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
get() { printf '%s' "$stats" | sed -n "s/.*\"$1\" : \"\(.*\)\".*/\1/p"; }
ffmpeg -hide_banner -loglevel error -y -i "$in" -vf "colorspace=all=bt709:ispace=bt470bg:iprimaries=bt709:itrc=bt709:irange=tv:range=tv" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest \
  -af "extrastereo=m=$width,loudnorm=$target:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true,alimiter=limit=0.708:level=false:attack=1:release=50:latency=true,asetpts=N/SR/TB" \
  "$out"
