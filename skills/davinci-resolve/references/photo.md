# Photo Page — DaVinci Resolve 21

The Photo page (new in v21) is a fully integrated still-image editor: manage, organize, and grade photos with Resolve's color-management and grading tools, then flow stills at native resolution into the Cut, Edit, Color, and Fusion pages via Photo Albums.

> NOTE: All grades and effects for still images within albums are applied at the **source level** — grades are shared across all albums within a project, similar to remote grades.

## Contents
- The Interface Toolbar
- The Media Pool (bins, smart bins, importing, searching)
- Effects Library
- Photo Albums (filtering, thumbnail icons, versions)
- The Viewer (top/bottom toolbar, Lightbox, Hand mode)
- Transform / Crop / Overlay toolbars
- Quick Export
- Metadata Editor
- Capture (camera tethering)
- Inspector (Scopes, RAW, Photo, Effects, File)
- Adding LUTs
- Exporting from the Deliver page
- Photo Editing Example (CineFocus + Film Look Creator)
- Keyboard Shortcuts
- Native RAW Support / Collaboration / Color panels / AI / GPU export / Reduced resolution

## The Interface Toolbar
At the very top of the Photo page. Buttons, left to right:
- **Media Pool**: opens/hides a smaller Media Pool with all project images.
- **Effects Library**: opens/hides transitions, generators, and effects.
- **Photo Album**: opens the Photo Album at the bottom of the interface.
- **Quick Export**: opens the Quick Export dialog.
- **Metadata**: shows/hides the Metadata Editor.
- **Capture**: shows/hides the tethered-capture interface.
- **Inspector**: shows/hides the Inspector (RAW + debayered params, effect properties).

## The Media Pool
Shows only still-image media imported into the project, plus your albums — no video, audio, timelines, or effects clips (those still exist, just hidden). Click the **Bin list** (upper left) for a hierarchical bin view. Defaults to a single **Master** bin; add bins via the Bin List → **+ Add Bin**. Rename by double-clicking the name or right-click → **Rename Bin**. The browser area shows the selected folder's contents; displayable in **Thumbnail** or **List** view (List can sort by a subset of Metadata Editor fields).

### Importing photos
Click the **Import Media** list icon at the top of the Media Pool, then choose:
- **Import Media**: file requester for selected photos.
- **Import Media Folder**: imports all photos in a folder.
- **Import from Photos** (macOS only): pick from the macOS Photos app.
- **Import from Lightroom**: imports an Adobe Lightroom Catalog.
- **Import Blackmagic Cloud Folder**: links a Blackmagic Cloud folder.

Alternatively, right-click in the Media Pool → **Import Media**.

### Bins and Smart Bins
- **Bins**: manually populated, drag-and-drop, hierarchically nestable. Right-click the bin list → **Add Bin**.
- **Smart Bins**: procedurally populated via metadata rules. Bin list → **+ Add Smart Bin**, edit name + rules, click **Create Smart Bin**.

### Searching the Media Pool
Click the magnifying-glass icon for a search field (image names). The **IntelliSearch** feature adds AI search for people and objects typed into this field (see ai-tools.md).

## Effects Library
Hierarchical list of effects/filters by category, applied to photos.
- Enable **Hover Scrub Preview** in the Effects option menu, then hover a thumbnail to preview the effect with default parameters.
- Drag an effect thumbnail onto a photo in the Album to apply. Adjust in the Inspector's **Effects** tab.
- Search by typing in the Effects Library search bar, or press **Shift-Space** for the Effects Search dialog (clicking a result applies it to the selected photo). You can search by **Category Names** (e.g. "Stylize") and in the UI language set in Preferences > User > UI Settings.

> NOTE: All Effects are described in detail in the Resolve FX section of the DaVinci Resolve Reference Manual.

## Photo Albums
Albums are the central organizational container — a special timeline-like collection of user-curated stills. Photos are resolution- and frame-rate-independent; albums let stills interact with the other pages.

