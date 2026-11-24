# Fusion — DaVinci Resolve 21

Fusion is Resolve's node-based ("Flow") VFX, motion-graphics, compositing, and 3D/USD workspace. This covers v21's new nodes, the Krokodove toolset, USD/3D additions, deep-image color, and workflow improvements. Node tools are added from the Effects/Tools menu; bracketed codes (e.g. `[uPj]`) are the node's short name.

## Contents
- Krokodove Toolset (100+ nodes, by category)
- Improved Macro Editor
- Fusion Animation Driven by Fairlight Audio (Fairlight Animator)
- OGraf HTML Graphics and Lottie Animations (OGrafLoader)
- Text+ and MultiText Spell Checking
- Font Improvements (Color Fonts and Emojis)
- Improved MultiText (Position, Pivot, Alignment, CSV Import)
- USD SDK 25.11 with Hydra 2.0 (Storm renderer)
- USD 3D Matte Objects and Textures
- USD Projector and Catcher — uProjector [uPj], uCatcher [uCa]
- Fusion Global in-out controls for USD Loader
- 3D Renderer Cryptomatte
- Relief Map Tools — CreateReliefMap [CRM], ReliefMap [3RM]
- Multi-Inspector
- Multilayer for Stereoscopic 3D and Deep Images
- Deep-image color — dColorCorrector [dCC]
- User Defined Metadata Variables in Paths, Expressions, Scripts
- Improved Lens Distort, Motion Vector Layers, Guides/Rulers
- MediaIn Clip Name, Spline window, Nudge Keyframes
- Faster Relight & Depth Map, Remote Monitoring
- SpeedWarp [SPDw]

## Krokodove Toolset Integrated into Fusion and Edit Effects
The third-party Krokodove tools are integrated into Fusion/Resolve — 100+ motion-graphics effects:

**3D**
- **Mapped Duplicate 3D**: 3D grid of duplicated objects in X/Y/Z; images can control offset, rotation, scale, timing.

**Image Tools**
- **Bounding Box** (rectangle from a channel; threshold sets size), **Color Map** (map a texture to flat colors, manual or auto-detected), **Connect** (continuous line between positioned way-points), **Dither** (noise pattern for shading/crunchy texture), **Extend** (replicate edge pixels on an axis), **Fragments** (chop image into fade-able pieces), **Grow** (grow/disappear from seed locators), **Grow Color** (extend edge color into transparent areas), **Microwaves** (radiating light beams from a point), **Pack** (stacked-shape patterns in a channel), **Painterly** (stylized artwork filter), **Rasterize** (halftone dots/squares/diamonds), **Time Mapper** (combine sequence times via an image map), **Worm** (straight/curved lines from points).

**Image Color Tools**
- **Invert** (color/luminance/hue), **Match Color** (pick shadows/mids/highlights and replace with a color), **Recolor** (substitute one or more source colors), **Replace Color** (one source color → correction), **Threshold** (isolate a narrow color/brightness range with tolerance).

**Image Create Tools**
- **Blobs** (circular shapes at points), **Generate** (greyscale noise texture), **Lines** (repeating line sets), **Pattern** (tessellated full-frame pattern), **Shapes** (concentric squares/circles).

**Image Pixel Tools**
- **Average** (frame-blend subsequent frames), **Bevel** (internal bevel for depth), **Channel Shifter** (offset/blur/scale RGBA channels), **Clean Edges** (remove frame-edge pixels), **Deflicker** (remove regional/global flicker), **Duplicate** (replicate along a pattern/shape), **Extrude** (edge distortion for depth), **Noise** (pixellated pattern), **Plastic** (synthetic bevel/plastic sheen), **Positioner** (corner pinning, source+destination), **Push** (slide between two images), **Rest** (shift pixels to rest on a line), **Seamless** (mirror opposite edge), **Seamless Loop** (retime into a seamless loop), **Sort** (sort pixels by color value).

**Image Position Tools**: **Contour** (outline/repeating lines through a gradient).

**Image Vector Tools**: **Vector Visualisation** (overlay of motion-vector direction/velocity).

**Image Warp Tools**
- **Bend** (3-point radial warp), **Directional Scale** (one-sided stretch at an angle), **Kaleidoscope** (radial mirroring), **Mirror** (flip around an axis), **Offset** (displace via another image), **Radial** (dent distortion toward/away from center), **Relative Transform** (warp via a second input; pivot detected from incoming image), **Segment Transform** (per-square-segment angle/scale distortion), **Shear** (angular shear via an input), **Shuffle** (reposition subdivided frame), **Spherize** (radial/cylindrical round warp), **Stretch** (lengthen along an axis).

