# Cut and Edit — DaVinci Resolve 21

The Cut and Edit pages are Resolve's editing workspaces (Cut = streamlined/fast, Edit = full NLE). This covers v21's editing, keyframing, text/subtitle, multicam, replay, and timeline improvements.

## Contents
- Canva Affinity .af File Support
- Enhanced Retime Keyframing Controls
- Keyframe and Add Curves for Selected Clips
- New Keyframing Ease Options (Step In/Out, Loop, Ping Pong, Reverse, Shape Box)
- Keyframe Fusion Effects, Generators and Text Tools in the Keyframe Editor
- Subframe Support for Audio Keyframing and Markers
- Support for OGraf HTML Graphics and Lottie Animations
- Font Browser / Show Font Previews / Spell Checking / Emoji and Color Fonts
- Multicam improvements
- Replay improvements
- Audio, timeline, subtitle, and timecode improvements

## Canva Affinity .af File Support
Canva Affinity `.af` files decode natively. On import to the Media Pool they're **flattened and rasterized** and usable as a still. On the timeline you can split them back into layers:
1. Select the `.af` clip on the timeline.
2. Right-click → **Split Layers in Place** — the first layer grouping expands to new video tracks.
3. Right-click a resulting layer → **Split Layers in Place** again to subdivide further.

Recombine layers via a **compound clip**. Saving changes in Affinity auto-updates the clip in Resolve — but major layer-grouping/hierarchy changes may not reflect correctly; re-import the `.af` in that case.

## Enhanced Retime Keyframing Controls
The Retime parameter controls in the Keyframe Editor now use the same **bezier easing** as other parameters, enabling smooth retime effects like easing into a freeze frame or non-linear speed ramps.

## Keyframe and Add Curves for Selected Clips
Keyframe editing works with **multi-clip selection**. Select the clips, enable Keyframe mode, adjust keyframes directly. Stacked clips show keyframes concurrently; side-by-side clips show them sequentially.

## New Keyframing Ease Options
Set per-keyframe or between-keyframe interpolation via the Keyframe Editor:
- **Step In / Step Out**: instant value change with no interpolation (e.g. a ticking clock hand). Multi-select keyframes → **Step In** or **Step Out** icons at the top of the Keyframe Editor. Step In holds the previous keyframe's value then jumps; Step Out jumps at the keyframe then holds until the next.
- **Loop**: duplicates the selected keyframes' motion along the whole clip (e.g. a walk cycle). Multi-select → **Option Menu > Loop Type > Loop**.
- **Ping Pong**: like Loop but reverses at each end (e.g. a bouncing ball). **Option Menu > Loop Type > Ping Pong**.
- **Reverse**: runs the keyframe selection backward along the same path. **Option Menu > Reverse Keyframes**.
- **Shape Box**: bound keyframes in a box and drag its edges to stretch/contract them proportionally. Select the Shape Box tool, draw the box; hold **Option** and drag a corner to skew.

## Keyframe Fusion Effects, Generators and Text Tools in the Keyframe Editor
Fusion Effects, Generators, and Text tools can be keyframed via their Fusion parameters in the Keyframe Editor — select the Fusion title/effect/transition to view properties. Limit the many parameters with **Display Selected Parameters** in the Keyframe Parameters 3-dot option menu.

> NOTE: Applies only to Fusion effects on the Cut and Edit pages. Normal Fusion clips/compositions still use Fusion's own keyframe editor.

## Subframe Support for Audio Keyframing and Markers
Requires being almost fully zoomed in on the timeline:
- Add/move audio keyframes with subframe, audio-sample accuracy. To add: hold **Alt**, press the left mouse button to add a keyframe, drag to position, release.
- Add/move markers and duration markers between frames (clip and timeline markers).
- When zoomed in, scrub the timeline in sub-frame increments with full audio feedback.

## Support for OGraf HTML Graphics and Lottie Animations
Adds OGraf (`.json`) and Lottie (`.lottie`) HTML-based animation support (macOS and Windows). Drag/drop `.json` or `.lottie` into the Media Pool or straight onto the timeline — treated as a rendered animation clip, with alpha/transparency recognized (drop over another layer to composite; works as a stinger/transition). Fusion adds the **OGrafLoader** node to load OGraf/Lottie files into a composition.

## Font Browser for Choosing Text and Subtitle Elements
Launch via the Font Browser icon near the font-selection box in text tools. Select a font → **Select** to load it. Clicking a font selects the whole **family**; step styles via small forward/back arrows (Thumbnail view) or a disclosure triangle (List view). Star a font to add it to **Favorites**.
Toolbar: **All Fonts**, **Favorites**, **Scale**, **Thumbnail View**, **List View**, **Search Bar**, **Light/Dark Mode**, **Filter** (classification/weight), **Option Menu** (Display Default Text "The Quick Brown Fox…", Display User Custom Text, Reset User Custom Text).

## Show Font Previews Preference
On by default — shows an expanded window with the font name rendered in its own typeface; selecting inserts it into the Font Field. Disable at **DaVinci Resolve > Preferences > User > UI Settings** → uncheck **Show font previews**.