**Create**: right-click Media Pool → **New Photo Album**, or **File > New Photo Album**.
**Add photos**: select image(s) → right-click → **Add Photo(s) to Album**.
**Delete from album**: select → right-click → **Delete Selected**.

### Filtering (Photo Album icons; highlight white when active)
- **Tags**: filter by tags; right-click for Good Take / Untagged / Rejected.
- **Rating**: filter by star rating; right-click for equal/≤/≥ + exact stars.
- **Flags**: filter by flag color.
- **Color**: filter by clip color.
- **Keywords**: filter by keywords.
- **Sort Photos**: toggles ascending/descending; right-click to choose the sort metadata.

**Advanced Filtering**: dropdown next to the Photo Album tag filters by attributes like Graded vs. Ungraded, People, photos modified in the last X hours, etc.

### Thumbnail icons
- **Rainbow rectangle** around image number: a RAW or Photo operation was applied.
- **Star rating** / **Flag** (upper right) / **Color** capsule (lower right) / **Heart or X** (favorite/rejected).
- **Image Format** (lower left), **FX** (effect applied), **Transform**, **Crop** icons (lower right).

### Versions
Make edits, right-click a photo in the album → **New Version**, name it, OK. Switch versions via the same right-click menu or the dropdown at the bottom of the Photo Viewer.

> IMPORTANT: Only the currently selected version is exported in Quick Export and the Deliver page; all other versions are ignored.

### Using albums in other pages
Albums move stills at native resolution between Photo and the Cut, Edit, Color, and Fusion pages.

## The Viewer
### Top toolbar
- **Photo Album**: shows the selected image.
- **Capture Live View**: opens live view when tethered.
- **Zoom %**: viewer zoom level.
- **Album List**: current album; dropdown opens a recent album.
- **Single View**: large single viewer.
- **Lightbox**: resizable thumbnails of all album images.
- **Viewer Guides**: aspect-ratio guides, safe areas, custom rulers/guidelines.
- **Bypass Color and Fusion**: bypasses Color/Fusion effects (dropdown to bypass only one).

### Lightbox
Replaces single-photo view with resizable thumbnails of every album image. Grade any image live and see results update across the collection in real time.

### Hand Mode
Hold **H** in the viewer: image scales to 100%, drag to move. Double-click to examine pixels; double-click again to fit image to viewer.

### Bottom toolbar
- **Tools**: opens Transform, Crop, and Effects Overlay interfaces.
- **Exif Data**: ISO, Shutter Speed, Aperture, Lens.
- **Favorite** (heart) / **Untag** / **Reject** (x).
- **Version Selector**, **Rating** (1–5 stars), **Color**, **Flag**.

## Transform Toolbar
On-screen controls (drag bounding box = pan/tilt, corners = proportional resize, sides = stretch/squeeze, center handle = rotate). Also in the Video Inspector.
- **Toggle Button**, **Zoom Width/Height**, **Zoom Link**, **Position X/Y**, **Rotation Angle**, **Pitch**, **Yaw**, **Flip Horizontal/Vertical**, **Reset**.

> NOTE: On-screen controls show the original photo size underneath the grid so you can see outside the frame. Closing the toolbar applies the operation.

## Crop Toolbar
Per-side on-screen crop handles. Also in the Video Inspector.
- **Toggle Button**, **Aspect Ratio** (defaults to **As Shot**), **Lock Aspect Ratio**, **Crop Left/Right/Top/Bottom** (pixels), **Reset**.

## Open FX and Fusion Overlays
If an Open FX or Fusion effect has on-screen viewer controls, access them via the Overlay toolbar icon.

## Quick Export
A still-image-specific delivery window: pick image format (left), set parameters (right), click export.
- **Export**: entire Album or just selected photos.
- **File Name**: filename prefix.
- **Scale**: original resolution or a reduced percentage.
- **Include Metadata**.

> TIP: For greater control, use the Deliver page instead.

