"""Crop every clip of an edition to the 1080x1920 screen at its focus, so the render decodes small frames.

  EDITION=mongol python3 tools/frame_clips.py [stories.json]

A clip that is not 1080x1920 is scaled to cover the screen, cropped where its focus says (the CSS object-position of
the subject, "50% 50%" when it has none) and re-encoded in place; its focus becomes "50% 50%". A clip not in public/ yet
is left as it is and listed at the end, since the render would leave it out.
"""

import json
import subprocess
import sys
from pathlib import Path

import edition

path = Path(sys.argv[1]) if len(sys.argv) > 1 else edition.DIR / "stories.json"
stories = json.loads(path.read_text())
done, missing = set(), []
for s in stories:
    for m in s["media"]:
        if not m["file"].endswith(".mp4"):
            continue
        clip = edition.ROOT / "public" / m["file"]
        if not clip.exists():  # not found yet: keeps its focus for when it comes, and the render leaves it out
            missing.append(m["file"])
            continue
        if m["file"] not in done:
            w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(clip)],
                                           capture_output=True, text=True, check=True).stdout.split()[0].split(","))  # first line: some sources repeat it
            if (w, h) != (1080, 1920):
                px, py = (float(v.strip("%")) / 100 for v in m.get("focus", "50% 50%").split())
                tmp = clip.with_suffix(".tmp.mp4")
                vf = f"scale=w=1080:h=1920:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{px}:(ih-1920)*{py},setsar=1,format=yuv420p"
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(clip), "-map", "0:v:0", "-an", "-map_metadata", "-1", "-vf", vf, "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                                "-g", "30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", str(tmp)], check=True)
                tmp.replace(clip)
                print(f"{m['file']}: {w}x{h} cropped at {m.get('focus', '50% 50%')}")
            done.add(m["file"])
        m["focus"] = "50% 50%"
edition.write_stories(stories, path)
print(f"{len(done)} clips ready" + (f"; not in public/: {', '.join(dict.fromkeys(missing))}" if missing else ""))
