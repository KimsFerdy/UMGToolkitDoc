# Presenter

**A callout panel with a line drawn to a real object in the 3D scene.**

![Presenter](../docs-assets/presenter.gif)

You place the panel. The line runs from the panel to wherever the target is on screen, every frame, even as the camera moves. Think of a car configurator pointing at the actual wheel.

**Good for:**

* Product and car configurators
* Tutorial callouts pointing at things
* Architecture walkthroughs

## Set It Up

1. Drag **Presenter** into a full-screen Canvas slot.
2. Drop your callout panel inside. Place it with the Slot **Position Offset**.
3. Set **World Target Actor** or **World Target Location**.
4. Set **Line Start Anchor Normalized** for where on the panel the line starts (default is bottom center).
5. Optional: **End Marker Brush** for a pin at the target.

## Tips & Gotchas

* Stretch this widget over the whole screen (Canvas slot anchors at full stretch). It works out positions across the whole viewport.
* **Edge Behavior** defaults to None here. Set Clamp to keep the end marker on screen.
* **Is Target On Screen** tells you if the line is drawing.
* Several callouts means several Presenters, one per panel.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `World Target Location` | Vector | `ZeroVector` | Where the line points to, in world space. Ignored while WorldTargetActor is set. |
| `World Target Actor` | Actor | `nullptr` | If set, overrides WorldTargetLocation every frame with this actor's own live GetActorLocation() - use this to track a moving object instead of a fixed point. |
| `Line Start Anchor Normalized` | Vector 2D | `0.5, 1` | Where on the content panel's own box the line starts, 0-1 on both axes (e.g. (0.5, 1) = bottom-center, like a speech-bubble tail). |
| `Line Color` | Linear Color | `White` |  |
| `Line Thickness` | Float | `2` |  |
| `Start Marker Brush` | Slate Brush |  | Drawn centered on the line's own start point. Can be a Material. Leave StartMarkerSize at (0,0) (the default) to skip it entirely - the content panel itself usually already anchors the start visually. |
| `Start Marker Size` | Vector 2D | `ZeroVector` |  |
| `End Marker Brush` | Slate Brush |  | Drawn centered on the projected world target - the "you are here" pin. Can be a Material. |
| `End Marker Size` | Vector 2D | `12, 12` |  |
| `Edge Behavior` | UMGGrouperEdgeBehavior | `None` | How the line/end marker react once the projected target leaves the viewport rect (as opposed to being behind the camera entirely, which already stops drawing regardless of this setting - see IsTargetOnScreen). Defaults to None so existing Presenter content keeps behaving exactly as before this property existed: the target can project anywhere, on or off the visible viewport, with no clamping/hiding/fading applied. Shared with World Follower - see UMGGrouperEdgeBehavior's own comment. |
| `Edge Margin Pixels` | Float | `24` | Clamp only: how far from the true viewport edge the end marker is kept, in pixels. |
| `Fade Start Distance Pixels` | Float | `48` | Fade only: distance from the viewport edge, in pixels, at which the line/markers start ramping down to fully transparent. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Position Offset` | Vector 2D | `ZeroVector` | Manual nudge applied on top of the panel's formula-computed position, in local panel space (pixels). |
| `Size Mode` | UMGGrouperSizeMode | `Fixed` | How this child's size is determined. See UMGGrouperSizeMode. Defaults to the owning panel's DefaultSizeMode when added. |
| `Size` | Vector 2D | `100, 100` | Used only when SizeMode is Fixed; ignored (the child's own desired size is used instead) when AutoSize. |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  |
| `Z Order` | Integer | `0` | Z-order within the panel's underlying constraint canvas; higher draws on top. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set World Target Location(Vector New World Target Location)` |  |  |
| `Set World Target Actor(Actor New World Target Actor)` |  | Convenience wrapper - see WorldTargetActor. Pass nullptr to go back to tracking a fixed WorldTargetLocation. |
| `Is Target On Screen()` | Boolean | Whether the target was successfully projected onto the screen as of the last Tick - false while it's behind the camera, there's no valid owning player yet, etc. The line/markers simply don't draw while this is false. *(pure)* |
| `Get Last Projected Local Position()` | Vector 2D | The target's last successfully projected position, in this widget's own local space - INDEX_NONE-style FVector2D::ZeroVector if IsTargetOnScreen is false. Exposed for advanced custom drawing on top of this widget. *(pure)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Screen Edge Reached` | - | Fires once when the target leaves view - either behind the camera entirely, or projected but outside the viewport rect. Fires regardless of which EdgeBehavior is active (independent of it, same as World Follower's own identical pair). |
| `On Screen Edge Exited` | - | Fires once when the target re-enters view after having left it. |

### Data Types

#### UMGGrouperEdgeBehavior

How a widget that tracks a projected screen position reacts once that position leaves the viewport - shared between World Follower and Presenter, so "slide on the edge" or "disappear off-screen" means the exact same thing and looks the exact same way on either widget.

| Value | What it means |
| --- | --- |
| `None` | No adjustment - position/visibility/opacity are used exactly as projected, unclamped. |
| `Clamp` | Position is clamped to stay within the viewport (minus a margin) - reads as sliding along/pinned to the edge, like a compass/objective arrow. |
| `Disappear` | Hidden entirely while the raw projected position is outside the viewport; reappears immediately once back inside. |
| `Fade` | Opacity ramps down to 0 as the projected position approaches/crosses the viewport edge, position stays clamped so it doesn't visually run off while fading. |

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [World Follower](../hud/world-follower.md)
