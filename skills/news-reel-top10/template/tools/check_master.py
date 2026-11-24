# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Check a master before it goes out: its streams, frames, loudness and black frames, and, against the raw render,
the audio lag and the colour conversion.

  uv run tools/check_master.py out/world-master.mp4 out/world.mov

Prints one line per check and exits 1 when any check fails.
"""

import json
import re
import subprocess
import sys

import numpy as np

W, H, FPS = 1080, 1920, 30
fails = []


def check(ok: bool, text: str) -> None:
    print(("ok    " if ok else "FAIL  ") + text)
    if not ok:
        fails.append(text)


def run(*cmd: str) -> bytes:
    return subprocess.run(cmd, capture_output=True, check=True).stdout


def streams(path: str) -> tuple[dict, dict | None]:
    info = json.loads(run("ffprobe", "-v", "error", "-count_packets", "-show_entries",
                          "stream=codec_type,codec_name,pix_fmt,color_space,color_primaries,color_transfer,sample_rate,duration,nb_read_packets",
                          "-of", "json", path))["streams"]
    return next(s for s in info if s["codec_type"] == "video"), next((s for s in info if s["codec_type"] == "audio"), None)


def frame(path: str, t: float, matrix: str = "bt709") -> np.ndarray:
    raw = run("ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-vf",
              f"scale=in_color_matrix={matrix}:in_range=tv:out_range=pc,format=rgb24", "-f", "rawvideo", "-")
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.int16)


def pcm(path: str) -> np.ndarray:
    a = np.frombuffer(run("ffmpeg", "-v", "error", "-i", path, "-t", "60", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"), np.int16).astype(np.float32)
    return a - a.mean()


def main(master: str, raw: str | None) -> None:
    v, a = streams(master)
    n = int(v["nb_read_packets"])
    check(v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p", f"video {v['codec_name']} {v['pix_fmt']}")
    tags = [v.get(k, "none") for k in ("color_space", "color_primaries", "color_transfer")]
    check(tags == ["bt709"] * 3, "colour tags " + "/".join(tags))
    check(bool(a) and a["codec_name"] == "aac" and a["sample_rate"] == "48000", f"audio {a and a['codec_name']} {a and a['sample_rate']} Hz")
    check(bool(a) and abs(float(a["duration"]) - n / FPS) < 0.1, f"{n} frames ({n / FPS:.2f} s), audio {a and float(a['duration']):.2f} s")

    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", master, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    summary = log[log.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1))
    peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary).group(1))
    check(-15 <= lufs <= -13, f"loudness {lufs} LUFS (Reels plays at -14)")
    check(peak <= -1, f"true peak {peak} dBFS (ceiling -1)")

    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", master, "-an", "-vf", "blackdetect=d=0.03:pix_th=0.1", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    black = re.findall(r"black_start:(\S+) black_end:(\S+)", log)
    check(not black, "no black frames" if not black else "black frames at " + ", ".join(f"{float(s):.2f}-{float(e):.2f} s" for s, e in black))

    # the wipe's colour panel covers the whole screen on the first frame of every story not about deaths; read as the
    # BT.709 the file is tagged with, it must come out in its theme colour. Remotion's JPEG frames hold BT.601 colour
    # under that tag, which master.sh converts, and a missed conversion puts a saturated colour 10 or more off
    small = np.frombuffer(run("ffmpeg", "-v", "error", "-i", master, "-an", "-vf", "scale=27:48:flags=area,format=rgb24", "-f", "rawvideo", "-"), np.uint8)
    mid = small.reshape(-1, 48, 27, 3)[:, 16:32, 8:19].astype(np.float32)
    flat = np.flatnonzero((mid.std(axis=(1, 2)).max(axis=1) < 1.5) & (mid.mean(axis=(1, 2, 3)) > 30))
    theme = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in re.findall(r"'#([0-9a-fA-F]{6})'", open("src/theme.ts").read())]
    errors = []
    for i in flat[np.linspace(0, len(flat) - 1, min(3, len(flat))).astype(int)] if len(flat) else []:
        got = frame(master, max(0, i - 0.25) / FPS)[900:1020, 480:600].reshape(-1, 3).mean(axis=0)
        want = min(theme, key=lambda c: float(np.abs(got - c).max()))
        errors.append(f"frame {i}: {'%02x%02x%02x' % tuple(round(v) for v in got)} for {'%02x%02x%02x' % want}")
        errors[-1] += "" if np.abs(got - want).max() < 7 else " (off)"
    check(bool(errors) and not any(e.endswith("(off)") for e in errors), "colour panels " + ("; ".join(errors) or "not found"))

    if not raw:
        print("      no raw render given: audio lag and colour not checked")
        return
    rv, ra = streams(raw)
    check(int(rv["nb_read_packets"]) == n, f"raw render has {rv['nb_read_packets']} frames")
    # the earlier broken join of the two halves gave 66 s of picture under 137 s of sound
    check(bool(ra) and abs(float(ra["duration"]) - n / FPS) < 0.1, f"raw render's sound runs {ra and float(ra['duration']):.2f} s")

    x, y = pcm(raw), pcm(master)
    k = min(len(x), len(y))
    c = np.fft.irfft(np.fft.rfft(y[:k], 2 * k) * np.conj(np.fft.rfft(x[:k], 2 * k)))
    lag = int(np.argmax(np.concatenate([c[-400:], c[:400]]))) - 400
    check(lag == 0, f"audio lag {lag} samples at 8 kHz against the raw render (an AAC render from Remotion is 341 late)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    sys.exit(1 if fails else 0)
