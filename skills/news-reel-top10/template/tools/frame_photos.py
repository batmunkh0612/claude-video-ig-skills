# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Frame every photo of an edition for a full 9:16 screen.

  EDITION=mongol uv run tools/frame_photos.py [stories.json]

Reads each photo's full-size original from photos-src/<edition>/<name>.jpg, finds the faces (tools/facelm.swift,
compiled on first use), and writes public/<file> at 1440x2560: the largest face centred and 44% down the frame,
between the headline and the captions, zooming in up to 1.6x when the face sits too high; a photo without a face
keeps its centre. A photo's "frame" overrides any of that: "cx" and "cy" are the point to frame, as fractions of the
original ("cy" 0.5 by default), "z" a zoom and "ty" where the point goes down the frame; "blur" is a radius that makes
brand names unreadable. The photo's focus becomes the face, which the slow zoom keeps still.
"""

import functools
import io
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageCms, ImageFilter, ImageOps

import edition

W_OUT, H_OUT, TY = 1440, 2560, 0.44
SRC = edition.ROOT / "photos-src" / edition.NAME
FACELM = edition.ROOT / "tools" / ".bin" / "facelm"


@functools.cache
def facelm() -> Path | None:
    """Apple's Vision face finder, compiled on first use; None where there is no Swift compiler (Linux, Windows)."""
    if not FACELM.exists():
        FACELM.parent.mkdir(exist_ok=True)
        try:
            subprocess.run(["swiftc", "-O", "-o", str(FACELM), str(FACELM.parent.parent / "facelm.swift")], check=True)
        except (OSError, subprocess.CalledProcessError):
            print('no face finder (tools/facelm.swift needs swiftc): photos keep their centre or their "frame"', file=sys.stderr)
            return None
    return FACELM


def faces(path: Path) -> list[list[float]]:
    if not facelm():
        return []
    out = subprocess.run([str(FACELM), str(path)], capture_output=True, text=True, check=True).stdout
    return [f["bbox"] for f in json.loads(out)[0]["faces"]]


def frame(name: str, over: dict) -> str:
    im = Image.open(SRC / f"{name}.jpg")
    if im.getexif().get(0x0112, 1) in range(2, 9):  # a camera's rotate-on-display flag: turn the original upright
        upright = ImageOps.exif_transpose(im)  # once, so the crop and the face finder both see it the right way up
        upright.save(SRC / f"{name}.jpg", quality=95, icc_profile=im.info.get("icc_profile"), exif=upright.info.get("exif", b""))
        im = Image.open(SRC / f"{name}.jpg")
    icc = im.info.get("icc_profile")
    if icc:  # a Display P3 or Adobe RGB original read as sRGB comes out washed out
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"), outputMode="RGB")
    im = im.convert("RGB")
    w, h = im.size
    ch0, cw0 = (h, h * 9 / 16) if w / h >= 9 / 16 else (w * 16 / 9, w)
    big = [b for b in faces(SRC / f"{name}.jpg") if b[3] >= 0.05 * h]
    if "cx" in over or "cy" in over:
        fx, fy, z, ty = over.get("cx", 0.5) * w, over.get("cy", 0.5) * h, 1.0, 0.5
    elif big:
        x, y, bw, bh = max(big, key=lambda b: b[2] * b[3])
        fx, fy, ty = x + bw / 2, y + bh / 2, TY
        z = min(max(1.0, min(1.6, ch0 / 1500)), max(1.0, TY * ch0 / fy))
    else:
        fx, fy, z, ty = w / 2, h / 2, 1.0, 0.5
    z, ty = over.get("z", z), over.get("ty", ty)
    ch, cw = ch0 / z, cw0 / z
    top, left = min(max(fy - ty * ch, 0), h - ch), min(max(fx - cw / 2, 0), w - cw)
    out = im.crop((round(left), round(top), round(left + cw), round(top + ch))).resize((W_OUT, H_OUT), Image.LANCZOS)
    if over.get("blur"):
        out = out.filter(ImageFilter.GaussianBlur(over["blur"]))
    dest = edition.ROOT / "public" / file_of[name]
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.save(dest, quality=90)
    print(f"{name}: zoom {z:.2f}, {'upscaled' if ch < 1920 else 'sharp'} ({round(ch)} px of the original per screen height)")
    return f"{100 * (fx - left) / cw:.0f}% {100 * (fy - top) / ch:.0f}%"


path = Path(sys.argv[1]) if len(sys.argv) > 1 else edition.DIR / "stories.json"
stories = json.loads(path.read_text())
file_of = {Path(m["file"]).stem: m["file"] for s in stories for m in s["media"] if m["file"].endswith(".jpg")}
focus = {}
for s in stories:
    for m in s["media"]:
        name = Path(m["file"]).stem
        if name in file_of and (SRC / f"{name}.jpg").exists():
            if name not in focus:
                focus[name] = frame(name, m.get("frame") or {})
            m["focus"] = focus[name]
edition.write_stories(stories, path)
missing = sorted(n for n in file_of if n not in focus)
print(f"framed {len(focus)} of {len(file_of)} photos" + (f"; no original in {SRC.relative_to(edition.ROOT)}/ for {', '.join(missing)}" if missing else ""))
