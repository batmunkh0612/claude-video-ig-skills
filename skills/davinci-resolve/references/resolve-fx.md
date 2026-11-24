# Resolve FX — DaVinci Resolve 21

Resolve FX are GPU-accelerated effects usable across the Edit, Color, Fusion, and Photo pages (from the Effects Library / Open FX). This covers the v21 additions.

## Resolve FX Video Collage Updated
The **Video Collage** Resolve FX now supports separate **tile fill** and **border** controls, similar to Picture in Picture.

## Picture in Picture
A new Resolve FX that superimposes a smaller video window over a full-frame clip, with extensive styling.

### Apply on the Edit/Cut page
1. Create a timeline with the full-size background on the main track and the PiP source on a track above it.
2. Add the **Picture in Picture** effect to the **top** (smaller) clip.
3. Adjust in the Inspector; move/resize/re-ratio the PiP in the viewer via the **Open FX Overlay**.

### Apply on the Color page
Add Picture in Picture to the node tree from the Effects Library. The node background starts **black, not transparent** — add an Alpha Output to pass transparency:
1. Right-click in the Node Graph → **Add Alpha Output** (adds a blue output box).
2. Connect the Picture in Picture node's blue alpha output to the Alpha output.
3. Adjust parameters in the Inspector; use the Open FX Overlay in the viewer.

### Parameters
**Content** (the smaller source):
- **Zoom**, **Pan** (horizontal), **Tilt** (vertical).

**Position** (also draggable via the Open FX Overlay):
- **Position X/Y**, **Width**, **Height**.

**Style**:
- **Rounding** (0 = right angles, 1 = circle), **Rotation**, **Opacity**.
- **Border** (enable): **Border Width**, **Border Color**, **Border Opacity**.
- **Fill Matches Border**: sets the window background to the border color.
- **Fill** (enable): **Fill Color**, **Fill Opacity** (background behind transparent content).
- **Drop Shadow** (enable): **Strength**, **Color**, **Drop Angle**, **Drop Distance**, **Expand**, **Blur**.
- **Use Alpha**: uses the tool's alpha channel for compositing.
