# news-reel

"ТОП 10 — сүүлийн 48 цаг": a 9:16 Instagram Reel of the ten most viral news stories, voiced in Mongolian, for
AI TV (the outro's brand; it was @corex.software until 2026-11-04). Remotion 4, 1080×1920 @ 30 fps. One template, two editions:

- `editions/world`: ГАДААД МЭДЭЭ, world news. This is the default.
- `editions/mongol`: МОНГОЛ МЭДЭЭ, Mongolian news. Pick it with `EDITION=mongol` for the tools and `npm run …:mongol`
  for Remotion.

Each edition folder holds everything of its own:

| File | What it is |
|---|---|
| `script.txt` | The script, `N: caption \| spoken`. 0 is the hook, 1–10 are #10…#1 and 11 is the outro. `spoken` keeps the Eleven v4 `[tags]`; `@world` reuses the world edition's recorded line. |
| `elevenlabs-paste.txt` | The spoken parts, for one take. |
| `stories.json` | rank, category (a key of `CATEGORIES` in `src/theme.ts`), headline, `tone: "somber"` for deaths, `update: "11.08 · …"` for a «ШИНЭЧЛЭЛ» correction chip, and the media. |
| `lines.json` | The voice timings, written by the tools. |
| `edition.json` | The label and the "as of" date. |
| `caption.txt` | The Instagram caption. |
| `comments.txt` | The first comments: the sources, then the photo and video credits. |
| `CREDITS.md` | Every picture with its author, licence and source. |

## Make one

1. Research the ten stories, with sources.
2. Write `script.txt`, `stories.json` and `edition.json` (the label and the date the hook shows).
   - `media` fill the screen one after another, each from the spoken `word` it is anchored to (`''` for the first).
   - A media item is a 9:16 photo (`.jpg`) or a clip (`.mp4`, with `from` in seconds).
   - `kind: "file"` is labelled "АРХИВ" and `"illustration"` "ЖИШЭЭ".
   - Only public domain, CC0, CC BY and CC BY-SA pictures are used, plus Pexels or Pixabay clips, as generic stand-ins
     or of the real named place (then АРХИВ). No agency, broadcaster, league, NC, ND or "editorial use only" material,
     no AI images and no screenshots.
   - Credits and sources go in `comments.txt` and `CREDITS.md`, never on screen.
3. Photos:
   - Put each photo's full-size original in `photos-src/<edition>/<name>.jpg`.
   - Run `EDITION=… uv run tools/frame_photos.py`. It crops every photo to 9:16 so the face sits between the headline
     and the captions, and sets its `focus`.
   - A photo's `frame` overrides the automatic framing when the face sits too low or there is no face.
4. Clips:
   - Cut them to H.264 without sound into `public/video/<edition>/`, at least as long as their window.
   - Give each one its `focus`, then run `EDITION=… python3 tools/frame_clips.py`. It crops every clip to 1080×1920
     at that focus. A 4K landscape clip left whole made the render fail with "Failed to fetch".
5. Silent preview: run `EDITION=… python3 tools/placeholder_lines.py`, then `npm run studio` (or `studio:mongol`).
   A line already recorded with the same caption keeps its take, so the shared hook and outro survive.
6. Voice:
   - Run `EDITION=… secret exec -- python3 tools/credits.py`. It writes `elevenlabs-paste.txt` from the script and
     prints what a take of it costs and the credits left (checking the balance is free).
   - Make one Eleven v4 take of the spoken lines by hand in the ElevenLabs web app, and save it as
     `public/audio/vo/<edition>/full-take.mp3`.
   - Or skip the download: `EDITION=… secret exec -- uv run tools/fetch_take.py` lists the recent history with how well
     each take matches the paste file, and `fetch_take.py <id>` saves that take.
   - Or make it through the API with the premade voice Brian: `EDITION=… secret exec -- uv run tools/tts_api.py`. This
     costs about one credit per spoken character. The free plan's API refuses library voices such as Russ.
   - Run `EDITION=… secret exec -- uv run tools/vo_mn.py public/audio/vo/<edition>/full-take.mp3`. It force-aligns the
     take and writes the line WAVs and `lines.json`.
   - The aligner's answer is kept next to the take, so cutting the same take again is free. Alignment costs about 150
     credits per full take.
   - Spell out numbers and abbreviations in the spoken part. The voice reads "АНУ" as English letters.
7. Build: run `EDITION=… python3 tools/check_anchors.py`, which finds a picture anchor the take never says, then
   `npm run render` and `npm run master` (or `render:mongol` and `master:mongol`).
   - The masters are `out/world-master.mp4` and `out/mongol-master.mp4`.
   - `tools/render.sh` renders in two halves, because a whole reel's frames take about 4 GB of disk.
   - The render writes PCM audio to a .mov; `master.sh` writes the AAC (no 43 ms lag) and converts the picture to
     BT.709, because Remotion's JPEG frames come out with the BT.601 matrix.
8. Check: run `npm run check` (or `check:mongol`). `tools/check_master.py` checks the streams, frame count, loudness,
   black frames, the colour conversion and the audio lag, and exits 1 on any failure. Copy the master to a new file
   name before `earshot critique`, because earshot caches by path.

`public/audio/music.mp3` is Mixkit and stays out of git, as does `photos-src/`.

## Layout: where text goes on a 9:16 screen

The layout follows the owner's own Instagram screenshot (iPhone, 2026-11-04). On a tall phone Instagram shows the
1080×1920 frame at 0.94× and crops about 47 px off each side, so text keeps 96 px from the sides.

| Element | Position (1080×1920) | Why |
|---|---|---|
| Rank, edition and countdown | y 146–218, x 200–880 | The row between Instagram's back arrow and "+" (their icons sit at y 157–208). |
| Headline, then the АРХИВ / ЖИШЭЭ tag | from y 290, x 96–984 | Right under that row, and inside the 4:5 crop (y 285–1635) the home feed shows. |
| Faces | about y 600–1100 | `tools/frame_photos.py` puts the face 44% down the frame, between the headline and the captions. |
| Captions | end at y 1630, x 96–900 | Just above the profile row (y 1700), left of the like, comment and share column (x 920 on). |
| Hook teaser | y 1180–1350, x 96–984 | #1's headline under the date line, on the 1.5 s cover. |
| Outro | brand block at y 600–1100, share and comment lines at y 1180 | Over the night's pictures, blurred; no captions, no top row. |

The platforms' own ad guidance is stricter at the bottom, because it leaves room for an ad's call-to-action button.
Organic Reels show only the profile row and the caption line there.
- **Meta Reels ads:** keep the top 14%, bottom 35% and 6% of each side free.
- **YouTube Shorts ads:** 288 px at the top, 672 px at the bottom, 48 px on the left and 192 px on the right.
- **TikTok:** publishes its safe zone only as files.
- **Cross-posting:** check the bottom captions against TikTok's caption text and YouTube's title row before posting
  there.

Sources:
- [Meta Ads Guide, Instagram Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels)
- [Google Ads video ad specs](https://support.google.com/google-ads/answer/13547298), the vertical safe zone image
- [TikTok In-Feed Ads specifications](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads)

Nothing else is on screen, apart from the outro's pointer «Эх сурвалж, зургийн эрх: коммент дээр» and its two
call-to-action lines, and a yellow «ШИНЭЧЛЭЛ» chip on a corrected story. The sources, picture credits and caveats are
in the caption and the comments, and the caveats are also spoken. The last comment, «Тэмдэглэл», credits elevenlabs.io
and says the script and the voice are AI; the Instagram AI label is switched on by hand, since the API cannot.

## Status on the original computer, 2026-11-05

A snapshot of the first machine, kept as history. For a new edition, ignore it: run `tools/credits.py` for the
balance, and re-check the news yourself.

- **ElevenLabs credits:** 42 were left on the afternoon of 2026-11-05 (126 that morning), until the reset on 2026-12-02. `tools/credits.py` shows the balance.

- **World edition** (`out/world-master.mp4`):
  - Content as of 2026-11-03, Brian voice, about 137 s.
  - Redesigned on 2026-11-04 from the owner's notes: full-screen pictures (27 photos and 11 clips), and the layout
    above. A
    four-lens review with skeptics (layout, narration, credits, technical) was applied.
  - Its #10 is still the Mongolian pension story. `editions/world/next-10.json` holds the reviewed replacement, the
    Delhi opposition rally (line, pictures, sources). Voicing only that line
    (about 290 credits) works where the world story WAVs exist, with the other lines marked `@world`; on a fresh copy
    it needs a full world take. `tools/credits.py` prints the cost.
  - The voice still reads "АНУ" as English letters on lines 4, 9 and 10.
- **Mongolian edition** (`out/mongol-master.mp4`, 108.4 s), 2026-11-06:
  - Ten new stories (none repeats the 11/04 edition, which is kept in `archive/mongol-20261104/`), fact-checked and
    reviewed for language and facts, approved by the owner.
  - Voiced with Brian on the second key `elevenlabs_stoic` (the main key had 42 credits); hook and outro reuse the
    world take. Line 7's number words were re-timed by hand in `lines.json`, where the aligner had bunched them.
  - 28 licence-checked pictures, 4 of them clips. Dropped: a Speaker portrait with PARLIAMENT.MN in its EXIF, a
    parliament-hall photo by someone other than the uploader, 2010 mounted police with an unverified licence, a US
    station with a readable brand, and a named maternity hospital.
  - Nothing free exists of the Constitutional Court or a Mongolian fuel queue, so those use labelled stand-ins.
  - Credits are in `editions/mongol/CREDITS.md` and comments 2–4; a two-lens review with skeptics was applied.

- **Before each upload:**
  1. Re-check the developing stories:
     - World: #1 US–Iran, and #2, whose race was decided on Election Day, 3 Nov.
     - Mongolian: #10, whose final round is on 5 Nov, and #3, whose semi-final is on 7 Nov.
  2. Use the hook frame at about 1.5 s as the cover.
  3. Switch on Instagram's AI label.
  4. Post the comments, then pin the picture-credit comments. Instagram sorts comments by relevance, not in posting
     order, and the CC licences need the credits to stay findable.
  5. On TikTok, YouTube or Facebook the comments do not travel. Put a link to the credits there, such as a public
     copy of `CREDITS.md`, in the description.
- **Licence:** the ElevenLabs account is on the free plan. That plan has no commercial licence, and its terms ask for
  "elevenlabs.io" in the title, which is the caption's first line on Instagram. Posting from the AI TV brand account
  needs a paid plan, and the takes must be made again under it.
  On 2026-11-05 the owner chose to stay on the free plan for now, so world #10 stays the pension story until the
  credits reset on 2026-12-02 or the plan changes.
