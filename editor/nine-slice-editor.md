# Nine-Slice Editor

**Drag four margin handles over a UI texture and save them as a reusable asset.**

![Nine-Slice Editor](../docs-assets/nine-slice-editor.gif)

Nine-slicing keeps a frame's corners sharp when you stretch it. Finding the right margins in the brush settings is fiddly. This editor lets you drag them over a preview and saves them as a **Nine Slice Data** asset.

## Set It Up

1. Set your texture's **Texture Group** to **UI**.
2. Right-click it in the Content Browser and pick **Create Nine-Slice Data**.
3. The editor opens. Drag the four handles to where the corners end.
4. Save. Use **Normalized Margin** as the brush's Margin (Draw As: Box).

## Tips & Gotchas

* Reimported the texture at a new size? The asset knows its margins are stale and tells you to redo them.
* Also under **Window > Nine-Slice Editor**. Double-click a Nine Slice Data asset to open it.
* Editor only. Nothing from it ends up in your build except the margins you use.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Source Texture` | Texture2D |  | The texture these margins were authored against. Used to match this asset to a brush's resource at "Get" time. |
| `Left Margin` | Float | `0` | Pixels from the left edge, relative to CachedTextureSize. |
| `Top Margin` | Float | `0` | Pixels from the top edge, relative to CachedTextureSize. |
| `Right Margin` | Float | `0` | Pixels from the right edge, relative to CachedTextureSize. |
| `Bottom Margin` | Float | `0` | Pixels from the bottom edge, relative to CachedTextureSize. |
| `Cached Texture Size` | Int Point | `ZeroValue` | SourceTexture's resolution at the moment the margins above were last authored/saved. *(read only)* |
| `Normalized Margin` | Margin | `0` | The pixel margins above, converted to a normalized 0-1 FMargin, ready for FSlateBrush::Margin. Recomputed by UpdateCachedTextureSize() - i.e. kept in sync at exactly the same moments CachedTextureSize is locked in (handle-drag mouse-up, or a margin typed into the Details panel). Valid exactly when IsMarginDataValid() is true; do not trust this value otherwise. *(read only)* |
