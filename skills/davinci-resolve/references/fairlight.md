# Fairlight — DaVinci Resolve 21

Fairlight is Resolve's audio post workspace. This covers v21's Folder Tracks and a navigation shortcut.

## Folder Tracks
Combine a group of tracks into a single composite folder view without changing the originals — useful for taming complex timelines (e.g. fold four gunfire-SFX tracks away while scoring music).

**Behavior**:
- The folder track shows the individual tracks indented beneath it. Click the **disclosure triangle** (top left of the folder track) to collapse it into a single track; click again to reopen.
- Collapsed, clip positions show minimized without waveform data; assigned track colors stay visible. Rename by clicking the folder track name.
- Closed folder tracks have no level meters (reopen to restore them).
- **Editing is supported on the composite view**. **Solo** and **Mute** are available at the folder level (solo/mute the whole group at once).
- Deleting the folder track permanently restores the original track view.

**Add tracks to a folder track**:
1. Select two or more tracks on the Fairlight page.
2. Right-click one of the selected tracks.
3. Choose **Add Tracks to New Folder**.

**Delete a folder track (restore original tracks)**:
1. Right-click the folder track.
2. Choose **Delete Track**.

> TIP: Folder tracks can nest inside other folder tracks — maximum **three levels** of nesting.

## Go to Mouse Pointer Using the C Key
Like the Edit page, pressing **C** snaps the playhead to the pointer's position in the Fairlight timeline for faster navigation of long timelines.