**Modifiers**
- **Beat** (drive animation in Frames-per-Beat or BPM; Attack/Decay/Sustain/Release), **Color Switcher** (switch/rotate among palettes via RGBA outputs), **Random** (random value generator with Min/Max and smooth transitions over a frame range).

**Text Modifiers**
- **Formula** (custom tool as a modifier), **From File** (import a txt file or enter text; display a line at a time), **Juggle** (randomly mix characters), **Write** (typewriter write-on with cursor/caret and constant prefix).

## Improved Macro Editor
The macro editor now shows a **live Inspector preview** while building. Macros/groups repackage multiple nodes into self-contained bundles that reduce clutter, restrict exposed controls, and save reusable solutions.

**Create**: select tool(s) in the node editor → right-click → **Macro > Create Macro**.

The editor has three areas:
- **Macro Name** (top): the name added to the tool list; right-click the magic-wand icon to set a thumbnail.
- **Macro editor** (left): every parameter of selected tools in columns — **Tool/Input**, **Export** (include/exclude), **Name**, **Type**, **Default**, **Minimum**, **Maximum**.
- **Live Inspector Preview** (right): drag controls to reorder, move to another page, add/rename pages.

Layout buttons (lower left): **Add Separator**, **Add Spacer**, **Add Nest** (disclosure list; Default column 1=open, 0=closed). Test live via **Copy Macro** in the 3-dot option menu, then paste into the node editor.

**Option Menu**: **Open**, **Save**, **Save As Macro** (single node w/ custom params), **Save As Group** (expandable container), **Save to Edit Template** (Title/Generator/Effect/Transition for the Cut/Edit effects list), **Choose Thumbnail**, **Show in Folder**, **Copy Macro**.

## Fusion Animation can be Creatively Driven by Fairlight Audio
The new **Fairlight Animator** modifier connects Fusion to Fairlight's audio engine, analyzing audio levels from timeline clips or media-pool sources to drive any numerical control. Apply: right-click a Fusion parameter → **Modify With > Fairlight Animator**; its controls appear under the Inspector **Modifiers** tab.

## Support for OGraf HTML Graphics and Lottie Animations
Adds OGraf (`.json`) and Lottie (`.lottie`) HTML animation (macOS/Windows). Drag into the Media Pool or timeline (alpha preserved). Fusion adds the **OGrafLoader** node to load OGraf/Lottie into a composition.

## Text+ and MultiText Support Spell Checking
Multi-language spell checker for Text+ and MultiText; misspellings underline red in viewer and Inspector. Right-click a word for suggestions or to ignore.

## Font Improvements Including Color Fonts and Emojis
Emoji in Text+ and MultiText — insert via **Control-Command-Space** (macOS) or **Windows key + .** (Windows). Improved color fonts, bitmap fonts, font styles; color fonts add **Color Palettes** under **Advanced Controls** in the Text+ Inspector.

> NOTE: Emoji-only fonts (e.g. Noto Color Emoji) lack letters — Latin characters won't render. Typing emoji in a regular font auto-substitutes an emoji font (not the reverse). A Fusion preference sets which emoji font to use.

## Improved MultiText for Position, Pivot, Alignment and CSV Import
Improved position and alignment controls, CSV import, and new **pivot** adjustments in the **Layout** tab.

## Support for USD SDK 25.11 with Hydra 2.0 API for Storm Renderer
Fusion updated to USD SDK 25.11 / Hydra 2.0 for the Storm renderer. Adds the **Neye** AOV to the uRenderer — camera-relative normals.

## USD Support for 3D Matte Objects and Textures
New **Is Matte** controls in the USD geometry tools and the **uReplaceMaterial** tool — occlude background objects or punch clean alpha-channel cutouts, like Fusion 3D tools.

## USD Projector and USD Catcher Tools
**uProjector** projects images onto USD geometry; **uCatcher** captures texture-mode projections and converts them to textures on connected geometry. Projection was also added to **uCamera** (connect an image to the new Image Input → Image and Material tabs appear, for a camera-matched image plane).

### uProjector [uPj]
Projects an image onto USD geometry (multi-layer texturing, projecting across multiple objects, background projection from the camera viewpoint, image-based rendering). Behaves like a variant of **uDisk**. Best thought of as a custom light.

> Key behaviors: lighting must be on for the projection to show; emitted light is diffuse/specular (affected by normals, can cause speculars); enabling Shadows casts shadows; light affects all downstream objects; alpha does **not** clip geometry in Light mode (use Texture mode); overlapping projections add their light.

