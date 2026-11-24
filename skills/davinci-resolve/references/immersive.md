# Immersive — DaVinci Resolve 21

DaVinci Resolve 21 adds standard immersive (VR180/VR360) workflows plus Apple Immersive foveated rendering and Fusion immersive tools.

## VR180 and VR360 Standard Immersive Workflow Support
Edit/create VR180 and VR360 content for a wide range of headsets (not manufacturer-tied); mix VR180 and VR360 in one timeline with automatic crop and refit.

### Immersive Project Settings
Before importing VR media, open **Project Settings > Master Settings > Immersive workflows > Standard Immersive** to activate the immersive toolset. Then set the resolution — **VR180 in 1:1** or **VR360 in 2:1** aspect ratio.

### Clip Attributes
After importing, manually tag clips as VR: select all clips → right-click → **Clip Attributes** → **Video** tab → set the correct **Stereoscopic Mode** and **Projection Format** to match your VR camera → **OK**.

### Immersive Viewer
A new Immersive Viewer mode (Media, Edit, Color, Fairlight pages) toggles between standard 2D and a simulated headset (Viewport). Click-drag in the viewer to rotate the view.

> NOTE: This is view-only — it does not re-orient your footage.

**Immersive Viewer Selection**:
- **LatLong**: equirectangular projection.
- **Viewport**: simulates a headset; adjust head position and field of view.
- **Tilt**: head view on the Y (vertical) axis.
- **Pan**: head view on the X (horizontal) axis.
- **H. FoV** / **V. FoV**: horizontal/vertical field of view to match the headset (link icon locks them together).

### Immersive Transform
Selecting a Standard Immersive project activates the **Immersive Transform** tool in the Video Inspector — orient the VR clip so the viewer faces a chosen direction, or align two clips so a transition makes sense. Keyframeable, but better left static (forcing directional movement can induce nausea).
- **Tilt** (Y axis), **Pan** (X axis), **Roll** (Z axis).

### Immersive Delivery
The Deliver page has a new **VR 180/360 delivery preset** (broad headset compatibility incl. Meta Quest); tweakable per headset. It auto-adds VR format data to the file name to trigger proper playback in most VR players.

## Apple Immersive Workflows Now Support Foveated Rendering
Foveated rendering increases perceived pixel density in a focus area while deprioritizing the rest, cutting size/bandwidth (e.g. for streaming). Access: open a clip in the **Color** page → select **3D** from the toolbar → click the **Foveation** icon. **Clip** and **Timeline** tabs set foveation for one clip or all timeline clips; controls set the foveation area in the immersive viewer.

## Fusion LatLong Patcher and PanoMap Support for Standard Immersive Workflows
In Fusion, use **LatLong Patcher**, **PanoMap**, and other tools to handle/transform VR180 and VR360 sources:
- **LatLong Patcher**: customizable field of view to match your headset.
- **PanoMap**: immersive rotation and ILPD retargeting.