## Metadata Editor
Opens where the Inspector does. Header shows uneditable file name, directory, duration, frame rate, resolution, codec. Two dropdowns at top: **Metadata Presets** (left, custom sets from User Preferences) and **Metadata Groups** (right, task/workflow groupings). Editable fields below.

## Capture (Camera Tethering)
Opens the **Capture Live View** interface for tethered shooting straight into the Media Pool or an Album.

**Setup**: configure tethering on the camera (see camera manual), connect via USB. Press the **Capture** tab to connect, then the **Capture Live View** icon at the top of the viewer.

> BETA NOTES: Only **Canon and Sony** cameras are currently supported for tethered live capture.
> - macOS: Canon and Sony supported natively.
> - Windows: Canon native; Sony requires extra software (Sony Imaging Edge Desktop).
> - Linux: tethering not supported.
> - iPad: tethering not supported.
> Troubleshooting: close other apps that auto-connect to the camera; sometimes restart Resolve.

Capture image with the **shutter release** button (upper right of capture controls). Pause live view with the Capture Live View slider.

### Capture controls
- **Camera Name**, **Half Press** (locks AF), **Shutter Release**, **Aperture**, **Shutter Speed**, **ISO**, **Exposure Compensation**, **AutoFocus**, **Control Wheel**, **Enable Capture Live Preview**.

### Scopes
Identical to Inspector scopes; update in real time from camera data.

### Settings (direct camera control)
**Shooting Mode** (A/S/P/M), **Aperture**, **Shutter**, **ISO**, **Exposure Comp**, **White Balance**, **Temperature** (Kelvin), **Drive**, **Focus Mode** (AF-S/AF-C/Manual), **Focus Area** (Wide/Center/Zone), **File Settings** (RAW/.jpg/RAW+.jpg), **File Size**. Unsupported settings are grayed out.

### Production
**File Name** (text + `%` metadata variables), **Custom Name**, **Production Name**, **Location**, **Add To Bin**, **Add to Album**, **Keywords**, **Auto Select Latest Captured Image**.

### Overlay
Overlay an existing image on the live view for composition matching: **Overlay Image**, **Zoom X/Y**, **Center Position X/Y**, **Opacity**, **Flip**.

## Inspector
Edits RAW and Photo parameters, applied effects, and file metadata. Open via the Inspector tab (or just select a clip/effect if already open).

> NOTE: Tabs activate by clip type — selecting a RAW photo activates the **RAW** tab; a debayered photo (e.g. .jpg) deactivates it. The Effects tab is deactivated until an effect is applied.

