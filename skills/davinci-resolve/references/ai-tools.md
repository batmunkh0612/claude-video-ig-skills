# AI Tools — DaVinci Resolve 21

DaVinci Resolve 21's AI ("DaVinci Neural Engine") tools span media organization, audio, and image refinement. Several require downloading an AI model first from **DaVinci Resolve > Extras Download Manager**, and image-analysis tools run via the **AI Clip Analysis** tool in the Media Pool.

## Contents
- AI IntelliSearch
- AI Speech Generator
- AI CineFocus
- AI Face Age Transformer
- AI Face Reshaper
- AI Blemish Removal
- AI Slate Finder and AI Slate ID
- AI UltraSharpen
- AI Motion DeBlur

## AI IntelliSearch
AI-powered, near-instant media search for people and objects, accessed from the Media Pool search bar.

**Setup**:
1. Download an IntelliSearch model from **Extras Download Manager** — there are two: **Faster Mode** and **Better Mode** (install either or both; available modes depend on what's installed). Both are equally fast once analysis is done; **Better** takes longer to analyze but is more accurate.
2. Pick the mode in the Media Pool three-dot option menu → **IntelliSearch Mode**.
3. Run analysis via the **AI Clip Analysis** tool (icon at the top of the Media Pool): enable **Analyze for IntelliSearch**; optionally enable **Identify Faces** (recognizes individuals for name-based search in **Manage Faces**). Defaults to all clips; a dropdown limits it to selected clips. Click **Analyze**. Analyzed clips show an AI Analysis icon on their thumbnail.

**Using it** — click the magnifying glass in the Media Pool to expose the search bar and toolset:
- **Search Parameters**: Search All / **Search Visual Only** (objects/scene contents) / **Search Transcript Only** (transcribed audio, exact phrases) / **Metadata Search** (keywords, custom metadata, clip properties; dropdown to filter by file name, timecode, etc.).
- **Search Field**: type an object, person, color, camera number, or line of dialog.
- **Add as SmartBin**: opens Create Smart Bin pre-filled with your search criteria for a persistent results bin.
- **Show Face Gallery**: thumbnails of every detected face; click one to limit results to that person.
- **Manage Faces**: name and curate detected faces.
- **Search In**: All Bins / Selected Bins.
- **Display** (Search All/Visual/Transcript): **Full Clips** (whole clip; yellow line marks the relevant range — hover + press **X** to mark an in/out) or **Segments** (just the matching duration, like a subclip).

**Face Gallery / Manage Faces**: click a face (e.g. "Chloe") then add a search term ("red dress") to combine criteria. In **Manage Faces**, type a name under a thumbnail (stored as **People** metadata). Fix errors with **Improve Faces Grouping Result** (automated yes/no confirmation) or right-click a thumbnail → **"Not XXX"** to reassign.

## AI Speech Generator
Generates natural-sounding spoken VO/narration from written text. Located at **Timeline > AI Tools > Speech Generator**. Requires downloading the **Speech Generator Model** from Extras Download Manager.

**Workflow**: type text → choose a **Voice Model** → set file name + target audio track → **Generate** (creates a new audio clip in the Media Pool). Best with shorter sentences/paragraphs; long text can drift.

- **Speech Input**: **Text Input** (punctuation affects timing — periods = longer pauses, commas = shorter; carriage returns after a period lengthen pauses); **Voice Model** (four licensed built-in voices, or **Custom**).
- **Settings**: **Speed**; **Variation** (prosody/emotion variation, 0 = closest to reference); **Pitch**; **Generation ID** (like a take — same number = same performance; useful to vary while keeping prosody); **Randomize**.
- **File Name**, **Insert into Timeline** (at playhead), **Audio Track**.

**Custom Voice**: load a ~10–20s clean, high-fidelity recording of the speaker via the **Custom** Voice Model option (longer recordings are truncated to the first 20s). Tip: read the "Harvard Sentences" if unsure what to record.

> IMPORTANT: Get permission for using a real person's voice and fairly compensate the voice talent.

**Speech Generator vs. Voice Convert**: Speech Generator creates a new performance from *text* using only a short voice snippet; Voice Convert transforms an *existing audio clip* to match a different voice and needs a longer source + analysis.

## AI CineFocus
Builds a custom virtual lens emulating realistic defocus and bokeh, using an AI-generated **Depth Map** from a 2D image — makes phone footage look cinematic or adds creative DoF control to any footage. Applied as an effect; in the viewer the Open FX overlay shows a **split-prism** pointer — click a region to focus the lens there.

Organized into four mode tabs at the top of the Inspector (work left to right):
- **Depth Mode**: shows/edits the depth map (brighter = closer, gray = mid-field, dark = distant).
- **Focus Mode**: colored = in focus, gray = defocused; click (or click-drag the split prism) in the viewer to set focus.
- **Aperture Mode**: visualizes the virtual lens internals (light-path spread + bokeh "slices").
- **Result**: final output; adjust any parameter.

**Focus** toolset: **Bokeh Quality** (Enhanced / Better / Faster), **Aperture Size** (more = more background blur), **Focus Distance** (percentage of the depth map, keyframeable to "pull focus"), **Depth of Field**, **Track Focus to Point** (FX-overlay point trackable by the FX Tracker), **No Foreground Blur**, **Focus Peaking**, **Boost Highlights**.

**Depth Map** toolset: **Source** (Internal / From Alpha Input), **Quality** (Faster/Better), **Invert**, **Adjust Map Levels** (Far Limit, Near Limit, Gamma), **Post Processing** (Post Filter, Contract/Expand, Blur, Separate Layers — set to 0.0 with external depth maps).

**Lens Properties**: **Chromatic Aberration** (Strength, Phase), **Spherical Aberration** (Lens Model, Strength).

**Aperture**: **Shaped Bokeh** (Number of Blades, Rotation, Curvature, Pinwheel), **Anamorphic Lens** (Anamorphism).

**Lens Distortion**: **Curved Lens** (Curvature, Lateral Aberration, Phase).

**Foreground Edge Overlap**: **Overlap Preview**, **Overlap Boost** (only if Automatic Edge Handling is off), **Automatic Edge Handling**.

**Remove and Replace Grain**: **Remove Grain**, **Grain Detection** (Enhanced Spatial / AI Ultra Noise Reduction), **Estimate Best Thresholds**, **Split Luma Chroma Thresholds**, **Threshold**, **Preview Grain**, **Replace Grain After Defocus**, **Grain Replacement**.

**Additional Grain**: **Add Grain** (Strength, Size, Softness, Saturation).

## AI Face Age Transformer
Artificially ages/de-ages a subject's face (wrinkles, skin tautness), tracking with head movement. Values are in human years. Two parts: track the face, then set the aging amount.

- **Face Location and Tracking**: **Face Location** (Detected / From Input Alpha), **Detect Faces in Frame** (bounding box; active face = green, others = red), **Track Reverse / Reverse 1 Frame / Find in Frame / Track Forward then Reverse / Track Forward / Forward 1 Frame**, **Show Overlay**, **Manual Adjustments** (keyframeable override).
- **Age Shift**: **Subject's Age**, **Age Offset** (years to add/remove).

> NOTE: Only ages the face — neck, ears, hair color not guaranteed; occasionally other regions are affected (mask the face to isolate). Dirty/shadowed faces can throw off the AI. If Subject's Age is low (e.g. 30), lowering Age Offset eventually stops having an effect (model range limit).

## AI Face Reshaper
Adjusts size/shape of facial elements with temporally consistent results. Best used minimally — aggressive use looks uncanny. Two parts: track, then reshape.

- **Tracking**: same tracking controls as Face Age Transformer (Detect Faces in Frame, Track Reverse/Forward, Find in Frame, Show Overlay).
- **Face Location**: **Manual Adjustments**; **Interpolate** (set start frame by checking the box, navigate + drag the box to set the end, then uncheck — fills intervening frames).
- **Face Shape**: Adjust Face → Size, Width, Length, Cheek Position, Chin, Jaw, Forehead.
- **Eyes**: Adjust Eyes Separately, Adjust Eyes → Size, Height, Separation, Position, Angle, Eyebag.
- **Nose**: Size, Width, Height.
- **Mouth**: Size, Position, Width, Smile.
- **Eyebrows**: Adjust Eyebrows Separately, → Position, Separation, Thickness, Tilt.

## AI Blemish Removal
Simple AI skin-smoothing tool that removes acne, scars, and imperfections. One control: **Strength**.

> NOTE: Can get confused by intentionally dirty faces (e.g. a firefighter with soot).

## AI Slate Finder and AI Slate ID
**Slate Finder** auto-detects slates (clapper boards) and marks their positions (including the clapper close point) as yellow duration markers. **Slate ID** reads Scene, Take, Angle, Shoot Day, etc. and can populate a clip's metadata. Requires an AI model from Extras Download Manager.

**Run**: in the Media Page, select clip(s) → right-click → **AI Tools > Analyze for Slate**, or toggle **Analyze for Slate** in the AI Clip Analysis tool.

> NOTE: As of this beta, Slate Finder and Slate ID are works in progress; not all functions may be available.

## AI UltraSharpen
High-quality AI sharpening that selectively sharpens only where needed (not a blanket sharpen) — can rescue slightly soft/out-of-focus shots and improve low-resolution footage. One control: **Sharpen Amount**.

## AI Motion DeBlur
AI removal of motion-blur artifacts and softness for crisper images from slow-shutter footage. Requires an AI model from Extras Download Manager. **Renders new media clips** to the Media Pool — does not replace the original.

**Apply**:
1. Select one or more clips in the Media Pool.
2. Right-click → **AI Tools > Remove Motion Blur**.
3. Set parameters in the **Remove Motion Blur** dialog.
4. Click **Render**.

Dialog parameters: **File Name**, **Format**, **Codec**, **Type**, **Mode** (standard / extreme), **User selected mark in and out** (render only between In/Out), **Render at source resolution** (vs timeline resolution), **Use more GPU memory for higher quality**.

> NOTE: Very resource-intensive — up to ~60 seconds per second of footage to analyze.

**Tips**: moderate pan blur and camera shake (subject visible every frame, near center) work well; clips with some sharp frames deblur better; higher frame rates help; avoid very fast camera/subject movement across the frame.
