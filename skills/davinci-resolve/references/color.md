# Color — DaVinci Resolve 21

The Color page is Resolve's node-based grading workspace. This covers v21's grading, node-graph, HDR, color-management, and tracking improvements.

## Contents
- MultiMaster Trim Manager
- Render AI Magic Mask 2 as an External Matte
- Clip Groups Support Grade Versioning
- Node Graphs can be Viewed as a Layer List
- Node Stacks Support up to Eight Layers
- Film Look Creator adds Aurora Preset and Fade Rolloff Controls
- Shared Node Support for Stereoscopic 3D Clips
- Customizable HDR and Nit Scopes Ranges
- HDR Vivid Improvements
- ACES AMF Improvements
- Reset Dolby Vision and HDR Analysis from the Option Menu
- Adobe RGB Colorspace and Gamma Support
- OpenFX 1.5 Color Management APIs
- Advanced Color Panel Controls for 2.39 and 2.4 Safe Area
- Multiple User Projects Support Color Management Bypass
- Pasting Tracking Data Between Power Windows

## MultiMaster Trim Manager
Manage multiple grade trims from a single timeline. The main node graph (incl. Pre/Post Group and node stack layers) is the **hero grade**; additional **trim layers** sit on top for each deliverable (e.g. grade a 4000-nit HDR master while managing HDR 1000 and SDR Rec.709 trims).

- Enable via **Color > MultiMaster Trim Manager**; toggle the trim passes switch (top left).
- Add/remove/rename trims in the window. Each trim has custom monitoring, output, and color-management output color space settings.
- Each trim enables, by default: **After Clip**, **Before Group**, **After Group**, **Before Timeline**, and **After Timeline** node graphs — toggle these in the Trim Manager's 3-dot option menu.
- Switch the active trim via the node graph's 3-dot option menu (**Select Trim Pass**); the active trim's name shows at the top of the node graph.
- Per-trim blanking: in **Output Sizing**, enable **Use Trim blanking** (clip or timeline level; independent of the main clip's node stack layers).
- Output: in the **Deliver** page video settings, select the specific **Trim Pass** grade to render.

## Render AI Magic Mask 2 as an External Matte
Render a Magic Mask as a separate matte node to reuse its frames as an alpha source elsewhere. From the node's 3-dot option menu → **Render in Place Magic Mask**, then set a render location for the cached frames.

## Clip Groups Support Grade Versioning
Grade versioning now works on clip groups (not just individual clips) — multiple looks for all common clips in a group, including multiple versions of Pre-Clip and Post-Clip node graphs. A group version applies to **all** clips in the group (individual clips can't have different group versions). Create/switch via right-click a grouped clip in the timeline → **Groups** submenus.

## Node Graphs can be Viewed as a Layer List
A new **Layer List** view (icon in the upper left of the node graph) shows nodes as a stacked list. Bottom-to-top follows node order (Node 1 = bottom). Layers support enable/disable, lock, and add/remove, plus a preview thumbnail and an icon list of tools per node.

## Node Stacks Support up to Eight Layers
Maximum node stack layers increased from **four to eight**.

## Film Look Creator adds Aurora Preset and Fade Rolloff Controls
New **Aurora** preset: a high-contrast, colorful modern film-stock look (you may want to add extra contrast). Two new controls:
- **Color Settings > Fade Rolloff**: how gently the black level stops at the fade threshold.
- **Film Gate > Softness**: blurriness of the film-gate edges.

## Shared Node Support for Stereoscopic 3D Clips
Stereoscopic 3D clips can use **Shared Nodes** (a node updated simultaneously across all its instances in other clips' grades), like 2D clips.

## Customizable HDR and Nit Scopes Ranges
In HDR projects, customize the **HDR Parade** scope ranges. Check **Scale Display Range** to stretch the waveform and focus on a specific portion.

## HDR Vivid Improvements
- HDR Vivid toolset now on the **DaVinci Resolve Mini Panel**.
- Color timeline filter by HDR Vivid analysis and trim status.
- Falls back to the last working trim if a manual trim exceeds the HDR threshold.
- HDR indicator on each timeline thumbnail after analysis.
- **Mastering display** dropdown in HDR Vivid project settings.
- New **Tone mapping mode** selection for low-light grading in the Color-page HDR Vivid controls.

## ACES AMF Improvements
- Displays the AMF transform name.
- Custom ACES AMF folder support in project settings.
- AMF tree selection from the project settings ACES AMF option menu.
- Project-level look transforms.
- Indicator for the current working location.

## Reset Dolby Vision and HDR Analysis from the Option Menu
Reset Dolby Vision and other HDR analysis via the three-dot option menu in their respective Color-page tabs.

## Adobe RGB Colorspace and Gamma Support
Added for the Photo page — Resolve 21 supports Adobe RGB colorspace and gamma.

## OpenFX 1.5 Color Management APIs for Colorspace Aware Effects
Supports OpenFX 1.5 Color Management APIs for more robust, accurate color handling when using/creating OpenFX tools.

## Advanced Color Panel Controls for 2.39 and 2.4 Safe Area
The Advanced Panel can choose 2.39 and 2.4 aspect ratios for the Safe Area display: shift down, **A/C Mode (Safe)** on the T-Bar panel, then select **2.39** or **2.4** on the center panel screens.

## Multiple User Projects Support Color Management Bypass
Bypass Color Management in a Multi-User project as in single-user: right-click a clip in the Color timeline → **Bypass Color Management**.

## Pasting Tracking Data Between Power Windows Retains Original Shape
Pasting tracking data between Power Windows now retains its original shape.