## Spell Checking for all Text Elements
Multi-language spell checker; misspellings underlined red in viewer and Inspector. Right-click a word for suggestions or to ignore. Preferences at **DaVinci Resolve > Preferences > User > Language and Spelling**:
- **Spelling Check** (global on/off), **Ignore Words** (ignore list), **Ignore words with numbers**, **Ignore words with ALL CAPS**.

> TIP: Toggle off red underlines in the viewer via **View > Show Spelling Errors on Viewer**.

## Emoji and Color Fonts for Text+ and MultiText
Emoji support in Text+ and MultiText — insert via **Control-Command-Space** (macOS) or **Windows key + .** (Windows). Improved support for color fonts, bitmap fonts, and font styles; with color fonts the Text+ Inspector adds **Color Palettes** controls under **Advanced Controls**.

## Multicam improvements
- **All Audio Tracks for Each Angle**: in the New Multicam Clip dialog, set **Multicam Audio** dropdown to **All Angles** to include every angle's audio tracks (e.g. 4 + 5 = 9 tracks available).
- **Full Clip Extents**: check **Use full clip extents** in the New Multicam Clip dialog so all angles use their full length regardless of the multicam clip length.
- **Match Frame Improvements**: **Clip > Match Frame to Source Clip** auto-finds the underlying source clip for compound/multicam clips; works on source or timeline viewer per UI focus and exits source-timeline mode automatically.

## Replay improvements
- **Recent Five Minute** button: opens only the last five minutes of a growing live file in the viewer.
- **Timeline Selection from Search Dial**: hold the timeline button and rotate the search dial to pick among the last ten timelines.
- **Independent Start and End Stingers**: click the link icon to unlink, then drag different animations to the start/end boxes. Re-link to make end match start.
- **Title Palette — Up to Six Favorite Titles**: **Titles tab option menu > Show Titles Palette**, drag templates into the six numbered slots, trigger via the matching Replay Editor title buttons.

## Audio, timeline, subtitle, and timecode improvements
- **Mono Audio on Stereo Tracks**: a mono clip on a stereo timeline now plays on **both** L and R channels (previously left only); shown darker on the right channel in Fairlight.
- **Improved Waveforms, Markers and Fades for Shorter Tracks**: on small tracks, waveforms stay visible, markers shrink (don't vanish), fade handles/transitions stay usable, status icons and clip names don't overlap, and clip names can be turned off.
- **Source Timelines Support Destination Track Selectors**: limit tracks in source timelines during dual-timeline editing.
- **DRT Timeline Import Link/Conform**: importing a `.drt` opens an **Import Timeline** dialog with a checkbox to set project settings from the timeline, plus **Automatically link to existing media pool clips**.
- **Compare Timelines with Backup Snapshots**: right-click a timeline → **Compare with Timeline Backup** to open the Compare Timeline window (stacked, differences highlighted; choose the backup from the dropdown).
- **Subtitle Inspector Find and Replace**: click the search icon (upper right of the subtitle Inspector). Choose contains-text vs whole-word, type the term, **Search**; found terms highlight yellow in the Caption tab with back/forward arrows and a hit counter. Check **Replace** for **Replace** / **Replace All**. Click any caption to load it into the Caption box.
- **Tracks Index Show/Hide Tracks**: click the eye icon left of a track in the Edit-page Tracks Index.
- **Edit EDL Clip Name in the Edit Index**: right-click the Edit Index column header → enable **EDL Clip Name**, then click in the column to edit.
- **Audio Transcription External Subtitle Word Timing**: word-timing analysis on manually entered or imported captions (no need to generate subtitles in Resolve). To retime a caption: select it → Video Inspector **Caption** tab → **Update Word Timings**. For a whole track: right-click the subtitle track header → **Synchronize Word Timings**. Import + analyze: right-click a media-pool clip → **AI Tools > Audio Transcription > Import and Detect Timing**.
- **IntelliScript Supports Final Draft Imports**: import Final Draft `.fdx` (in addition to plain text) to match and generate a timeline from a script using media-pool clips.
- **Timecode Display can Show Frames, Subframes or Audio Samples**: right-click the Edit-page Timeline timecode display → choose Frames / Subframes / Audio Samples.
- **2x Faster Speed Warp Metal (macOS)**: a Metal option for Motion Estimation in the Retime and Scaling controls, accelerating Neural Engine Speed Warp.
- **Select all Transitions**: **Timeline > Select Transitions** selects all transitions in the timeline or an in/out range (limitable by track selectors).
- **Paste and Remove Attributes**: Clip Color, Markers, and Flags are now Paste/Remove Attributes parameters. The Crop section adds a **Retain Image Position** checkbox (lock crop when resizing with Transform).
- **Switch Audio Channels for Multiple Clips**: select audio clips → right-click → **Audio Channel** in the context menu.
- **Source Tape Supports Stereoscopic 3D and Multicam**: the Edit-page Source Tape Viewer now supports these clip types.
- **Subtitle Fade Controls**: subtitle clips have fade-in/out handles like video/audio clips — drag either side to set fade length.
