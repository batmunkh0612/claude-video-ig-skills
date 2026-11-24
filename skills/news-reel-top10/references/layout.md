# Layout: what is on screen, and where

The user asked for almost no text on screen. Each story shows four things:
- the rank row;
- the headline, with a tiny АРХИВ/ЖИШЭЭ tag under it;
- the spoken captions;
- the full-screen pictures.

Sources, picture credits and caveats go in the caption and comments, never on screen. The caveats are also spoken.

## Positions (1080×1920 frame)

These were measured from the user's own Instagram screenshot (iPhone, 2026-11-04). On a tall phone Instagram shows
the frame at 0.9375× and crops about 47 px off each side, so text keeps 96 px from the sides.

| Element | Position | Code | Why |
|---|---|---|---|
| Rank, edition label, countdown bar | y 146–218, x 200–880 | `src/kit/Backdrop.tsx` (`TopBar`) | Between Instagram's back arrow and "+" icons (y 157–208), like a story bar. |
| Headline | from y 290, x 96, 888 wide; 72 px, or 64 px over 40 characters | `src/scenes/StoryCard.tsx` (`HEADLINE`) | Right under the rank row, inside the home feed's 4:5 crop (y 285–1635). |
| АРХИВ / ЖИШЭЭ tag | under the headline, 24 px | `StoryCard.tsx`, `tag()` in `Media.tsx` | Two words: АРХИВ or ЖИШЭЭ, then ЗУРАГ or БИЧЛЭГ. Readable but small. It switches mid-crossfade, with the picture. |
| Faces | about y 600–1100 | `tools/frame_photos.py` (face 44% down) | Between the headline and the captions. |
| Captions | end at y 1630, x 96, 804 wide; 48 px, at most 24 characters a chunk | `src/kit/Captions.tsx` | Just above the profile row (y 1700), left of the like, comment and share column (x 920 on). |
| Darkening | top 0.78 → 0 by y 660; bottom 0 at y 1240 → 0.85 | `src/kit/Media.tsx` | Keeps the text and Instagram's own buttons readable over bright pictures. |
| Hook | "ТОП 10" at y 330; edition label (104 px, yellow) at y 900; from 0.4 s the teaser at y 1180, x 96–984: «ЭНЭ ДУГААРТ» (26 px, yellow) over #1's headline (60 px; the best story not about deaths, when #1 is) | `src/scenes/Bookends.tsx` (`Hook`) | The title shows from frame 0, so any frame works as the cover; the teaser is on the 1.5 s cover and holds viewers to #1. |
| Outro | "Өдөр бүр шинэ мэдээ" at y 600; **AI TV** (120 px, yellow) at y 880; under it, 28 px, "Эх сурвалж, зургийн эрх: коммент дээр"; at y 1180, white Manrope, «Найздаа илгээгээрэй» (46 px) and «Аль нь гайхшруулав? 1–5 гэж бичээрэй» (40 px) | `Bookends.tsx` (`Outro`) | Over the night's pictures, blurred. No captions, no rank row. The pointer to the credits is not a credit, so it stays; the two lines ask for shares and comments, which are what reach follows. |
| Correction chip | under the АРХИВ/ЖИШЭЭ tag: yellow, 26 px, «ШИНЭЧЛЭЛ » and the story's `update` | `StoryCard.tsx` | A fact that moved on after voicing, fixed by a re-render without a new take. |
| Story clip card | x 96–984 from y 1290: «Бүтэн ТОП 5 — Reels дээр» (44 px, yellow) and «@mongolianaitv профайл руу орж үзээрэй» (30 px) | `StoryEnd` in `Bookends.tsx`, `tools/story.sh` | Only in `out/<ed>-story.mp4`, over its last 3 s, above the captions. |

Things the user removed on purpose; do not bring them back:
- the outro's "script, voice: AI · elevenlabs.io" line, which "looked bad" (the credit stays in the caption);
- the FOLLOW button;
- on-screen credits and sources.

## Ad safe-zone guides are not the target

Published safe zones are made for ads. They keep a big bottom margin for the ad's call-to-action button, and following
them put the captions far too high. Organic Reels show only the profile row and the caption line there. For reference:
- **Meta Reels ads:** keep the top 14%, the bottom 35% and 6% of each side free.
- **YouTube Shorts ads:** keep 288 px at the top, 672 px at the bottom, 48 px on the left and 192 px on the right.
- **TikTok:** publishes its safe zone only as files.

Sources: [Meta Ads Guide, Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels),
[Google Ads video specs](https://support.google.com/google-ads/answer/13547298),
[TikTok In-Feed Ads specs](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads).

**Cross-posting:** before posting on TikTok or YouTube Shorts, check the bottom captions against TikTok's caption text
and YouTube's title row. Both sit higher than Instagram's profile row.

## When the user sends a screenshot

They judge the layout on their phone, so a screenshot from them beats any guide.

1. Render a still of the same moment:
   ```bash
   npx remotion still src/index.ts NewsTop10 out/still.png --frame=300 --props='{"edition":"mongol"}'
   ```
2. Find two things in both pictures, far apart, such as the headline's top edge and the captions' bottom edge.
   - The scale is their distance in the screenshot divided by their distance in the still.
   - The offset is the screenshot y of one of them minus the scale times its frame y. Work out x the same way.
3. Map Instagram's own icons and rows into the frame: frame y = (screenshot y − offset) / scale.
4. Move the elements, render the still again, and compare it with the screenshot side by side.

## Look and motion

- **Colours:**
  - Each category has one colour (`CATEGORIES` in `src/theme.ts`). It is used for the rank, the lit caption word and
    the wipe panel that sweeps over the cut into each story.
  - Flat, solid colours only: no gradients as backgrounds, and no blue-purple grounds. The ground is the dark
    backdrop (`Backdrop.tsx`); the category accents (rank, lit word, wipe) may be blue.
- **Motion:**
  - Photos zoom slowly about their subject; clips play as they are.
  - Pictures crossfade over 12 frames.
  - A shake is only ever a short hit, never a long wobble.
- **A story about deaths (`tone: "somber"`):**
  - no wipe, slam or effects;
  - the music all but drops out;
  - pictures desaturated to 50%;
  - the lit caption word is white;
  - 20 more frames of silence after it.
- **Brand:** the outro says **AI TV**; it said @corex.software until 2026-11-04. To rebrand, edit `Outro` in
  `src/scenes/Bookends.tsx` and the AI TV line in `prompts.md`.
