---
name: news-reel-top10
description: >-
  Make the "ТОП 10 — сүүлийн 48 цаг" news Reel end to end:
  - research the most viral world or Mongolian news of the last 48 hours;
  - write and fact-check a Mongolian script, then voice it with ElevenLabs;
  - find freely licensed photos and clips and frame them for a full 9:16 screen;
  - render with Remotion, master, review;
  - write the Instagram caption and credit comments, cut the story clip, publish through the Graph API and measure.
  Also makes the current default: a SET of three TOP-5 reels by theme ("5 5 5", "5,5,5 video", "top 5 medee").
  Use this whenever the user asks for a top-10 or top-5 news video or reel ("мэдээ видео", "топ 10 мэдээ", "medee video",
  "mongol medee", "gadaad medee", "top 10 medee", "shine medee", "5 5 5"), a Монгол мэдээ or гадаад мэдээ edition, or a news Reel with
  Mongolian voice-over for Instagram, TikTok or Shorts. Also use it to update, fix or re-render the news-reel template,
  or to set the pipeline up on another computer, even when the skill is not named.
---

# News Reel ТОП 10

This skill makes a 9:16 Reel (1080×1920, 30 fps) of the ten most viral news stories of the last 48 hours, voiced in
Mongolian. It comes in two editions from one template:
- **ГАДААД МЭДЭЭ** (world, `editions/world`);
- **МОНГОЛ МЭДЭЭ** (Mongolian, `editions/mongol`).

Each story fills the screen with real, freely licensed photos and clips that change on the words that name them. On
screen there is only the rank and countdown, a headline, spoken captions and a tiny АРХИВ/ЖИШЭЭ tag, plus a yellow
«ШИНЭЧЛЭЛ» chip on a story whose facts moved on. The hook teases #1's headline from the first second; the outro asks
to share and to comment 1–5. Sources and picture credits go in the post's caption and comments, never on screen. The
outro brand is **AI TV**.

The whole pipeline was built and reviewed on 2026-11-03 to 11-05; `template/` is that project. Its `editions/` folders
hold those days' world and Mongolian editions as worked examples. Overwrite them for a new edition, with two
exceptions:
- **Keep the shared hook and outro.** These are lines 0 and 11 of `editions/world/lines.json`, plus
  `public/audio/vo/world/line-00.wav` and `line-11.wav`. Every edition reuses them.
- **Copy the Mongolian example's style.** The world example was voiced before the no-Latin-letters and 42-character
  headline rules.

Read the reference that matches the step you are on; each is self-contained:

| Reference | When to read it |
|---|---|
| `references/prompts.md` | Before research, scripting, picture sourcing or review: the subagent prompts and the order to run them. |
| `references/licences.md` | Before choosing or crediting any photo or clip. |
| `references/voice.md` | Before writing the spoken script or spending ElevenLabs credits. |
| `references/layout.md` | Before changing anything on screen. |
| `references/render.md` | Before framing pictures, rendering or mastering, and to check a master. |
| `references/review.md` | After a master exists: the review lenses and the mistakes already made once. |
| `references/posting.md` | When the master is done: caption, comments, when to post, story clip, upload, API publishing, AI label and pins, measuring. |

## Set up on a new computer (once)

1. **Install the tools.**
   - Node 20 or newer, ffmpeg with ffprobe, and `uv` (Python runner).
   - **macOS:** also the Xcode command line tools, for `swiftc`; check with `swiftc --version`. Photo framing uses
     Apple's Vision face finder through it. Without it, photos are framed on their centre or on a hand-set `frame`,
     and `tools/frame_photos.py` says so.
   - **Linux:** install the system libraries Remotion's headless Chrome needs first (see Remotion's Linux docs).
   - **Disk:** keep at least 5 GB free. A render's frames take about 2 GB per half.
   - **Internet:** every render needs it, for the Google Fonts.
