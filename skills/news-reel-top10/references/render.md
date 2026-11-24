# Pictures in, render, master, check

All commands run in the project folder. `EDITION=mongol` (or `world`, the default) picks the edition for the tools;
the npm scripts have a `:mongol` twin.

## How a story's pictures are listed

Each story in `editions/<ed>/stories.json` has its `media` in screen order:

```json
{"file": "photos/mongol/r9-3.jpg", "word": "", "focus": "50% 46%", "credit": "Frank Vassen · CC BY 2.0", "kind": "illustration", "frame": {"cx": 0.48, "cy": 0.53, "z": 1.15, "ty": 0.44}}
```

- **`word`** is where the picture comes up: the first letters of a caption word in `lines.json`, exactly as written
  there.
  - The match is case-sensitive. Words are looked for in order, each after the previous one.
  - The first picture has `""` and opens the story.
  - A word the line never says stops the render with `… waits for "X", which line N never says`. For stories in the
    second half, that comes only after the whole first half has rendered.
  - Every script edit can break one ("Шинэ" became "шинэ", "цахилгаанаар" became "цахилгаан"). So run
    `EDITION=<ed> python3 tools/check_anchors.py` after every new take and before every render: it finds them in a
    second.
- **`kind`:** `file` shows the АРХИВ tag, `illustration` the ЖИШЭЭ tag (see `licences.md`).
- **`from`:** seconds into a clip. Use 0 when the clip is already cut.
- **`credit`:** a short "Author · Licence", used in the comments, never on screen.
- **`focus`:** `frame_photos.py` writes it for photos. For a clip, set it ("x% y%", where the subject sits in the
  source frame) before `frame_clips.py`; without one the clip is cropped at its centre.
- **`file`:** the path under `public/`, such as `photos/mongol/r9-3.jpg` or `video/mongol/r6-v1.mp4`.

## Photos

1. Put each full-size original at `photos-src/<ed>/<name>.jpg`, JPEG.
   - Convert PNG or WebP first, with `sips -s format jpeg` on macOS or Pillow elsewhere.
   - Use at least 2000 px tall where the original has it: a photo is cropped to 9:16 and shown full screen.
2. Run `EDITION=mongol uv run tools/frame_photos.py`.
   - It writes `public/<file>` at 1440×2560, with the largest face 44% down the frame, zoomed up to 1.6× when the face
     sits too high, and sets each `focus`.
   - It converts Display P3 and Adobe RGB originals to sRGB; read as sRGB they came out washed out.
   - "upscaled" in its output means fewer than 1920 original pixels per screen height. Find a larger original, or
     accept a softer picture.
   - Its last line says how many photos it framed, and names any whose original is missing from `photos-src/<ed>/`.
3. Override with `frame` where the subject is not the largest face, or there is no face. Each key works alone, and
   the ones left out keep the automatic framing:
   - `cx`, `cy`: the point, as fractions of the original;
   - `z`: zoom;
   - `ty`: where the point goes down the frame (0.44 face height, 0.5 middle);
   - `blur`: a radius. 6 makes brand names and place names unreadable.
   - A photo whose camera stored it sideways, with a rotation flag, is turned upright in `photos-src/` first.
4. Face finding uses Apple's Vision through `tools/facelm.swift`, compiled on first use. Without `swiftc` (Linux,
   Windows) the tool says so, and every photo keeps its centre or its `frame`: set `frame` on the photos with people.

## Clips

1. **Check the source's frame rate:**
   `ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 <source>`.
2. **Cut it** to 6–10 s, at least as long as its window, H.264, no sound. For 30 fps and faster sources:
   ```bash
   ffmpeg -y -ss <start> -i <source> -t <seconds> -an -vf "scale=-2:'min(1920,ih)',fps=30,format=yuv420p" -c:v libx264 -crf 20 -preset medium -movflags +faststart public/video/<ed>/r<rank>-v<n>.mp4
   ```
   - A 24 or 25 fps source cut that way repeats every fifth or sixth frame, and judders on a pan. Cut those with the
     repeats dropped in the same pass, `cycle=5` for 24 fps and `cycle=6` for 25:
     ```bash
     ffmpeg -y -ss <start> -i <source> -t <seconds> -an -vf "scale=-2:'min(1920,ih)',fps=30,decimate=cycle=5,setpts=N/(30*TB),format=yuv420p" -r 30 -c:v libx264 -crf 20 -preset medium -movflags +faststart public/video/<ed>/r<rank>-v<n>.mp4
     ```
   - The clip still lasts `-t` seconds, with no repeated frames (tested on 24 and 25 fps sources). It plays 25% or
     20% faster, so it uses that much more of the source after `-ss`.
   - `decimate` without `fps=30` in front of it throws away real frames instead: the clip plays about 1.5× fast and
     runs out early.