### Scopes
Defaults to **Histogram** (any Resolve scope is available). Histogram controls: **RGB/YRGB**, **Gain**, **Graticule**, **Show Reference Levels** (+ **Low**/**High**), **Reset View**.

### RAW tab
Non-destructive, camera-tuned editing (grayed out for non-RAW). Controls: **Decode Quality** (Full/Half/Quarter or Project Settings), **White Balance** (As Shot + presets: Daylight, Cloudy, Shade, Tungsten, Fluorescent, Flash), **Color Space**, **Gamma**, **Temperature**, **Tint**, **Exposure** (−5..+5, ƒ-stops), **Sharpness** (0–100, 10 = unity), **Highlights** (−100..+100), **Shadows**, **Color Boost** (vibrance), **Saturation**, **Midtone Detail**, **Lift**, **Gain**, **Contrast**.

### Photo tab
For non-RAW or post-debayer adjustment:
- **Source Transform**: Zoom X/Y, Position X/Y, Rotation Angle, Pitch, Yaw, Flip Horizontal/Vertical.
- **Source Cropping**: Ratio (As Shot default), Lock Aspect Ratio, Crop Left/Right/Top/Bottom.
- **Looks**: Type (preset look filters; Default (Original) bypasses), Intensity.
- **Adjustments**: **Auto Balance** (ML one-button), Temp, Tint, Lift, Gamma, Gain, Contrast, Pivot, Midtone Details, Shadows, Highlights, Saturation (50 = unity), Hue (50 = unaltered).

### Effects tab
Adjust applied effect parameters (grayed out if none applied).

### File tab
- **File Data**: File Name, Star Rating, ISO, Shutter Speed, Aperture, White Balance, Image Format, Resolution, Color Space.
- **Metadata**: Date Created, Camera, Tag (Good/Untagged/Rejected), Keywords, Color, Name (media-pool name, not the original file), Comments, Flags, **Auto Select Next Photo**, **Next Photo**.

### Inspector Option Menu
- **Reset Photo** (Command-R), **Remove All Photo Effects** (Shift-R), **Reset Camera Raw**, **Remove and Reset All** (Shift-Command-R).

## Adding LUTs to your Photos
Right-click a photo thumbnail (Media Pool or Album) → choose a LUT from the **LUT** context menu (requires installed LUTs).

## Exporting from the Deliver page
With an Album active, clicking **Deliver** opens a stills-specific export view.
1. Set **File Naming**, **Location**, **Image Format** in Render Settings.
2. Choose **Entire Album** or **Selected Photos**.
3. **Add to Render Queue** (repeat with different settings for multiple formats).
4. **Render All**.

**Render Settings**: File Name (+ icon for metadata variables), Location, Export (Entire Album / Selected Photos).
**Photo format settings**: Format (**HEIF, JPEG, PNG, TIFF**), Bit Depth, Include Alpha Channel, **Size** (Original / Width&Height / Short Side / Long Side / Percentage 25–100% / Megapixels, + Enlarge), Resolution (ppi or ppcm), Compression, Include Metadata.
**File settings**: File Name Uses (Custom Name / Timeline name), Custom Name (+ `%` metadata variables), File Suffix, Use X Digits in the File Name.

## Photo Editing Example (CineFocus + Film Look Creator)
Workflow to make a phone snapshot look like 35mm film:
1. Use the Photo Inspector for exposure and color-balance adjustments.
2. Drag **CineFocus** onto the album image to build a virtual lens — it generates a **Depth Map**, then **Focus mode** sets aperture/depth-of-field to isolate the subject and blur the background (blur increases gradually with distance, more realistic than masking). Tune lens parameters (blades, anamorphic, chromatic aberration, lens curvature) as desired.
3. Drag **Film Look Creator** on top (two effects in tandem) — adjust halation, grain, bloom, vignetting, or apply the **Default 35mm film preset** for a filmic color profile and grain.

## Keyboard Shortcuts
| Function | Shortcut |
|----------|----------|
| Image Capture (Capture panel/Live View active) | **C** |
| Star Rating (Album + Media Pool) | **1–5** assign; **0** removes |
| Tag Clip | **S** = Good Take, **X** = Rejected (press again to clear) |
| Rotate Left / Right | **Command-[** / **Command-]** |
| Flip Horizontal / Vertical | **Shift-[** / **Shift-]** |
| Reset Photo (Inspector focused) | **Command-R** |
| Remove All Photo Effects | **Shift-R** |
| Remove and Reset All | **Command-Shift-R** |

## Native RAW Support for Major Camera Formats
As of this beta: **Canon CR3, Fujifilm RAF, Apple ProRAW, Nikon NEF, Sony ARW**.

## Other Photo capabilities
- **Multiuser Collaboration / Blackmagic Cloud**: Capture Live View can be viewed remotely in a collaboration project; sync/store photos in a Blackmagic Cloud Folder for collaborative editing.
- **Color Control panels**: DaVinci Resolve color panels work in the Photo page; Photo Albums can be used directly in the Color page.
- **Native AI Toolset**: AI tools like IntelliSearch and Motion DeBlur work on Photo-page images.
- **GPU Accelerated Batch Exports**: both Quick Export and Deliver-page photo exports are GPU accelerated.
- **Global Reduced Resolution Control**: the viewer uses a reduced preview resolution for performance. Set at **Playback > Photo Album Preview Resolution**: **Auto** (default; downscales >4K to 4K), **Full**, **Half**, **Quarter**.

> NOTE: The reduced resolution is for previewing only — export always uses the original full-size image.
