# Media — DaVinci Resolve 21

The Media page imports and organizes media (bins, smart bins, metadata, clip attributes). This covers v21's Media Pool improvements, which also appear in the Media Pool panels on other pages.

## Media Pool Tabbed Layouts
Create tabs as shortcuts to specific bins, shown in a tab bar at the top of the Media Pool (and Media Pool windows on other pages). Works for conventional, smart, and power bins.
- **Create**: right-click a bin → **Open as New Tab**. Clicking a tab opens that bin; navigating within an open tab replaces the active bin.
- **Tab context menu**: **New Tab** (Command-T), **Previous / Next Tab**, **Close Tab** (Command-W; Ctrl-W on Windows/Linux), **Close All Other Tabs**.
- **Tab search**: the dropdown at the right of the tab bar lists tabs and a search box (searches **tab names only**, not clips).

## Thumbnail, List and Metadata Views Can Be Set Per Bin
Pin a bin to always open in **Thumbnail**, **Metadata**, or **List** view regardless of current settings:
1. Select the view you want.
2. Right-click the bin.
3. Choose **Always Open in XXX View**.

Remembered across sessions; does not affect other users/machines on the same project.

## Star Ratings For Clips
Rate Media Pool clips 1–5 stars in the **Shot & Scene Metadata Panel** (and still photos via Photo-page controls). Click to set, click again to re-rate, click the existing level to clear. Sort by **Rating** in List View, use **Rating** as Smart Bin criteria, and sort albums by Rating in the Photo page.

## Cut Page Supports Smart Bin Views
The Cut page can view and create Smart Bins in its Media Pool. Access any project Smart Bin via the **Media Bin dropdown** (upper left of the media pool); create new ones with the **+** in that dropdown.

## Export Media Bin Thumbnails as a PDF
Export a bin's thumbnails as a PDF "contact sheet." Open the bin → Media Pool **3-dot option menu** → **Export as PDF** → choose a save location. Respects the Media Pool thumbnail size; defaults to fitting on one page, but very large/custom-sorted bins export as one large expanded document.

## Automatic Smart Bin and Clip Filter for Offline Clips
Auto-gather all offline clips into one bin (Smart Bin) or Clip Filter (Color page) for easy relinking. Enable **Automatic smart bin for offline clips** at **DaVinci Resolve > Preferences > User > Editing > Automatic Smart Bins**.

## Use Custom Metadata in Smart Bins, Clip Filters, Data Burn-in and Naming Tags
Custom Metadata fields created in the Metadata Editor can now be used as criteria for **Smart Bins**, **Clip Filters**, **Data Burn-ins**, and **Tags**.

## Customize Project Poster Frames
Set a custom Poster Frame for the Project thumbnail in the Project Manager from the Media Pool:
1. Select a clip in the Media Pool.
2. Scrub to the desired frame in the thumbnail.
3. Right-click → **Clip Operations > Set Project Poster Frame**.

## Transcription Column in List View
A **Transcription** column in the Media Pool list view shows the first several words of a transcribed clip as a visual indicator; transcription searches still match the whole transcription.

## Keyboard Shortcuts to Set Thumbnail List or Metadata Views
Assign shortcuts to set the Media Pool to Thumbnail or Metadata views in the **Keyboard Customization** panel under **Panels > Media Pool > View Type**.

## Reset Audio Clip Attributes
A reset icon in **Clip Attributes** restores the Audio Clip Attributes to their original state.
