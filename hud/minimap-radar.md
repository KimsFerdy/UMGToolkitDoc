# Minimap Radar

**A round minimap with blips that follow real actors, north-up or rotating with the player.**

![Minimap Radar](../docs-assets/minimap-radar.gif)

Each blip follows an actor (or sits at a fixed world spot). The map is centered on **Center Actor** and covers **World Range** units. Blips out of range can pin to the rim or vanish.

**Good for:**

* Shooter and RPG minimaps
* Objective and enemy tracking
* Sonar-style displays

## Set It Up

1. Drag **Minimap Radar** from the palette.
2. Set **Center Actor** to the player pawn (from Blueprint).
3. Set **World Range** and **Minimap Pixel Radius**.
4. Set **Background Brush** (use a round-masked material for the circle look).
5. Call **Add Blip** for each actor you want to show.

## Tips & Gotchas

* **Rotate With Forward** turns the map so the player always faces up.
* Untick a blip's **Clamp To Edge** to hide it when out of range.
* **Center Icon Brush** draws the player arrow in the middle.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Blips` | Array of UMGGrouperMinimapBlip |  | Safe to author in the Designer and to mutate directly at runtime too - see this struct's own comment for why no persistent-child concern exists here, unlike e.g. Dominance Radial's Entries. AddBlip/RemoveBlip/SetBlips/SetBlipWorldLocation exist purely so a change actually triggers a repaint, not because direct mutation is unsafe. |
| `Center Location` | Vector | `ZeroVector` | Who/where the minimap is centered on. Ignored while CenterActor is set. |
| `Center Actor` | Actor | `nullptr` | If set, overrides CenterLocation every frame with this actor's own live position - typically the local player pawn. |
| `World Range` | Float | `2000` | World units the minimap's own radius represents - together with MinimapPixelRadius, defines the world-to-pixel scale. |
| `Minimap Pixel Radius` | Float | `100` | On-screen radius of the minimap circle, in pixels. |
| `Rotate With Forward` | Boolean | `false` | false (default) = fixed north-up; true = the whole blip field rotates so CenterActor's own forward always points up - the classic FPS-minimap toggle. Has no effect while CenterActor is null (CenterLocation alone has no facing to rotate by). |
| `Edge Margin Pixels` | Float | `8` | How far inside MinimapPixelRadius a clamped blip (bClampToEdge) is kept - its own self-contained radius clamp scoped to this minimap's own local circle. NOT the same concept as Clamp elsewhere in this module (that's about the screen/viewport edge for screen-projected widgets) - the name similarity is coincidental, not a shared mechanism. |
| `Background Brush` | Slate Brush |  | Drawn across the minimap's own full square footprint, behind every blip - can be a Material; the circular look itself is the assigned Material's own job (a radial mask), this widget only keeps blips mathematically within range. |
| `Border Brush` | Slate Brush |  | Drawn on top of every blip, e.g. a decorative ring frame. Can be a Material. |
| `Center Icon Brush` | Slate Brush |  | Drawn at dead center, e.g. the player's own arrow icon. Leave CenterIconSize at (0,0) (the default) to skip it entirely. |
| `Center Icon Size` | Vector 2D | `ZeroVector` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Blip Count()` | Integer | How many entries Blips currently has. *(pure)* |
| `Get Blip Screen Position(Integer Blip Index)` | Vector 2D | This blip's current pixel offset FROM THE MINIMAP'S OWN CENTER (already edge-clamped per bClampToEdge/EdgeMarginPixels) - not an absolute widget-local position, since that depends on geometry this function doesn't have. Recomputed fresh each call, cheap. FVector2D::ZeroVector on an out-of-range BlipIndex. *(pure)* |
| `Set Blips(Array of UMGGrouperMinimapBlip New Blips)` |  | Replaces the whole Blips array. |
| `Add Blip(UMGGrouperMinimapBlip New Blip)` | Integer | Appends NewBlip to Blips - returns its index. |
| `Remove Blip(Integer Blip Index)` |  | Removes the blip at BlipIndex. No-ops on an out-of-range BlipIndex. Shifts every later blip's index down by one - don't reuse a cached BlipIndex across a removal without re-checking it. |
| `Set Blip World Location(Integer Blip Index, Vector New World Location)` |  | Runtime setter for one blip's ManualWorldLocation - only meaningful while that blip's own TrackedActor is null. No-ops on an out-of-range BlipIndex. |

### Data Types

#### UMGGrouperMinimapBlip

One blip on a Minimap Radar - see Blips. Plain struct array, index-based (like Equipment Slots Ring's own Slots), not handle-based - unlike Floating Combat Text's transient popups, blips are semi-persistent (added once per tracked actor/objective, removed when that thing goes away), so a stable index is fine and safe to mutate directly - no persistent per-blip Slate children exist to invalidate.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Tracked Actor` | Actor | `nullptr` | If set, overrides ManualWorldLocation every frame with this actor's own live GetActorLocation() - same "actor overrides location" convention as WorldTargetActor elsewhere in this module. A blip DOES keep following a moving actor continuously, unlike Floating Combat Text's popups, which only ever capture a world point once at spawn. |
| `Manual World Location` | Vector | `ZeroVector` | Used when TrackedActor is null. |
| `Icon Brush` | Slate Brush |  | Can be a Material, same as every other fill brush in this module. |
| `Icon Size` | Vector 2D | `16, 16` |  |
| `Clamp To Edge` | Boolean | `true` | true (default) pings at the minimap's own rim, arrow-like, once this blip is beyond WorldRange; false simply stops drawing it beyond range instead - e.g. an objective marker that should always show a direction vs. a decorative blip that should just vanish. |

## See Also

* [World Follower](../hud/world-follower.md)
