# Multi-Ring Radial Menu

**Several rings in one wheel, for example categories outside and items inside.**

![Multi-Ring Radial Menu](../docs-assets/multi-ring-menu.gif)

Each ring is a normal [Circular Panel](../layout/circular-panel.md) you drop inside this widget, each with its own Radius. The Multi-Ring menu sits on top and works out which ring and which slice you're pointing at. Every event gives you a **Ring Index** and a **Wedge Index**.

**Good for:**

* Two-level crafting menus
* Category > item wheels
* Nested dialogue wheels

## Set It Up

1. Drag **Multi-Ring Radial Menu** from the palette and center it.
2. Add one **Circular Panel** per ring, each with a different **Radius**.
3. Add wedges into each ring, like a normal Radial Menu.
4. Bind **On Wedge Selected** and read Ring Index and Wedge Index.

## Tips & Gotchas

* The border between two rings is halfway between their radii, worked out for you.
* Give every ring its own Radius. Two rings at the same Radius can't both be reached.
* No stick input yet, see [Known Limitations](../advanced/known-limitations.md). Mouse and touch only.
* Dragging from one ring onto another works. **On Wedge Dropped** gives the source and target ring.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Dead Zone Radius` | Float | `0` |  |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Resolve Ring Index From Distance(Float Distance From Center)` | Integer | Resolves DistanceFromCenter (pixels from this panel's own live center) to a RingIndex, using every direct child that is a Circular Panel, sorted by their own Radius ascending (not by Slot order - an author can add rings in any order). The boundary between two adjacent-by-radius rings is the midpoint of their two Radius values; the innermost ring's inner edge is DeadZoneRadius above; the outermost ring is unbounded (no outer cutoff - this deliberately matches Radial Menu's own lack of one). Returns INDEX_NONE if inside the dead zone, or if there are no Circular Panel children at all. Exposed publicly, BlueprintPure, so the hit-test overlay and this panel's own methods share the one implementation - never duplicate this math elsewhere. *(pure)* |
| `Get Ring Widget(Integer Ring Index)` | UMGGrouperCircularPanel | GetChildAt(RingIndex) cast to Circular Panel, with bounds/type checking - nullptr if RingIndex is out of range or that child isn't a Circular Panel. *(pure)* |
| `Get Wedge Widget(Integer Ring Index, Integer Wedge Index)` | Widget | GetRingWidget(RingIndex)'s own GetChildAt(WedgeIndex) - nullptr if either index is invalid or RingIndex isn't a Circular Panel. *(pure)* |
| `Get Current Hovered Ring Index()` | Integer | Whatever HandleWedgeHovered last resolved to - INDEX_NONE if nothing is currently hovered. *(pure)* |
| `Get Current Hovered Wedge Index()` | Integer | Whatever HandleWedgeHovered last resolved to - INDEX_NONE if nothing is currently hovered. *(pure)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Wedge Hovered` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Unhovered` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Selected` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Multi Ring Cancelled` | - |  |
| `On Wedge Drag Detected` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Drag Enter` | `Ring Index` (Integer), `Wedge Index` (Integer), `Source Ring Index` (Integer), `Source Wedge Index` (Integer) |  |
| `On Wedge Drag Leave` | `Ring Index` (Integer), `Wedge Index` (Integer), `Source Ring Index` (Integer), `Source Wedge Index` (Integer) |  |
| `On Wedge Dropped` | `Ring Index` (Integer), `Wedge Index` (Integer), `Source Ring Index` (Integer), `Source Wedge Index` (Integer) |  |

## See Also

* [Radial Menu](../radial/radial-menu.md)
