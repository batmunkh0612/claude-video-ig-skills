---
name: davinci-resolve
description: >-
  Reference for DaVinci Resolve 21 (Blackmagic Design) — editing, color grading,
  Fusion VFX, Fairlight audio, the Deliver page, and the new Photo page for stills.
  Use this skill WHENEVER the user asks how to do something in DaVinci Resolve or
  mentions Resolve / DaVinci, color grading, the Photo page, Fusion nodes, Fairlight
  audio, AI tools (IntelliSearch, CineFocus, Magic Mask, Face Reshaper / Face Age
  Transformer, Blemish Removal, UltraSharpen, Motion DeBlur, Speech Generator, Slate
  ID), multicam, keyframing/retiming, HDR/ACES/Dolby Vision color management, USD or
  3D in Fusion, immersive VR180/VR360, subtitles/transcription, codecs/rendering, or
  any video editing/finishing/grading task that maps onto Resolve — even if they do
  not name the exact feature. Covers what is new and notable in version 21. Prefer
  this skill over generic answers for any Resolve how-to, troubleshooting, or
  "where is X / how do I X" question.
---

# DaVinci Resolve 21

DaVinci Resolve is Blackmagic Design's all-in-one post-production application:
editing, color correction, Fusion visual effects, Fairlight audio, and now a
dedicated **Photo** page for still-image editing — all in one tool, sharing one
media pool and timeline model.

This skill distills the **DaVinci Resolve 21 feature set** (April 2026). Use it to
answer how-to questions, explain where a control lives, outline a workflow, or guide
the user step-by-step. The detail lives in `references/` — this file orients you and
routes you to the right one.

## The page-based mental model

Resolve is organized into **pages**, each a workspace for one stage of post. The page
buttons sit at the bottom of the window. Knowing which page owns a task is half the
battle — route the user there first.

| Page | Owns | Reference |
|------|------|-----------|
| **Media** | Import, organize, bins/smart bins, metadata, clip attributes | [media.md](references/media.md) |
| **Cut** | Fast editing (streamlined, single-timeline) | [cut-edit.md](references/cut-edit.md) |
| **Edit** | Full NLE editing, timelines, transitions, titles, subtitles | [cut-edit.md](references/cut-edit.md) |
| **Fusion** | Node-based VFX, motion graphics, compositing, 3D/USD | [fusion.md](references/fusion.md) |
| **Color** | Node-based grading, scopes, color management, HDR | [color.md](references/color.md) |
| **Fairlight** | Audio post, mixing, tracks/buses | [fairlight.md](references/fairlight.md) |
| **Deliver** | Render/export queue | see general.md (rendering) |
| **Photo** | Still-image editing + grading (new in 21) | [photo.md](references/photo.md) |

Two cross-cutting layers ride on top of the pages:

- **AI tools** — IntelliSearch, CineFocus, Magic Mask, Face tools, Blemish Removal,
  UltraSharpen, Motion DeBlur, Speech Generator, Slate ID → [ai-tools.md](references/ai-tools.md)
- **Resolve FX** — GPU effects usable across Edit/Color/Fusion/Photo (Video Collage,
  Picture-in-Picture, and many more) → [resolve-fx.md](references/resolve-fx.md)
- **Immersive** — VR180/VR360 and Apple Immersive stereoscopic workflows → [immersive.md](references/immersive.md)
- **General** — rendering, data burn-in, preferences, project settings, codecs,
  Blackmagic Cloud sync → [general.md](references/general.md)

## How to route a question

Match the user's intent to a reference file, read that file, then answer from it. Do
not guess at menu paths or parameter names — the references carry the exact terms.

- "How do I edit / grade / retouch **photos** in Resolve?", camera tethering,
  photo albums, Lightroom import, Quick Export of stills → **photo.md**
- Searching footage by content/people, generating a voice, adjusting focus after the
  fact, retouching faces, sharpening, deblurring, slate logging → **ai-tools.md**
- Cutting, trimming, transitions, **keyframing/retiming**, titles & **text**,
  **subtitles/transcription**, **multicam**, replay, Canva/Affinity import → **cut-edit.md**
- Importing & organizing media, **bins / smart bins**, ratings, metadata, clip
  attributes, offline clips, poster frames → **media.md**
- **Grading**: primaries, nodes, node stacks/layers, qualifiers, power windows,
  trim passes, **HDR / ACES / Dolby Vision**, scopes, color management, Film Look
  Creator, Magic Mask as a matte → **color.md**
- Compositing, **Fusion nodes**, macros, **USD / 3D**, projectors, relief maps, deep
  images, Cryptomatte, OGraf/Lottie graphics, Krokodove → **fusion.md**
- **Audio**: tracks, buses, **folder tracks**, mixing, Fairlight navigation → **fairlight.md**
- **VR180 / VR360 / Apple Immersive**, stereoscopic 180/360 → **immersive.md**
- A specific **Resolve FX** (Video Collage, Picture-in-Picture) → **resolve-fx.md**
- **Rendering / export**, background render, **data burn-in**, searchable
  preferences, dynamic project switching, **codec support**, cloud sync → **general.md**

## What is genuinely new in version 21 (headline list)

Lead with these when the user asks "what's new in 21" — each is detailed in its reference:

- **Photo page** — full still-image management + grading, camera tethering,
  IntelliSearch, Photo Albums that flow stills into Cut/Edit/Color/Fusion at native res.
- **New AI tools** — IntelliSearch (content search), CineFocus (post focal-point /
  depth-of-field), Face Age Transformer, Face Reshaper, Blemish Removal, Slate
  Finder/ID, UltraSharpen, Motion DeBlur, AI Speech Generator (text-to-speech voices).
- **Color** — MultiMaster Trim Manager, node graphs as a Layer List, node stacks up
  to 8 layers, Film Look Creator Aurora preset, Magic Mask 2 as external matte,
  customizable HDR scopes, Adobe RGB support.
- **Fusion** — Krokodove toolset (70+ graphics), improved Macro Editor, USD SDK 25.11
  / Hydra 2.0, uProjector & uCatcher, Relief Map tools, deep-image color, audio-driven
  animation, color fonts/emoji in Text+.
- **Edit** — enhanced retime keyframing, keyframe ease options, OGraf HTML graphics &
  Lottie animations, font browser, spell checking, subtitle find-and-replace.
- **Fairlight** — Folder Tracks for organizing large mixes.
- **General** — background rendering, expanded data burn-in, searchable preferences,
  3× faster Blackmagic Cloud sync, new codec support.

## Answering style

- Resolve is GUI software. Answers are workflows: *which page → which panel → which
  control → which steps*. Cite exact menu items and parameter names from the references.
- When a feature spans pages (e.g. a still graded on Color but exported on Deliver),
  say so — the page model is how users navigate.
- The references are written from the v21 guide. If asked about something not covered
  (older versions, the scripting/API, hardware panels in depth), say it is outside
  this reference and answer from general knowledge, flagged as such.
- This is a features reference, not a substitute for hands-on testing. For
  version-specific exactness (a menu that moved, a shortcut), note it may vary by build.