2. **Copy the template and install.**
   ```bash
   cp -R ~/.claude/skills/news-reel-top10/template ~/Documents/news-reel
   ```
   ```bash
   cd ~/Documents/news-reel && npm install && mkdir -p photos-src/world photos-src/mongol public/video/world public/video/mongol public/audio/vo/mongol
   ```
   - npm 11 warns that esbuild's install script did not run. Ignore it: rendering works without it.
   - Tested on 2026-11-05 with Node 24, npm 11.19, uv 0.11 and ffmpeg 9.
3. **The ElevenLabs key.**
   - The tools read `ELEVENLABS_API_KEY`. The project's `.agentsecrets` maps it to the store name
     `elevenlabs_api_key`, and every command that needs it runs as `secret exec -- …`, so the key never shows.
   - **If `command -v secret` prints nothing,** install the copy bundled with this skill:
     ```bash
     mkdir -p ~/.local/bin && cp ~/.claude/skills/news-reel-top10/bin/secret ~/.local/bin/ && chmod +x ~/.local/bin/secret
     ```
     - A stock macOS shell does not have `~/.local/bin` on its PATH. Ask the user before adding
       `export PATH="$HOME/.local/bin:$PATH"` to their `~/.zshrc`.
     - For the rest of this session, call it by its full path (`~/.local/bin/secret exec -- …`) or with
       `PATH="$HOME/.local/bin:$PATH"` in front: a new terminal picks up the `.zshrc` edit, a running session does not.
       Every `secret` below means that.
   - **The user stores the key** in their own terminal: `~/.local/bin/secret set elevenlabs_api_key`.
     - `secret has elevenlabs_api_key && echo set` confirms it is stored, without showing it.
     - `secret exec -- python3 tools/credits.py` shows the plan and balance, so the right account can be confirmed.
   - Never ask for the key in chat, never print it, and never run `secret get` or read the store.
4. **Music, optional.** A licensed track at `public/audio/music.mp3` plays under the voice. Without it the reel simply
   has no music: missing music, voice lines and pictures are skipped, not errors.
5. **Smoke test.** Run `npm run render`, `npm run master` and `npm run check`, and nothing else heavy at the same
   time.
   - `npm install`, the render and the master each take minutes. Start them in the background and wait for the
     notification: a command in the foreground is cut off after 2 minutes, or 10 at most.
   - The first render also downloads Remotion's headless browser.
   - The example world edition renders with its hook and outro voice, but without its pictures, which are not
     bundled.
   - It passes when the render and master finish and the stream, frame, colour-panel and audio-lag checks pass. With
     almost no voice and no pictures, the loudness and black-frame results mean nothing here.
   - If that works, the machine is ready.

## The TOP 5 × 3 set (the default since 2026-11-06)

When the user says "5 5 5" or just asks for new news, make **three** TOP-5 reels, not one TOP-10. Editions
`world-1..3` and `mongol-1..3` already exist in `src/timeline.ts` and `package.json` (`render:`, `master:`, `check:`,
`studio:` per edition); overwrite their folders. Line layout: 0 hook, 1–5 = #5…#1, 6 outro.

- **Themes.** World: politics / tech and business / sport. Mongolian: politics / economy and society / sport, culture,
  oddities. `edition.json` label must fit the hook (≤ ~22 characters), e.g. "ЭДИЙН ЗАСАГ, НИЙГЭМ".
- **No repeats.** Before research, collect every headline already used and hand it to the researchers as an exclusion
  list: `editions/*/stories.json` plus `archive/*/**/stories.json` and `script.txt`. Archive the previous set first
  (`archive/<world|mongol>-YYYYMMDD/`), then overwrite. Move `~/Library/Application Support/aitv/jobs/<ed>/` into
  that archive too: a `done` job blocks queueing a new reel of the same name.
- **Outro** is only `Өдөр бүр шинэ мэдээ авахыг хүсвэл биднийг дагаарай.` (no "subscribe", no "like"). The share and
  comment call-to-action is on screen only (`Outro` in `Bookends.tsx`).
