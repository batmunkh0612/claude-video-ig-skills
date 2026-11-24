# General Improvements — DaVinci Resolve 21

App-wide, project, delivery, and codec improvements that span pages.

## Background Rendering
Resolve 21 can render certain heavy operations in the background so you can keep working: **background renders, quick exports, proxy generation**, plus background analysis for **transcription** and **audio classification**. **Disabled by default** (can heavily load the system). A bottom-toolbar popup monitors progress.

Configure at **DaVinci Resolve > Preferences > System > Background Tasks**:
- **Background Render**: **Enable background renders** (on/off); **Pause background renders on foreground activity** (pauses background work while you actively use the UI).
- **Tasks Options**: **Transcription**, **Proxy Generation** (choose which operations go to the background).

## Expanded Data Burn-In Window
Overhauled Data Burn-In with more powerful fields and positioning. Access at **Workspace > Data Burn-In**; choose the **Project** tab (applies to all timeline clips) or **Clip** tab (selected clip only). Three columns:
1. **Metadata fields** (left): list of common fields + search + alphabetical sort; click **+** to add a field to the middle column.
2. **Burn-In Fields** (middle): format the field's content — combine typed text, metadata fields, and custom metadata tags (type **%** then the field name → pick from the dropdown). Each field has an on/off toggle plus a master toggle; **Add** creates blank fields. Select a field to set its Overlay Controls.
3. **Overlay Controls** (right): **Display Length** (Entire Clip / Frames), **Display During** (First / Last + frame length), **Font**, **Size**, **Alignment** (Left/Center/Right), **Color**, **Text Opacity**, **Background Color**, **Background Opacity**, **Placement** (position icons), **Position X/Y**.

Press **Save** to activate the burn-in.

> TIP: For a logo, add a logo metadata field from the left column, then click **Import** in the Overlay Controls to choose the image; reposition via the other Overlay Controls.

## Searchable Preferences and Project Settings
Both Preferences and Project Settings now have search bars. Start typing a setting name; click a match to jump to its page (the setting is briefly highlighted).

## Multi User Projects Support Dynamic Project Switching
Dynamic Project Switching now works with multi-user projects — copy/paste between projects instantly by loading all projects into RAM simultaneously.

## Up to 3x Faster File Sync Performance to Blackmagic Cloud
Roughly 3× faster file syncing to Blackmagic Cloud.

## Codec Support
New codec/format support in v21:
- Enhanced, extended, and faster **MXF growing file** support for broadcast.
- **MXF OP1a** support for MPEG-2 bitrate and other encode options.
- **Canon CR3** decode + RAW control.
- **Fujifilm RAF** decode + RAW control.
- **Apple ProRAW** decode.
- Improved **Nikon NEF** decode.
- Improved **Sony ARW** decode.
- Improved **EXIF** metadata support for stills.
- **HDR Vivid** supplementary IMF ISXD package support.
- **MainConcept H.265 and MV-HEVC** 4:2:0 and 4:2:2 encode.
- **Intel QuickSync** H.264 4:2:2 and AVC-intra decode.
- **Intel QuickSync AV1** 4:4:4 encode.
- **MV-HEVC** decode on Nvidia systems.
- Encode support for multi-output audio-only **ambisonic** formats.
- **Windows ARM** H.265 4:2:2 10-bit decode.
- Per-render-job option to override **RCM or ACES** outputs.
- **HEIF** encode on macOS and Windows.
