#!/usr/bin/env python3
import argparse
import contextlib
import json
import os
import re
import socket
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

IG_USER = os.environ["IG_USER_ID"]
API = "https://graph.facebook.com/v23.0"
AITV = Path.home() / "Library" / "Application Support" / "aitv"
JOBS = AITV / "jobs"
LOG = AITV / "publish.log"
POLL_SECONDS = 10
READY_TIMEOUT = 600
STALE_SECONDS = 20 * 60
MAX_ATTEMPTS = 3
WAIT_AHEAD = 10 * 60
MIN_GAP = 6 * 3600
RESUMABLE_MAX_SECONDS = 30
TUNNEL_START_TIMEOUT = 60
TUNNEL_PATTERN = re.compile(r"https://[a-z0-9-]+\.trycloudflare\.com")
CLOUDFLARED = next((p for p in ("/opt/homebrew/bin/cloudflared", "/usr/local/bin/cloudflared") if Path(p).exists()), None)
FINAL = ("done", "published", "stalled")


def log(event, **data):
    line = {"t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "event": event, **data}
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(line, ensure_ascii=False) + "\n")
    print(json.dumps(line, ensure_ascii=False), flush=True)
    if event in ("job.done", "job.failed", "job.stalled"):
        notify(event, data)


def notify(event, data):
    title = {"job.done": "Instagram: нийтлэгдлээ", "job.failed": "Instagram: амжилтгүй", "job.stalled": "Instagram: гацсан"}[event]
    text = f"{data.get('edition', '')} {data.get('permalink') or data.get('error') or ''}"[:200]
    script = f"display notification {json.dumps(text)} with title {json.dumps(title)} sound name \"Glass\""
    subprocess.run(["osascript", "-e", script], capture_output=True)


def curl_json(cmd):
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0:
        raise RuntimeError(f"curl failed: {run.stderr.strip()[:200]}")
    try:
        return json.loads(run.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"non-JSON reply: {run.stdout[:200]}")


def api(method, path, token, **params):
    cmd = ["curl", "-sS", "-X", method, f"{API}/{path}", "-H", f"Authorization: Bearer {token}"]
    if method == "GET":
        cmd.insert(1, "-G")
    for key, value in params.items():
        cmd += ["--data-urlencode", f"{key}={value}"]
    data = curl_json(cmd)
    if "error" in data:
        err = data["error"]
        raise RuntimeError(f"graph error {err.get('code')}/{err.get('error_subcode')}: {err.get('message')}")
    return data


def wait_ready(container_id, token):
    started = time.time()
    while time.time() - started < READY_TIMEOUT:
        data = api("GET", container_id, token, fields="status_code,status")
        code = data.get("status_code")
        if code == "FINISHED":
            return
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {code}: {data.get('status')}")
        time.sleep(POLL_SECONDS)
    raise RuntimeError("container not ready within timeout")


def http_status(url):
    run = subprocess.run(["curl", "-s", "-o", "/dev/null", "-I", "-w", "%{http_code}", url], capture_output=True, text=True)
    return run.stdout.strip()


@contextlib.contextmanager
def tunnel(folder, name):
    if not CLOUDFLARED:
        raise RuntimeError("cloudflared not installed: brew install cloudflared")
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
    relay_log = AITV / "cloudflared.log"
    server = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "--directory", str(folder)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with relay_log.open("w") as sink:
        relay = subprocess.Popen(
            [CLOUDFLARED, "tunnel", "--no-autoupdate", "--url", f"http://127.0.0.1:{port}"],
            stdout=sink, stderr=sink)
    try:
        base = None
        deadline = time.time() + TUNNEL_START_TIMEOUT
        while time.time() < deadline and not base:
            match = TUNNEL_PATTERN.search(relay_log.read_text(errors="replace"))
            base = match.group(0) if match else None
            if not base:
                time.sleep(1)
        while base and time.time() < deadline + 60 and http_status(f"{base}/{name}") != "200":
            time.sleep(3)
        if not base or http_status(f"{base}/{name}") != "200":
            raise RuntimeError(f"tunnel did not come up: {base}")
        log("tunnel.up", base=base)
        yield f"{base}/{name}"
    finally:
        for process in (relay, server):
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
        log("tunnel.down")


def media_container(token, folder, name, seconds, **params):
    if seconds > RESUMABLE_MAX_SECONDS:
        with tunnel(folder, name) as url:
            container = api("POST", f"{IG_USER}/media", token, video_url=url, **params)["id"]
            log("container", name=name, id=container, transport="url")
            wait_ready(container, token)
        return container
    return upload_container(token, folder / name, **params)


def upload_container(token, path, **params):
    container = api("POST", f"{IG_USER}/media", token, upload_type="resumable", **params)
    log("container", name=path.name, id=container["id"], transport="resumable")
    reply = curl_json([
        "curl", "-sS", "-X", "POST", container["uri"],
        "-H", f"Authorization: OAuth {token}",
        "-H", "offset: 0",
        "-H", f"file_size: {path.stat().st_size}",
        "--data-binary", f"@{path}",
    ])
    if not reply.get("success"):
        raise RuntimeError(f"upload failed: {json.dumps(reply)[:200]}")
    wait_ready(container["id"], token)
    return container["id"]