**Inputs**: **SceneInput** (orange, a USD scene — transforms on the spotlight also affect the scene), **ProjectiveImage** (white, required 2D image).

**uCamera projection vs uProjector**: use uCamera when matching a camera (more control over aperture, film back, clip planes); use uProjector as a custom light for layering/texturing (better light intensity, color, decay, shadows).

**Controls**: **Color**, **Intensity** (Light/Ambient modes; in Texture mode scales texture Color), **Exposure**, **Color Temperature/Enable** (default 6500K), **Diffuse Response**, **Specular Response**, **Decay Type** (Quadratic default / Linear / No Decay), **Decay Rate**, **Shaping Focus**, **Shaping Cone Angle** (up to 180°), **Normalize Intensity** (reveals manual Width/Height), **Fit Method** (Inside / Width / Height / Outside / Stretch — how the image fits the projection pyramid), **Projection Mode** (**Light** = diffuse/specular light; **Texture** = re-lightable projection that strikes only objects using a uCatcher material).
**Shadows** (spotlight-based, shadow maps): **Enable Shadows** (default on), **Shadow Color** (default black), **Density**, **Softness**, **Softness Quality**, **Shadow Map Size**, **Shadow Map Bias**, **Shadow Map Offset**.
**Transform** and **Settings** tabs are common USD-node controls.

### uCatcher [uCa]
A material that "catches" texture-mode projections from uProjector/uCamera and applies them as a texture map to the connected geometry. Unlike Light mode (which adds RGB to diffuse and ignores alpha), Texture mode via uCatcher **clips geometry by the projected image's alpha**, needs no lighting, and isn't restricted to the diffuse input (can drive specular intensity, reflection, refraction maps).

> NOTE: Requires a uProjector or uCamera in the scene set to **Texture** mode projecting onto the connected object. Without a Texture-mode projection, uCatcher just makes the object transparent/invisible.

**Input**: yellow **Scene** input (USD geometry — a uShape or uLoader asset). Output typically goes to a uMerge.
**Controls**: **Color Mode** (how light from multiple projectors combines), **Alpha Mode** (how alpha from multiple projectors combines), **Threshold** (exclude low values from accumulation), **Restrict by Projector ID** (only receive matching-ID projectors). **Transform**/**Settings** are common controls.

## Fusion Global in-out controls for USD Loader
Importing a USD file into standalone Fusion now offers a global in-out range option.

## 3D Renderer now Supports Creating and Using Cryptomatte
The **Renderer3D** hardware renderer can generate Cryptomatte layers/metadata for objects and materials — multiple soft mattes per 3D object/material, read natively by Fusion's **Cryptomatte** tool or saved to OpenEXR.

## Relief Map Tools
Relief mapping adds height-based surface detail with **self-occlusion** (unlike bump maps). Two new nodes: **CreateReliefMap** (filter that builds the depth-map image) feeds **ReliefMap** (3D tool that applies it).

### CreateReliefMap [CRM]
Generates the relief image from a height field (modifies surface normals). Input: single yellow 2D image. Output feeds a ReliefMap node.
**Controls**: **Map Type** (Relief / Relaxed Cone / Cone — latter two more accurate, slower), **Depth Source**, **Depth Scale**, **Texture Depth** (bit depth), **Pre Blur**, **Flip Depth** (invert). **Transform**/**Settings** common.

### ReliefMap [3RM]
3D tool that erodes a shape to create surface depth, changing a material's normal/displacement mapping; can self-occlude. RGB channels = normals, alpha = height/depth.
**Inputs**: **Background** (yellow, a material — Blinn/Ward/CookTorrance/Phong), **Relief Map** (white, a 2D image via CreateReliefMap). Output connects to 3D geometry (e.g. Shape3D).
**Controls**: **Depth Scale**, **Lock U/V** (uniform vs independent channel frequency), **Map Type** (Relief / Cone — Cone better/faster at a cost), **Quality**.

## Multi-Inspector
Edit common properties across multiple selected tools at once. Select tools in the Flow → a new **Combine Selected Tools** toggle in the Inspector header shows only controls common to all. Dragging/typing sets all selected tools simultaneously.
- If selected tools have different values, knobs/values hide; dragging applies an **offset** per tool (preserving differences); Size/Scale apply a **scaling factor** (preserving ratios). Hold **Opt/Alt** while dragging to switch offset↔scale.
- Combined controls gain **Set Values To** context options: **First, Middle, Minimum, Maximum, Spread, Jitter**.

## Multilayer Support for Stereoscopic 3D Clips and Deep Images
Fusion 21 adds multilayer support for stereoscopic 3D and deep images.

