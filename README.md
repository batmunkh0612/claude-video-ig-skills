# Claude Code: video, audio and Instagram skills

Claude Code skills for making video, sound design and Instagram posting, plus the plugins they work with.

## Install

```bash
git clone --recurse-submodules https://github.com/developerstoicedu-lang/claude-video-ig-skills
cp -R claude-video-ig-skills/skills/* ~/.claude/skills/
```

## Skills in this repo (`skills/`)

| Group | Skills |
|---|---|
| Video | `news-reel-top10`, `business-motion-film`, `launch-motion`, `davinci-resolve`, `ffmpeg-analyse-video` |
| Sound | `real-sfx` |
| Instagram | `instagram-api`, `ig-audit`, `ig-caption`, `ig-carousel`, `ig-comment`, `ig-dm`, `ig-human`, `ig-plan`, `ig-profile`, `ig-reel`, `ig-reply`, `ig-repurpose`, `ig-story`, `ig-viral` |

## Third-party skills (git submodules in `vendor/`)

| Skill | Source | Install |
|---|---|---|
| `earshot`, `real-sound` (lets Claude "listen" to audio) | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot), MIT | follow its README |
| `video-shotcraft` | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | `cp -R vendor/video-shotcraft ~/.claude/skills/` |

## Plugins used alongside

Turn these on from the claude.ai plugin catalog: `video-cleanup`, `remotion`, `ffmpeg-llm`, `watch-video`.

## Not included

- Sound effect files from paid libraries (`news-reel-top10/template/public/audio/sfx-real`) and voice-over renders. Use your own sounds.
- `real-sfx` needs the CC0 `uisfx` pack: `cd ~/.claude/skills/real-sfx && mkdir -p vendor && npm i --prefix vendor uisfx`.
- Account IDs were replaced with placeholders (`<IG_USER_ID>`, `<FB_PAGE_ID>`, `<META_APP_ID>`). `ig_publish.py` reads `IG_USER_ID` from the environment.
- Secrets are never stored here. The skills expect the `secret` CLI (`secret run IG_TOKEN -- ...`) or env vars such as `ELEVENLABS_API_KEY`.
