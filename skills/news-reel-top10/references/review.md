# Review a master

Review after `npm run check` passes, and before the user posts.

## The pattern: one reviewer and one skeptic per lens

1. **Reviewers.** One per lens, in parallel. Each extracts and looks at its own frames, and reports findings: id,
   must/should/nit, where (time in the master), problem, evidence, smallest fix. It also says what it checked and found
   fine.
2. **Skeptics.** As each reviewer finishes, a skeptic re-checks every finding against the master and the files, and
   tries to refute it. It marks each one real or not, with the right severity and a better fix if there is one, and
   lists what the reviewer missed. Without evidence, it defaults to "not real".
3. **Fix.** Fix the real must and should findings; take nits on judgment. Re-render, re-check, and send the master.

The first pass is often confidently wrong. In the last two reviews the skeptics refuted 8 of 40 findings, changed the
severity of 8 more, and found 11 problems the reviewers had missed. So never apply an unverified finding, and never
skip the skeptic. Prompts for both are in `prompts.md`.

**Lenses:**
- **Pictures against the narration, and ethics.** Always.
- **Credits, licences and technical.** Always; split into two lenses for a long reel.
- **Layout.** Only when something on screen moved. The positions in `layout.md` are intentional, so tell reviewers
  not to report them.

**Every reviewer's brief says:**
- Read `README.md`, the edition's `script.txt`, `stories.json`, `lines.json`, `CREDITS.md`, `comments.txt` and
  `caption.txt`, and `src/timeline.ts`. A segment starts 8 frames before its line, a picture 4 frames before its word,
  and a story about deaths gets 20 more frames after it.
- Extract frames with ffmpeg into the scratchpad and look at them.
- Do not edit project files.
- Never call ElevenLabs: speech-to-text costs credits. `lines.json` has the words and their times.
- Put no email address or personal data in any web request. On Wikimedia's HTTP 429, wait and retry. Never try to get
  past a Cloudflare challenge.
- Report only what a viewer, the owner or a rights holder would care about.

## Checklist: every item was a real finding once

Give this list to the reviewers as "check these at least", and check it yourself before sending a master.

**Pictures against the narration**
- [ ] Each face shows on the sentence about that person. A political story gives each side a face when each side
      speaks. The Oyu Tolgoi story showed only the minister who refused, not the President who proposed.
- [ ] Nothing on screen contradicts or embellishes the words. Watch for readable map names from another country,
      unrelated stock figures, a fridge display with another temperature, and a hospital name under a city-wide figure.
- [ ] No stand-in suggests the wrong event: a beach under a plane crash, a jet wing echoing a viral fake, a gavel with
      no court involved.
- [ ] No stranger's body stands in for a named person, such as an adult hand on "16 настай Даариймаа".
- [ ] Readable brands under a negative claim are blurred.

**Tags and timing**
- [ ] АРХИВ is a real picture of the place or person named; ЖИШЭЭ is generic. The Capitol under "Конгресс" is АРХИВ.
      Evening traffic in another district under a named road is ЖИШЭЭ.
- [ ] Every window registers (at least 0.7 s clear of the crossfades), and none overstays. A still held 8.9 s across two
      sentences was too long; so was a 5.3 s clip that ran out of action.
- [ ] No clip runs out before its window ends, which freezes it.
- [ ] A story about deaths stays calm. The next segment's wipe and whoosh do not start on its last word, and no music
      hit lands like a slam on its first picture.

**Captions and voice**
- [ ] The lit word never goes dark while the voice speaks, as with "доллар" after "$17 тэрбум". `Captions.tsx` bridges
      gaps under 0.5 s; check the remaining ones.
- [ ] Abbreviations and numbers are spoken as words. "АНУ" read as English letters on the world take.
- [ ] The hook shows no karaoke caption under the title, so the cover has one block of text.

**Credits and licences**
- [ ] Every used file is in `CREDITS.md` and in the credit comments; unused ones are not.
- [ ] Each comment is under 2,200 characters.
- [ ] CC BY 2.0 and 3.0 works carry the licensor's title, not the Commons file name. «Parliament of Mongolia», not
      "Government Palace of Mongolia".
- [ ] The caption names the CC BY 2.0 and 3.0 authors, as prominently as the elevenlabs.io credit.
- [ ] Nothing points to "comment 4–6": Instagram does not keep comments in order. Say "in the comments", and pin them.
- [ ] Credits reach the other platforms through a link in the description, since comments do not travel.
- [ ] Each licence is still what it was: one Flickr photo had become NC-ND since its Commons review.
- [ ] The caption credits elevenlabs.io in its first line. Raise the free plan's missing commercial licence only when a
      new take is needed (`voice.md`): the user has already decided.

**Technical** (most of it is in `check_master.py`)
- [ ] BT.709 colour that really is BT.709. Faces looked warm and category colours shifted before `master.sh`
      converted it.
- [ ] No black or missing first frames, and the frame count matches the render: a bad join once lost frames 0, 1
      and the last one.
- [ ] No 24 or 25 fps clip padded to 30 fps by repeating frames.
- [ ] No very soft picture. A 720p source shown full screen is 2.7× upscaled; 1080p cropped to 9:16 is 1.8×.
- [ ] Frame 0 already shows the title, since some apps use it as the default cover.
- [ ] The hook's date line (`edition.json`) is this edition's day, the same as the caption's first line.
- [ ] The hook's teaser is this edition's #1 headline and reads on the 1.5 s cover; the outro shows the share and
      comment lines.
- [ ] Every fact that moved on since voicing has its `update` chip, and the caption its bracket.
- [ ] #3, #2 and #1 each say one sentence of analysis, not what the picture shows.
- [ ] `out/<ed>-story.mp4` ends before the next wipe and shows «Бүтэн ТОП 5 — Reels дээр».
- [ ] The outro's blurred pictures do not cut just before the end: they step every 26 frames.
