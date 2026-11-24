#!/usr/bin/env python3
import json
import os
import sys
import time

from pathlib import Path

from ig_publish import JOBS, api

METRICS = "reach,likes,shares,saved,comments,ig_reels_avg_watch_time"
STATS = Path(__file__).resolve().parent.parent / "out" / "ig-stats.tsv"
HEADER = "checked_at\tedition\treach\tlikes\tshares\tsaved\tcomments\tlikes/reach\tshares/reach\tavg_watch_s\tpermalink\n"


def stats(post, token):
    data = api("GET", f"{post['media_id']}/insights", token, metric=METRICS)["data"]
    m = {d["name"]: d["values"][0]["value"] for d in data}
    reach = m["reach"] or 1
    return [post["edition"], m["reach"], m["likes"], m["shares"], m["saved"], m["comments"],
            f"{100 * m['likes'] / reach:.1f}%", f"{100 * m['shares'] / reach:.1f}%",
            f"{m['ig_reels_avg_watch_time'] / 1000:.1f}", post["permalink"]]


def main():
    token = os.environ.get("IG_TOKEN") or sys.exit("IG_TOKEN missing: run as `secret run IG_TOKEN -- python3 tools/ig_stats.py`")
    now = time.strftime("%Y-%m-%dT%H:%M%z")
    new = not STATS.exists()
    with STATS.open("a", encoding="utf-8") as out:
        if new:
            out.write(HEADER)
        for marker in sorted(JOBS.glob("*/job.json")):
            post = json.loads(marker.read_text(encoding="utf-8"))
            if not post.get("media_id"):
                continue
            try:
                row = "\t".join(map(str, [now, *stats(post, token)]))
            except (RuntimeError, KeyError) as error:
                print(f"{post['edition']}: {error}", file=sys.stderr)
                continue
            out.write(row + "\n")
            print(row)


if __name__ == "__main__":
    main()