## Color Correction for Deep Images in Fusion — dColorCorrector [dCC]
A comprehensive color node for **deep images** (histogram matching/equalization, hue shifting, tinting, color suppression). Controls in four tabs: **Correction, Ranges, Options, Settings**.

**Inputs**: **Input** (yellow, required, a Deep image), **Effect Mask** (blue, optional — limits correction to masked pixels).

**Correction tab** (method menu: Colors / Levels / Histogram / Suppress):
- **Range** (Shadows / Midtones / Highlights / Master) — maintained across Colors/Levels/Suppress; per-range controls are independent (Master applied after the others).
- **Colors**: Color Wheel (Hue/Saturation/tint; Cmd/Ctrl = finer, Shift = single-axis), **Tint Mode** (Better default / faster), **Hue** (−1..1 = clockwise rotation), **Saturation** (0 = gray, 1.0 = unchanged), **Channel** (R/G/B/Master), **Contrast**, **Gain** (scales around black), **Lift** (scales around white), **Gamma**, **Brightness** (linear add), **Reset All Color Changes**.
- **Levels**: remap white/black points + Gamma with a histogram; **Channel**, **Histogram Display** (drag to zoom), **Display Selector** (Input/Reference/Output histograms, Corrective Curve), **Histogram Controls** (drag High/Low triangles), **Output Level** (clip/compress), **Reset All Levels**.
- **Histogram**: match one image to another via **Equalize** or **Match** modes (input + optional reference histograms; same Display Selector toolbar).
- **Suppress**: color wheel surrounded by six color controls — drag a color toward center to suppress it; **Suppression Angle**, **Reset All Suppression**.

**Ranges tab**: define which pixels are shadows/highlights (midrange = the rest). **Range** menu (Result = corrected image; other options show a grayscale matte of the range), **Channel**, **Spline Display** (four points/Bézier handles for shadow/highlight start/end falloff; X/Y precise entry), **Output the Range You See Now as Final Render** (use a range's matte as an effect mask elsewhere), **Preset Simple/Smooth Ranges**.

**Options tab**: **Histogram Proxy Scale** (precision), **Process Order** (gamma before/after levels), **Apply Mask Inverted**.

**Settings tab**: **Clipping Mode** (Frame default / Domain / None) plus common controls.

## User Defined Metadata Variables in Paths, Expressions, and Scripts
A new variables system. Set up under **Preferences > Variables Map** (Global and Comp preferences; variables may use expressions and reference other variables).
- **In expressions**: Global = `fu.vars.[name]`, Comp = `comp.vars.[name]`. Upstream clip metadata = `fu.vars.metadata.[name]` or `comp.vars.metadata.[name]`. On the Fusion page, Resolve metadata = `fu.vars.resolve["Name"]` (e.g. `fu.vars.resolve["Timeline Name"]`).
- **In Saver paths/filenames**: use `%{name}` to list categories (custom variables, clip metadata, Resolve metadata). Input metadata = `%{metadata.metadataname}`; Resolve = `%{resolve:Resolve Metadata}`.

## Other Fusion improvements
- **Improved Lens Distort**: checkerboard calibration and GPU acceleration.
- **Motion Vector Layers from Optical Flow**: Optical Flow outputs **Vector** and **Back Vector** as discrete multi-layer-compatible layers, usable by **Smooth Motion, Vector Denoise, Vector Transform, Vector Warp, TimeSpeed** (Flow Interpolation), and **TimeStretcher** (Flow Interpolation).
- **Improved Guides and Rulers**: locked persistence, guide presets, improved snapping.
- **MediaIn Nodes Show Clip Name** instead of `MediaIn#`.
- **Open Keyframes and Spline Editor as a New Window**: click the **Undock** icon in the Keyframes/Spline toolbar for a resizable window.
- **Nudge Spline Keyframes**: in the Spline editor, **,** and **.** nudge a keyframe left/right.
- **Up to 2x Faster Relight Tool**; **Up to 6x Faster Depth Map Tool**.
- **Remote Monitoring of Fusion Previews**: stream Fusion previews live via Resolve's Remote Monitoring.

## SpeedWarp [SPDw]
An AI retiming node that synthesizes intermediate frames (Neural Engine) for smooth slow motion without stutter/blur.
**Input**: orange 2D image. Output typically to MediaOut.
**Controls**: **Speed** (1.0 = none, 0.5 = half speed, 2.0 = double), **Delay** (offset output start frame; +10 = forward 10 frames, −10 = backward), **Mode** (Faster / Better). **Transform**/**Settings** common.
