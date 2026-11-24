#!/usr/bin/env python3
import argparse
import json
import os
import plistlib
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
AITV = Path.home() / "Library" / "Application Support" / "aitv"
JOBS = AITV / "jobs"
LABEL = "mn.aitv.ig-publish"
PLIST = Path.home() / "Library" / "LaunchAgents" / f"{LABEL}.plist"
SECRET = Path.home() / ".local" / "bin" / "secret"
UB = ZoneInfo("Asia/Ulaanbaatar")


def first(folder, *names):
    for name in names:
        if (folder / name).exists():
            return folder / name
    sys.exit(f"none of {names} in {folder}")


def seconds(path):
    probe = shutil.which("ffprobe") or "/opt/homebrew/bin/ffprobe"
    out = subprocess.run([probe, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return round(float(out.strip()), 2)


def install_runner():
    (AITV / "bin").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "tools" / "ig_publish.py", AITV / "bin" / "ig_publish.py")
    plist = plistlib.dumps({
        "Label": LABEL,
        "ProgramArguments": ["/usr/bin/caffeinate", "-i", str(SECRET), "run", "IG_TOKEN", "--", sys.executable, str(AITV / "bin" / "ig_publish.py"), "run"],
        "StartInterval": 60,
        "RunAtLoad": True,
        "EnvironmentVariables": {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin"},
        "StandardOutPath": str(AITV / "launchd.out"),
        "StandardErrorPath": str(AITV / "launchd.err"),
    })
    domain = f"gui/{os.getuid()}"
    loaded = subprocess.run(["launchctl", "print", f"{domain}/{LABEL}"], capture_output=True).returncode == 0
    changed = not PLIST.exists() or PLIST.read_bytes() != plist
    if changed:
        PLIST.parent.mkdir(parents=True, exist_ok=True)
        PLIST.write_bytes(plist)
        if loaded:
            subprocess.run(["launchctl", "bootout", f"{domain}/{LABEL}"], capture_output=True)
    if changed or not loaded:
        subprocess.run(["launchctl", "bootstrap", domain, str(PLIST)], check=True)


def main():
    parser = argparse.ArgumentParser(description="Queue a news-reel edition for publishing from this Mac (Ulaanbaatar time)")
    parser.add_argument("edition")
    parser.add_argument("when", help='"YYYY-MM-DD HH:MM" in Ulaanbaatar time, or "now"')
    parser.add_argument("--dry-run", action="store_true", help="check token and files under launchd without posting")
    args = parser.parse_args()

    moment = datetime.now(UB) if args.when == "now" else datetime.strptime(args.when, "%Y-%m-%d %H:%M").replace(tzinfo=UB)
    edition_dir = ROOT / "editions" / args.edition
    out = ROOT / "out"
    job_dir = JOBS / (f"_dryrun-{args.edition}" if args.dry_run else args.edition)
    if (job_dir / "job.json").exists():
        previous = json.loads((job_dir / "job.json").read_text(encoding="utf-8"))
        if previous.get("status") in ("published", "done", "running") and not args.dry_run:
            sys.exit(f"{args.edition} is already {previous['status']}: {previous.get('permalink', '')}")

    job_dir.mkdir(parents=True, exist_ok=True)
    reel = first(out, f"{args.edition}-post.mp4", f"{args.edition}-master.mp4")
    shutil.copy2(reel, job_dir / "reel.mp4")
    story = out / f"{args.edition}-story.mp4"
    if story.exists():
        shutil.copy2(story, job_dir / "story.mp4")
    shutil.copy2(first(edition_dir, "caption.v2.txt", "caption.txt"), job_dir / "caption.txt")

    job = {"edition": args.edition, "at": moment.isoformat(timespec="minutes"), "status": "queued", "attempts": 0,
           "reel_source": reel.name, "reel_seconds": seconds(job_dir / "reel.mp4")}
    if (job_dir / "story.mp4").exists():
        job["story_seconds"] = seconds(job_dir / "story.mp4")
    if args.dry_run:
        job["dry_run"] = True
    (job_dir / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")

    install_runner()
    if args.when == "now":
        subprocess.run(["launchctl", "kickstart", f"gui/{os.getuid()}/{LABEL}"], check=True)
    print(f"{args.edition} queued for {job['at']} from {reel.name}; {LABEL} checks every minute while this Mac is awake")


if __name__ == "__main__":
    main()