3. **Crop:** give each clip a `focus` (the CSS object-position of its subject in the source frame), then run
   `EDITION=mongol python3 tools/frame_clips.py`.
   - It crops every clip to 1080×1920 in place and resets the focus to `50% 50%`.
   - Its last line names any clip missing from `public/`: the render would leave it out, showing the bare ground.
   - This is not optional: a 4K landscape clip left whole made the render fail with "Failed to fetch".
   - A 1080p landscape clip cropped to 9:16 is upscaled 1.8×; 720p is too soft.
4. **Check the length:** a clip shorter than its window freezes on its last frame. A window runs from its word to the
   next picture's word, plus 12 frames of crossfade.

## Preview

- `npm run studio` (or `studio:mongol`) opens Remotion Studio.
- `npx remotion still src/index.ts NewsTop10 out/still.png --frame=<n> --props='{"edition":"mongol"}'` renders one
  frame.
- Missing music, voice lines and pictures are skipped, so an edition can be previewed at any stage.

## Render

```bash
npm run render          # or render:mongol  →  out/<ed>.mov
```

- `tools/render.sh` renders the picture in two muted halves (frames 0–1999, then the rest), renders the sound once as
  WAV, and joins them into a `.mov` with PCM audio.
- **Disk:** each half's JPEG frames take about 2 GB, so keep 5 GB free.
  - Never render while another heavy render runs on the same disk: a render died with ENOSPC when another session's
    PNG frames filled it.
- Run it in the background and wait for the notification. A render started with `&` in a foreground shell was
  orphaned.
- PNG frames (`--image-format=png`) would avoid the colour conversion below, but need about 10 GB for a 138 s reel.

## Master

```bash
npm run master          # or master:mongol  →  out/<ed>-master.mp4
```

`tools/master.sh` does four things:
- **Loudness:** two-pass loudnorm to -14 LUFS with a -2 dBTP ceiling, since the AAC encode overshoots by about
  0.6 dB.
- **Stereo:** widens the side signal 3× (music and panned effects only; the centred voice is untouched).
- **Colour:** converts the picture from BT.601 to real BT.709. Remotion's JPEG frames hold BT.601 colour under a
  BT.709 tag, which showed warmer faces and cyans about dE 12 off.
- **Encoding:** x264 at CRF 16 (preset slow), and AAC 192k at 48 kHz written by ffmpeg, never by Remotion. A Remotion
  AAC render plays the sound 42.7 ms late, because the encoder priming gets played. `asetpts` fixes a 90.8 ms jump that
  loudnorm leaves at the end.

## Check

```bash
npm run check           # or check:mongol
```

`tools/check_master.py` checks the master against its raw render and exits 1 if anything fails:
- H.264 yuv420p with BT.709 tags, and AAC at 48 kHz;
- the frame count against the sound's length;
- -14 ±1 LUFS and a true peak under -1 dBTP;
- no black frames;
- the wipe panels in their theme colours, which catches a missed colour conversion;
- the raw render's frames and sound;
- 0 samples of audio lag.

Then **look**:
- Extract one frame per picture window, plus the hook at about 1.5 s (the cover) and the outro, and read them as
  images.
- `ffmpeg -v error -ss <t> -i out/<ed>-master.mp4 -frames:v 1 <out>.jpg` gives one frame. A contact sheet of many
  frames is quicker to judge.
- To score the sound with `earshot`, copy the master to a new file name first: earshot caches by path and returns
  the old numbers for a re-rendered file.

Send the master to the user as soon as it passes; they judge on their phone.

## Story clip

```bash
sh tools/story.sh <ed>   # →  out/<ed>-story.mp4
```

- It cuts the hook and the first story from the master, up to the end of that story's voice line (12–13 s), before
  the next wipe starts. The length is the `StoryEnd` composition's (`STORY_CLIP` in `src/timeline.ts`).
- It renders `StoryEnd` as a still and fades it in over the last 3 s: «Бүтэн ТОП 5 — Reels дээр» and the account
  name. The card is converted to BT.709 like the master, and the sound fades out over the last 0.2 s.
- `tools/auto_finish.sh` runs it after the check. Re-run it after every new master.

## Failures already met

| Symptom | Cause | Fix, already in the tools |
|---|---|---|
| "Failed to fetch" mid-render | a 4K landscape clip in `OffthreadVideo` | `frame_clips.py` crops clips to 1080×1920 |
| ENOSPC | PNG frames, or another render on the disk | JPEG frames, two halves, 5 GB free |
| Colours shifted | JPEG frames: BT.601 under a BT.709 tag | `master.sh` converts; `check_master.py` measures |
| Sound 42.7 ms late | Remotion's AAC | PCM `.mov`, AAC from ffmpeg |
| 66 s of picture under 137 s of sound | concat of two PCM `.mov` halves | muted mp4 halves plus one WAV (`render.sh`) |
| Two black first frames | joining raw `.h264` lost the B-frame timing | the same |
| A photo looks washed out | a P3 or Adobe RGB original read as sRGB | `frame_photos.py` converts the ICC profile |
| A clip judders | a 24 or 25 fps source cut at 30 fps | `decimate` in the cut, as above |
| Render stops on a word | an anchor the new take does not say | `check_anchors.py` finds it; fix `word` in `stories.json` |
