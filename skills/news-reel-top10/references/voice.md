# Script and voice

## The script file

`editions/<ed>/script.txt` holds one line per spoken line, `N: caption | spoken`. Lines starting with `#` are comments.

| Line | What it is |
|---|---|
| 0 | The hook: "Сүүлийн 2 хоногийн топ 10 мэдээ!" |
| 1–10 | The stories from #10 to #1. Line N is rank 11 − N. |
| 11 | The outro: "Өдөр бүр шинэ мэдээ авахыг хүсвэл биднийг дагаарай." |

- **The caption** is what the subtitles show. Digits, %, ₮ and Latin names are fine there.
- **The spoken part** is the same sentences written for the voice, with one Eleven v4 tag in front, such as
  `[excited]`.
  - The tools align the caption words to the spoken ones, so "1,363" in the caption still lights up while the voice
    says "мянга гурван зуун жаран гурван".
- **`@world` as the spoken part** reuses that line of the world edition's take. Lines 0 and 11 of every script are
  `@world`, the world script's too, so a take only pays for its ten stories.
  - The template bundles the world hook and outro: lines 0 and 11 of `editions/world/lines.json`, and
    `public/audio/vo/world/line-00.wav` and `line-11.wav`. Keep all four whenever an edition is overwritten.
- **The world example** was voiced before the no-Latin-letters and 42-character headline rules: Latin names and "АНУ"
  remain in it. Copy the style of `editions/mongol`.

## Writing the spoken part

The voice (Brian on Eleven v4, `language_code: mn`) reads exactly what it is given. Each rule below fixes something
it got wrong once.

- **Spell out every number, date, unit, currency and abbreviation in words:**

  | Caption | Spoken |
  |---|---|
  | 16 настай | Арван зургаан настай |
  | 57%-иар | тавин долоон хувиар |
  | $115 тэрбум | нэг зуун арван таван тэрбум доллар |
  | 7–10 мянган | долоогоос арван мянган |
  | 22-ын товчоо | хорин хоёрын товчоо |

- **Spell out abbreviations.** "АНУ" was read as English letter names ("эй-эн-ю"), so it is spoken as "Америкийн
  Нэгдсэн Улс" (the world master still has this on lines 4, 9 and 10). "УИХ" becomes "Улсын Их Хурал".
- **Write Latin names as Mongolians say them:** MongolZ becomes "Монголз", Counter-Strike "Каунтер Страйк". No Latin
  letters stay in a spoken part.
- **Tags:**
  - `[serious]` for deaths and harm, with no exclamation mark;
  - otherwise `[neutral]`, `[calm]`, `[warm]` or `[excited]`, to fit the story.
  - Tags cost credits like any other characters, so drop `[neutral]` and `[calm]` when credits are short.
- **Length:** the voice speaks about 17 characters a second.
  - **Mongolian edition:** aim at 100–130 spoken characters per story (6–8 s). It averaged 128 (7.4 s), for an
    87 s reel.
  - **World edition:** aim at 150–200 (9–12 s). It averaged 202 (12.3 s), with one story of 384, for 138 s.
  - Shorter reels hold attention better. If a reel runs long, ask the user before cutting stories.
- **News Mongolian:**
  - Plain and neutral, the fact first.
  - Attribute anything unconfirmed ("гэж мэдээлжээ", "гэж мэдэгдэв").
  - No opinion.
  - No names of suspects, victims or minors unless officials named them.
- **One fact the caption states is one fact the voice says.** A reviewer checks that both say the same thing.

## Credits: count before you spend

```bash
EDITION=mongol secret exec -- python3 tools/credits.py
```

- It writes `editions/<ed>/elevenlabs-paste.txt`: the spoken parts of the lines the take holds, with their tags, a
  blank line between lines.
- It prints what a take of that costs. The API bills every character sent, tags and blank lines included: a 2,246
  character paste cost about 2,250 credits.
- With the key it also prints the balance, which costs nothing (`GET /v1/user/subscription`).
- Forced alignment costs about 150 credits more per take, and speech-to-text costs about the same per call.
  - A review workflow that re-transcribed clips once spent about 1,350 credits.
  - So **no agent other than the one making the take calls ElevenLabs**; reviewers read `lines.json` instead.
- The free plan has 10,000 credits a month. This account resets on the 2nd. A full edition costs 1,300–2,400.

Never spend credits without the user's go-ahead. Tell them the cost and the balance, then ask.

## Making the take

There are three ways. All end with `public/audio/vo/<ed>/full-take.mp3`.

1. **Through the API**, with the premade voice Brian:
   ```bash
   EDITION=mongol secret exec -- uv run tools/tts_api.py
   ```
   - It sends the paste as one take: `eleven_v4`, `language_code: mn`, stability 1.0, similarity 1.0, speed 1.1.
   - One take of the whole script keeps the voice consistent across lines.
   - It refuses to run when `elevenlabs-paste.txt` no longer matches `script.txt`, so an edit made after the cost was
     shown cannot be voiced from the old text. Run `credits.py` again, and quote the new cost.
   - Run it in the background, or with a 10-minute timeout. If it is ever cut off, do not run it again: the take may
     already be made and paid for. Look for it with `fetch_take.py` (free) first.
2. **By hand in the ElevenLabs web app.**
   - The free API refuses library voices such as Russ (HTTP 402), but the web app allows them.
   - The user pastes `elevenlabs-paste.txt` into **Text to Speech**, picks **Eleven v4** and the voice, and clicks
     **Generate**.
3. **From the history**, without downloading by hand:
   ```bash
   EDITION=mongol secret exec -- uv run tools/fetch_take.py        # recent takes, and how well each matches the paste
   EDITION=mongol secret exec -- uv run tools/fetch_take.py <id>   # save that one
   ```
   - Web takes appear as twins, `eleven_v4` and `eleven_v4_exp`. Take the plain `eleven_v4` one.

## Cutting and aligning

```bash
EDITION=mongol secret exec -- uv run tools/vo_mn.py public/audio/vo/mongol/full-take.mp3
```

- It force-aligns the take to the spoken text and cuts each line between the pauses into `line-XX.wav`. It writes
  `editions/<ed>/lines.json`, with the timings on the caption words, and adds the `@world` lines from the world
  edition.
- The aligner's answer is cached in `full-take.align.json`, so cutting the same take again is free.
- **"aligned N words, script has M"** means the take does not say what the script says.
  - Run `fetch_take.py` to see the word diff.
  - Fix the script to match the take, or make a new take.
- **Check what it prints:** every line's duration, and each word's start.
  - A line much longer or shorter than its neighbours, or words bunched at one time, needs a listen.
  - Use `earshot` if it is installed.
- The voice is confirmed only by listening, or by the user listening. Never claim a pronunciation is right from the
  text alone.

**Silent preview before the voice exists:** `EDITION=mongol python3 tools/placeholder_lines.py` writes estimated
timings (0.36 s a word). Then `npm run studio:mongol` shows the whole edition, and the missing voice is simply skipped.
A line already recorded with the same caption keeps its take, so the shared hook and outro survive a preview.

## The licence

- The free plan has no commercial licence, and output must credit "elevenlabs.io". Here that credit is the caption's
  first line.
- The brand account is commercial, so a paid plan (Starter or higher) is needed. Takes made on the free plan do not
  become commercial after upgrading: they must be made again.
- The user decided on 2026-11-05 to stay on the free plan for now. Upgrading is their call; bring it up again only when
  a new take is needed.