- **Each set's three voices differ,** and differ from the previous set when the user asks. The hook and outro are
  voiced in the same take, not reused. Used so far: Brian `nPczCjzI2devNBz1zQrb` (male), Matilda
  `XrExE9yKIg1WjnnlVkGX`, Sarah `EXAVITQu4vr4xnSDxMaL`. Pick with `ELEVENLABS_VOICE=<id>`.
- **Keys.** `elevenlabs_3` is the key with credits (added 2026-11-14, free plan; `elevenlabs_stoic` ~489 and the main
  `elevenlabs_api_key` are nearly empty). Run as
  `secret run elevenlabs_3 -- sh -c 'ELEVENLABS_API_KEY="$elevenlabs_3" uv run -q tools/tts_api.py'`.
  In zsh, loop over editions with a shell function, not `for p in $list` (zsh does not word-split).
- **Thin Mongolian windows.** The 11-14 set had ~8 strong stories in 48 h; research found the rest by reading gogo.mn's
  JS-rendered "Тренд 10" (with view counts) in the browser pane. Do not pad: a reel short of 5 honest stories goes to
  the user. Check named people's free photos before gate 1, not after.
- **Long holds.** A 15–20 s story with 3 pictures holds one picture ~15 s; after rendering, look at the contact sheet
  and add verified pictures (copies are fine) on later caption words.
- **Silent first.** If the user will voice it by hand (or credits are short): write `elevenlabs-paste.txt` with
  `credits.py`, estimated timings with `tools/placeholder_lines.py`, and render a silent preview to check pictures and
  headlines. When their MP3 arrives at `public/audio/vo/<ed>/full-take.mp3`, align it with `vo_mn.py` (~150 credits)
  and render for real. Confirm the take matches the current paste text first.
- **Named people need a real free picture.** If a story names a person or team and no free photo of them exists, drop
  the story or drop the name. Never use Mongolian news outlets' or Mongolian government sites' photos; free sources
  that worked: Wikimedia Commons (use the 1920/3840 px thumbnails, originals hit HTTP 429), US-gov, council.gov.ru,
  kremlin.ru, ADB. Send the User-Agent `news-reel-photo-research/1.0`, never the user's email.
- **Single-source Mongolian stories** are allowed in this format but must be named to the user and sourced in the
  comments.
- **Posting order matters** for stories pinned to a date (a race, a basho starting "today"): say which reel must go
  out first.
- **One reel a day, or at least 6 h apart,** at 18:30 (prime) or 12:00 (A/B), Ulaanbaatar time. Reels posted minutes
  apart took reach from each other. Slots and the queue are in `references/posting.md`.
- Each file can be baked once per edition by `frame_photos.py`; copy it to a new name to reuse a picture.

## The automatic cycle (no Claude needed, 2026-11-10)

Runs the TOP 5 × 3 set by code, with any AI only for writing and fact-checking:

