# Post it

Since 2026-11-10 publishing goes through the Instagram Graph API, and since 2026-11-11 it runs only on this Mac (the
user's rule: no cloud service of our own). `tools/ig_publish.py` uploads the reel and the story clip (no comments since 2026-11-15)
straight from the files, and a launchd agent publishes the queue at the slots below. Publish only an
edition the user approved, at a slot they agreed to. The API cannot set the **AI label** or **pin** a comment, so those
two stay with the user in the app. Never drive their Instagram app or browser accounts.

## The caption (`editions/<ed>/caption.txt`)

**The caption is one line plus hashtags (the user's rule, 2026-11-10).** The user's view: people do not read
Instagram descriptions, and the old caption repeated the comments. Its only job is to hold the names people search
for. No numbered list, no analysis paragraph, no "Скриптийг AI бичиж…" paragraph, no picture-credit list except the one credit line at the end (below),
no "коммент дээр" pointer, no follow or comment call-to-action. No comment carries them either (see below). The Graph API cannot edit a caption after publishing, so get it right before it goes out.

```
<Label> ТОП 5, 2026.11.08: <headline #1> · <headline #2> · <headline #3> · <headline #4> · <headline #5> <(date: what changed), only if a fact moved on>

#мэдээ #гадаадмэдээ #<topic> #топ5

Зураг (Wikimedia Commons, засварласан): <authors> (CC BY-SA 4.0); <author «title»> (CC BY 2.0) · Скрипт, дуу хоолой: AI (elevenlabs.io)
```

- **The credit line** (the user's choice on 2026-11-15, once comments stopped): `tools/credit_line.py` builds it
  from the pictures the reel uses, and `tools/post_texts.py` appends it. It names every CC BY / BY-SA author grouped by
  licence (with the work's title for 2.0/3.0 licences), says the pictures were modified, and carries the AI script and
  voice note in place of the AI label the API cannot set. It is the only boilerplate allowed in the caption.
  `python3 tools/credit_line.py <ed>` prints it from `CREDITS.md`.

- **#1 first:** the strongest names lead the line.
- **A changed fact** gets a short bracket at the end of the line, and the reel gets an on-screen «ШИНЭЧЛЭЛ» chip:
  `"update": "11.08 · Норрис уралдаанд түрүүлэв"` on that story in `stories.json`, then render, master, story clip
  and upload again. Nothing is re-voiced.
- **Credits all live in the comments.** CC BY 2.0/3.0 ask for credit as prominent as other contributors' credit;
  with the voice credit and the picture credits side by side in the comments, that holds.
- **A story about Anthropic or Claude** gets a disclosure, since Claude writes the script: "6-р мэдээ скриптийг бичсэн
  Claude AI-г бүтээгч Anthropic-ийн тухай."
- **Links:** none. They are not clickable in a caption; the sources go in the comments.
- **Hashtags:** at most five. Instagram caps them at five, and they are labels, not reach.
- **Pointers:** say "коммент дээр", never "comment 4–6". Instagram does not keep comments in order.

## The comments (`editions/<ed>/comments.txt`)

**Nothing is posted as a comment since 2026-11-15 (the user: «дахиж бүү коммент бич»).** `comments.txt` stays
as the local record of sources and picture credits. The CC BY / BY-SA credits and the AI note now go in the
caption's last line (the user's choice, 2026-11-15; see the caption section). The rest of this section is the old format, kept for that record.

Each comment sits under a `===== Коммент N (… тэмдэгт) =====` header. Only the text under the header is posted, and
each must stay under 2,200 characters.

1. **Sources**, one or two comments: "Эх сурвалжууд (date):", then for each story from #10 to #1, its outlets with
   their links.
2. **Picture credits**, one or two comments: "Зураг, бичлэгийн эх сурвалж:", then for each story one line per picture
   in screen order: `What it shows: Author · Licence, link`. Then:
   - a licence-links line;
   - the modification note: cropped, zoomed, darkened, muted, text laid over, shared under the original licence;
   - what АРХИВ and ЖИШЭЭ mean;
   - "the authors do not endorse this";
   - the DoW line, if DVIDS material is used.
3. **Тэмдэглэл**, always last: "Скриптийг AI бичиж, ElevenLabs (elevenlabs.io)-ийн AI дуу хоолойгоор уншуулсан.",
   "Зарим мэдээ үргэлжилж байгаа тул нөхцөл байдал өөрчлөгдөж болно.", the finance line when a story is about loans,
   dividends, crypto or shares ("Хувьцааны мэдээ санхүүгийн зөвлөгөө биш."), and "Зураг, бичлэгийн зохиогч,
   лиценз: бусад коммент дээр." `tools/post_texts.py` writes it.

The format and the licence rules are in `licences.md`. The worked examples are the two editions in `template/editions`.

## When to post

- **One reel a day, or at least 6 hours apart.** Reels posted minutes apart took reach from each other (2026-11-10).
- **Slots, Ulaanbaatar time:** 18:30 is the prime slot, just before followers peak online (19:00–22:00); 12:00 is the
  A/B slot to test against it. The agent fires only at these two times and publishes one reel per run.
- **A TOP 5 × 3 set** goes out over two days (18:30, then 12:00 and 18:30), or at 12:00 and 18:30 of one day when the
  news is already old. The strongest reel takes 18:30.

## Publish

Run from the project folder. The Instagram token is the secret `IG_TOKEN`, used only as `secret run IG_TOKEN -- …`.
No R2 bucket, Worker or other cloud piece: the Cloudflare route (2026-11-10) was deleted on 2026-11-11 and its code
sits in `archive/cloudflare-route-2026-11-11/`.

1. **Re-check the news within two hours of the slot.**
   - Claude re-opens the developing stories (anything with a vote, a match, a court date or talks ahead) and says
     what changed.
   - A changed fact gets its `update` chip and caption bracket (above), or the story is dropped.
2. **Story clip:** `sh tools/story.sh <ed>` cuts `out/<ed>-story.mp4` from the master: the hook and the first story
   (12–13 s), with «Бүтэн ТОП 5 — Reels дээр» over the last 3 s. `tools/auto_finish.sh` already runs it.
3. **Queue it:**
   ```bash
   python3 tools/ig_schedule.py <ed> "YYYY-MM-DD HH:MM"
   ```
   - Ulaanbaatar time, one of the slots above, or `now`. It copies the reel (`out/<ed>-post.mp4` if one exists, else
     `out/<ed>-master.mp4`), the story clip, and the caption (`caption.v2.txt` first, then `caption.txt`) into `~/Library/Application Support/aitv/jobs/<ed>/`, and installs the runner.
   - Why there: launchd cannot read `~/Documents` without Full Disk Access, which only the user can grant;
     `~/Library/Application Support` needs nothing (tested 2026-11-11).
   - `--dry-run` queues `_dryrun-<ed>`, which only checks the token and the files under launchd and posts nothing.
     Delete that folder afterwards.
4. **The runner** is the launchd agent `mn.aitv.ig-publish` (`~/Library/LaunchAgents/mn.aitv.ig-publish.plist`).
   Every minute it runs `secret run IG_TOKEN -- python3 ~/Library/Application Support/aitv/bin/ig_publish.py run`,
   which publishes the first due job: the reel (cover at 1.5 s), then the story. No comments. Then it
   deletes the job's video copies.
   - **Transport by length.** Up to 30 s the video goes up straight from the file (resumable upload,
     `upload_type=resumable`, bytes to the returned `rupload.facebook.com` URI). Longer videos fail there: on
     2026-11-15, 11 test containers showed ≤30 s always FINISHED and ≥40 s always `ProcessingFailedError` /
     `OIL FILE_DELETED`, whatever the size, bitrate, level, content type or chunking; a 20 s cut from the middle
     passed and an older 60.6 s reel that Instagram had accepted by URL failed, so it is length, not content. So a
     video over 30 s is served
     from the job folder by a local `http.server` through a temporary `cloudflared` quick tunnel
     (`*.trycloudflare.com`, no account) and given to Instagram as `video_url`; the tunnel closes once the container
     is FINISHED. The user approved this on 2026-11-15 as the only non-local piece. Needs `brew install cloudflared`.
   - **Minimum gap:** the runner starts nothing within 6 h of the last publish, so reels queued close together or
     released together after a long sleep still go out at least 6 h apart.
   - `ig_schedule.py` records `reel_seconds` and `story_seconds` in `job.json`; `--dry-run` now also creates the reel
     container through the same transport and stops before `media_publish`.
   - State is `jobs/<ed>/job.json`: `queued`, `running`, `published`, `done`, `failed` (up to 3 tries, only before
     the reel exists) or `stalled`. It never publishes twice, and a `done` edition cannot be queued again under the
     same name.
   - **The Mac must be awake.** A slot missed in sleep goes out within a minute of waking (the 2026-11-10 07:30 reel
     went out at 11:28). The user set `sudo pmset repeat wakeorpoweron MTWRFSU 18:25:00` on 2026-11-11
     (`pmset -g sched` shows it), so the 18:30 slot is covered; other slots need their own wake, which is theirs to
     set. The agent runs under `caffeinate -i`, and a job due within 10 minutes makes the runner wait for it, so the
     Mac stays awake from the 18:25 wake to the end of the post. Not yet tested with the lid closed on battery.
   - `python3 tools/ig_publish.py status` lists the jobs; the log is `~/Library/Application Support/aitv/publish.log`.
   - `ig_schedule.py` copies `tools/ig_publish.py` into the runner each time, so edit the one in `tools/`.
5. **The user, in the app, right after it goes out:**
   - **Edit** the reel and turn on the **AI label** (under **Advanced settings** or **More options**), since the
     script and the voice are AI.
   - Press and hold the picture-credit comment → **Pin**. Instagram allows three pins, and the CC licences need the
     credits to stay findable.

**By hand,** if the API is down or the token has expired: **+** → **Reel** → `out/<ed>-master.mp4` → **Next** →
**Edit cover** at about 1.5 s → paste the caption → **AI label** → **Share**, then post the comments in order and pin
the picture credits.

## Other platforms

- **TikTok, YouTube Shorts and Facebook** do not carry the comments.
  - Put the sources and a link to a public copy of `CREDITS.md` in the description.
  - Turn on each platform's AI disclosure: TikTok's **AI-generated content**, YouTube's **Altered or synthetic
    content**.
- **Captions:** check the bottom captions against TikTok's caption text and YouTube's title row (`layout.md`).

## After posting

- **Watch the first two hours** for comments that correct a fact. Pin a correction if one is right.
- **Measure** a day and two days after each post: `secret run IG_TOKEN -- python3 tools/ig_stats.py` adds a row per
  published reel to `out/ig-stats.tsv`: reach, likes, shares, saves, comments, likes/reach, shares/reach and the
  average watch in seconds (`ig_reels_avg_watch_time`), read from the Graph API for IG user `<IG_USER_ID>`.
  - Compare reels on shares/reach and average watch. The best so far averaged 20–24 s watched and had the most
    shares. The 30 days to 2026-11-10: reach 5,554, 98.8% of it non-followers; 114 shares, 57 saves, 4 comments.
- **Ask the user how it did**, and what to change next time (layout, length, which stories). Their notes have
  shaped this pipeline more than anything else.