def read_job(folder):
    return json.loads((folder / "job.json").read_text(encoding="utf-8"))


def write_job(folder, job):
    (folder / "job.json").write_text(json.dumps(job, ensure_ascii=False, indent=1), encoding="utf-8")


def publish(folder, job, token):
    caption = (folder / "caption.txt").read_text(encoding="utf-8").strip()
    log("reel.start", edition=job["edition"])
    container = media_container(
        token,
        folder,
        "reel.mp4",
        job.get("reel_seconds", RESUMABLE_MAX_SECONDS + 1),
        media_type="REELS",
        caption=caption,
        share_to_feed="true",
        thumb_offset=str(job.get("thumb_ms", 1500)),
        audio_name=job.get("audio_name", "AI TV"),
    )
    media_id = api("POST", f"{IG_USER}/media_publish", token, creation_id=container)["id"]
    info = api("GET", media_id, token, fields="permalink,timestamp")
    job.update(status="published", media_id=media_id, permalink=info.get("permalink"),
               published_at=info.get("timestamp"))
    write_job(folder, job)
    log("reel.published", edition=job["edition"], media_id=media_id, permalink=job["permalink"])

    story = folder / "story.mp4"
    if story.exists():
        try:
            story_container = media_container(
                token, folder, "story.mp4", job.get("story_seconds", RESUMABLE_MAX_SECONDS + 1), media_type="STORIES")
            job["story_id"] = api("POST", f"{IG_USER}/media_publish", token, creation_id=story_container)["id"]
        except RuntimeError as error:
            job["story_error"] = str(error)

    job["status"] = "done"
    write_job(folder, job)
    for name in ("reel.mp4", "story.mp4"):
        (folder / name).unlink(missing_ok=True)
    log("job.done", edition=job["edition"], permalink=job["permalink"], story_id=job.get("story_id"))


def dry_run(folder, job, token):
    username = api("GET", IG_USER, token, fields="username")["username"]
    readable = all((folder / name).is_file() for name in ("reel.mp4", "caption.txt"))
    container = media_container(token, folder, "reel.mp4", job.get("reel_seconds", RESUMABLE_MAX_SECONDS + 1), media_type="REELS")
    result = {"username": username, "files_readable": readable, "container_finished_unpublished": container}
    job.update(status="done", dry_run_result=result)
    write_job(folder, job)
    for name in ("reel.mp4", "story.mp4"):
        (folder / name).unlink(missing_ok=True)
    log("job.dry_run", edition=job["edition"], **result)


def queued():
    folders = [path.parent for path in JOBS.glob("*/job.json")] if JOBS.exists() else []
    return sorted(folders, key=lambda folder: read_job(folder)["at"])


def wait_for_next():
    pending = [read_job(folder) for folder in queued()]
    gaps = [datetime.fromisoformat(job["at"]).timestamp() - time.time()
            for job in pending if job.get("status", "queued") not in FINAL]
    wait = min((gap for gap in gaps if 0 < gap <= WAIT_AHEAD), default=0)
    if wait:
        log("wait", seconds=round(wait))
        time.sleep(wait)


def last_published():
    stamps = [
        datetime.fromisoformat(job["published_at"].replace("+0000", "+00:00")).timestamp()
        for job in map(read_job, queued()) if job.get("published_at")
    ]
    return max(stamps, default=0)


def run(token):
    wait_for_next()
    now = time.time()
    if now - last_published() < MIN_GAP:
        return
    for folder in queued():
        job = read_job(folder)
        status = job.get("status", "queued")
        if status in FINAL or datetime.fromisoformat(job["at"]).timestamp() > now:
            continue
        if status == "running":
            if now - job.get("started", now) > STALE_SECONDS:
                job["status"] = "stalled"
                write_job(folder, job)
                log("job.stalled", edition=job["edition"])
            continue
        if job.get("attempts", 0) >= MAX_ATTEMPTS:
            continue
        job.update(status="running", attempts=job.get("attempts", 0) + 1, started=now)
        write_job(folder, job)
        try:
            (dry_run if job.get("dry_run") else publish)(folder, job, token)
        except (RuntimeError, OSError, KeyError) as error:
            latest = read_job(folder)
            if latest.get("status") == "running":
                latest.update(status="failed", error=str(error))
                write_job(folder, latest)
            log("job.failed", edition=job["edition"], error=str(error))
        return


def status():
    for folder in queued():
        job = read_job(folder)
        print(f"{job['at']}  {job['edition']:<14} {job.get('status', 'queued'):<9} {job.get('permalink') or job.get('error') or ''}")


def main():
    parser = argparse.ArgumentParser(description="Publish queued news-reel jobs to Instagram from this Mac")
    parser.add_argument("command", choices=["run", "status"])
    args = parser.parse_args()
    if args.command == "status":
        status()
        return
    token = os.environ.get("IG_TOKEN") or sys.exit("IG_TOKEN missing: run as `secret run IG_TOKEN -- python3 ig_publish.py run`")
    run(token)


if __name__ == "__main__":
    main()