| Step | Tool | AI? |
|---|---|---|
| Archive the previous set, find news (Google News, ikon.mn RSS, GDELT, Trends US, Wikipedia pageviews), cluster, rank by outlet count | `tools/find_news.py <kind>` | no |
| Pick 15 into 3 themes, write caption/spoken/headline, fact-check every claim against the fetched article text, hard-rule checks | `tools/auto_script.py <kind>` via `tools/llm.py` | yes |
| Pictures: Wikidata P18 for named people, Commons search for illustrations, licence-filtered by code | `tools/find_photos.py` | no |
| Frame, placeholder timings, anchors, paste file, credits/caption/comments, silent previews | `tools/auto_daily.sh <kind>` | no |
| After the human gate: take (user's MP3 or API), align, render, master, check, story clip | `tools/auto_finish.sh <ed> [voice-id]` | ElevenLabs |
| Copy master, story clip and caption into the local queue (the user's go-ahead) | `tools/ig_schedule.py <ed> "YYYY-MM-DD HH:MM"` | no |
| Publish reel and story (no comments) at the slot from this Mac (it must be awake; everything stays local) | launchd `mn.aitv.ig-publish` → `ig_publish.py run` | no |
| Measure reach, likes/reach, shares/reach, average watch | `tools/ig_stats.py` | no |

- `tools/llm.py` picks the AI with `LLM=gemini|openai|anthropic|claude` (default gemini, key `gemini_api_key` in the
  secret store; OpenAI-compatible covers Ollama). The local `claude` CLI account was on hold on 2026-11-10.
- The human gate is `research/auto/<date>/<kind>-review.md` (every claim with a quote and link; ✗ = not in sources)
  plus `out/<ed>-preview-noVO.mp4`. Check person photos by eye: the Commons surname fallback can pick a namesake.
- Daily start: `cp tools/news-reel.plist ~/Library/LaunchAgents/ && launchctl load ~/Library/LaunchAgents/news-reel.plist`
  (08:00, mongol). Logs: `out/auto-<kind>-<date>.log`.
- Weak spots: Mongolian coverage is thin (only ikon.mn has RSS; Trends MN returns 400), so the mongol ranking is
  mostly recency; world candidates include PR pieces the AI must skip; GDELT rate-limits hard (a run takes 3–5 min).

## A daily edition, step by step

Run every command from the project folder (`~/Documents/news-reel`): `secret exec` reads `.agentsecrets` there, and
the tools find their files from there. Work in this order.
- **Two gates** (script approval, credit spending) are the user's decisions; everything else Claude can drive.
- **Research, sourcing and review** run as subagents in parallel, and each finding is verified by a skeptic. The first
  pass is often confidently wrong about licences and about what a picture implies.

1. **Pick the edition and the window.**
   - World or Mongolian; the window runs from now minus 48 hours to now, in Ulaanbaatar time (UTC+8).
   - Check the ElevenLabs balance before writing: `EDITION=<ed> secret exec -- python3 tools/credits.py` costs
     nothing. A full edition needs about 1,300–2,400 credits, and the free plan has 10,000 a month.
2. **Research.**
   - Mongolian edition: two researchers split the beats. World edition: one researcher per beat, then a ranker merges
     them into a shortlist of 20.
   - Then an adversarial fact-checker re-opens every source, drops anything without two independent sources (or one
     official source plus one outlet), and picks ten across beats.
   - Prompts are in `references/prompts.md`.
3. **Script.** Write three files in `editions/<ed>/`:
   - **`script.txt`**, as lines `N: caption | [tag] spoken`:
     - line 0 is the hook, 1–10 are #10…#1, 11 is the outro;
     - lines 0 and 11 are always `@world`, which reuses the recorded hook and outro.
   - **`stories.json`**: per story its rank, category (a key of `CATEGORIES` in `src/theme.ts`), headline (at most 42
     characters), `"tone": "somber"` for deaths, and `media: []` until step 5. A fact that moves on after voicing gets
     `"update": "11.08 · …"`, drawn as a yellow «ШИНЭЧЛЭЛ 11.08 · …» chip under the headline: re-render, no new take.
   - **#3, #2 and #1** each end with one spoken sentence of our own analysis (`references/prompts.md`).
   - **`edition.json`**: `{"label": "МОНГОЛ МЭДЭЭ", "asOf": "2026.11.04-ний байдлаар"}` (or "ГАДААД МЭДЭЭ"). The
     hook, which is the cover, shows this date. Its suffix follows the spoken day ("03-ны", "04-ний").
   - Two reviewers check it in parallel: language and voice readability, then facts and safety.
   - Apply their fixes, then show the user the ten headlines and the spoken lines. **Gate 1: the user approves the
     script.**
4. **Voice.**
   - Run `EDITION=<ed> secret exec -- python3 tools/credits.py`. It writes `elevenlabs-paste.txt` from the script,
     and prints what a take costs and the balance. The API bills every character, `[tags]` and blank lines included.
   - **Gate 2: the user agrees to spend the credits**, or makes the take by hand in the web app.
   - Make the take: `EDITION=<ed> secret exec -- uv run tools/tts_api.py`, in the background or with a 10-minute
     timeout. It refuses a paste file that no longer matches the script. If it is ever cut off, do not run it again:
     `fetch_take.py` (free) finds the take, which may already be paid for.
   - Align it: `EDITION=<ed> secret exec -- uv run tools/vo_mn.py public/audio/vo/<ed>/full-take.mp3`. This costs
     about 150 more credits, which gate 2 covers.
   - Check every line's duration and words (`references/voice.md`).
5. **Pictures.**
   - A finder per group of 2–3 stories (4–5 finders), each followed by its own verifier, sources 3–4 pictures per
     story under `references/licences.md`.
   - Apply the verdicts into each story's `media`. Then run `EDITION=<ed> python3 tools/check_anchors.py`: every
     anchor `word` must be a case-sensitive prefix of a recorded caption word, in order, or the render stops.
   - Frame everything for 9:16 with `EDITION=<ed> uv run tools/frame_photos.py` and
     `EDITION=<ed> python3 tools/frame_clips.py` (`references/render.md`).
   - Write `CREDITS.md` and the credit comments as you go. Then fill the caption's «Зураг:» line from `CREDITS.md`.
6. **Render and master.**
   - Run `check_anchors.py` once more, then `npm run render`, `npm run master` and `npm run check` (or their
     `:mongol` twins), in the background. A full world edition took about 7 minutes to render.
   - The check covers the streams, frame count, loudness, black frames, colour and audio lag. Then look at the frames
     (`references/render.md`).
7. **Review.**
   - Run at least two lenses (narration and ethics; credits and technical), each followed by a skeptic.
   - The checklist of past mistakes is in `references/review.md`. Fix, re-render, and send the master.
   - With no file-send tool, give the master's path and offer `open -R <file>` so the user can AirDrop it to their
     phone.
8. **Post.** Follow `references/posting.md`: story clip, upload, a queued slot the user agreed to, then the AI label
   and the pin, which only the user can set. Measure a day later.

## What matters most, and why

- **Pictures must be honest.**
  - Each face shows on the sentence about that person.
  - A stand-in never shows text, logos or numbers that contradict the narration.
  - A real picture of the actual place or person is tagged АРХИВ; anything generic is tagged ЖИШЭЭ.
  - A story about deaths stays calm.
  - Viewers believe what they see under a headline, so every past review found something here; check it every time.
- **Original, not stitched.** Meta's 2026 originality rules demote reels that only stitch clips or narrate what is on
  screen. #3, #2 and #1 each say one sentence of our own analysis (why it matters here, what comes next), never a
  description of the picture. No AI avatar or synthetic presenter, ever.
- **Only free licences.** Use PD, CC0, CC BY, CC BY-SA, and the Pexels and Pixabay licences for stand-ins and real
  places. Do not use agency, broadcaster, NC, ND or "editorial use only" pictures, AI images or screenshots. The
  account is a company's, and a copyright claim costs reach and money. Licences also change: verify at the source, not
  only on Commons.
- **Little text on screen.** The user asked for it explicitly. The layout positions are measured from the user's own
  Instagram screenshot (`references/layout.md`), not from ad safe-zone guides, which put the captions far too high.
- **Spell everything out for the voice.** Numbers, dates and abbreviations go into the spoken part in words. The voice
  read "АНУ" as English letters, so it is spoken as "Америкийн Нэгдсэн Улс".
- **Ask before spending credits.** ElevenLabs credits are scarce on the free plan, and the free plan has no commercial
  licence. Upgrading is the user's call; raise it when a new take is needed.
- **News ages in hours.** Date every edition ("2026.11.04-ний байдлаар"), and re-check the developing stories within
  two hours of posting.

## The user

The user writes Mongolian in Latin letters. Answer in Mongolian Cyrillic, briefly, with English app labels in **bold**.
Reels go out through the Graph API, only for editions and slots the user approved. The AI label, the pins and the
ElevenLabs web steps are theirs: give copy-ready steps, and don't drive their browser accounts.
They judge on their phone, so send the master file as soon as it is ready.
