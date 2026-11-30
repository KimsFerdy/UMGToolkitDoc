# World Follower

**Pins any widget to a world position or actor, and decides what happens at the screen edge.**

![World Follower](../docs-assets/world-follower.gif)

Put one widget inside (a nameplate, a health bar, a waypoint) and it rides the target's spot on screen. When the target leaves the screen, **Edge Behavior** decides: Clamp slides it along the edge, Fade fades it out, Disappear hides it.

**Good for:**

* Enemy nameplates and health bars
* Off-screen objective arrows
* Interaction prompts over objects

## Set It Up

1. Drag **World Follower** into a full-screen Canvas slot.
2. Drop your nameplate widget inside it.
3. Set **World Target Actor** (or **World Target Location**) from Blueprint.
4. Set **World Space Offset**, for example `0, 0, 120` to float above the head.
5. Pick **Edge Behavior**.

## Tips & Gotchas

* Stretch this widget over the whole screen (Canvas slot anchors at full stretch). It works out positions across the whole viewport.
* The child's Slot **Position Offset** works as an extra screen-space nudge.
* **On Screen Edge Reached** / **Exited** fire whatever the Edge Behavior is. Use them for a sound or flash.
* **Distance Threshold** fires **On Distance Threshold Reached** when the camera crosses that distance, handy to fade nameplates far away.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `World Target Location` | Vector | `ZeroVector` | Where the content follows, in world space. Ignored while WorldTargetActor is set. |
| `World Target Actor` | Actor | `nullptr` | If set, overrides WorldTargetLocation every frame with this actor's own live GetActorLocation() - use this to track a moving actor. |
| `World Space Offset` | Vector | `FVector(0, 0, 100)` | Added to the effective target location BEFORE projecting - world-space, so it scales/foreshortens correctly with distance and camera angle (e.g. floats a fixed distance above an actor's own head). |
| `Edge Behavior` | UMGGrouperEdgeBehavior | `Clamp` | How the content reacts once its projected position leaves the viewport rect - see UMGGrouperEdgeBehavior's own comment. Defaults to Clamp, unlike Presenter's own default of None, since a follower riding off the edge of the screen with no adjustment at all is rarely the intended look for a NEW widget built around this behavior. |
| `Edge Margin Pixels` | Float | `24` | Clamp only: how far from the true viewport edge the content is kept, in pixels. |
| `Fade Start Distance Pixels` | Float | `48` | Fade only: distance from the viewport edge, in pixels, at which the content starts ramping down to fully transparent. |
| `Distance Threshold` | Float | `0` | World-space distance from the player's own camera at which OnDistanceThresholdReached fires. 0 disables distance tracking entirely - purely a mechanism (the event), never affects visuals on its own, same "expose the event, the dev's Blueprint decides what it means" philosophy as every other event in this module. |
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
| `Set World Target Location(Vector New World Target Location)` |  | Convenience wrapper - a plain Blueprint "Set" on WorldTargetLocation already works without this, same reasoning as SetWorldTargetLocation. |
| `Set World Target Actor(Actor New World Target Actor)` |  | Convenience wrapper - see WorldTargetActor. Pass nullptr to go back to tracking a fixed WorldTargetLocation. |
| `Is Target On Screen()` | Boolean | Whether the target was successfully projected onto the screen as of the last Tick - false while it's behind the camera, there's no valid owning player yet, etc. Independent of EdgeBehavior/the viewport-rect check that drives OnScreenEdgeReached - see IsTargetOnScreen for the identical contract. *(pure)* |
| `Get Last Projected Local Position()` | Vector 2D | The target's last successfully projected position (before centering/EdgeBehavior adjustment), in this widget's own local space. FVector2D::ZeroVector if IsTargetOnScreen is false. *(pure)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Screen Edge Reached` | - | Fires once when the projected position leaves the viewport rect (or the target goes behind the camera) - regardless of which EdgeBehavior is active. |
| `On Screen Edge Exited` | - | Fires once when the projected position re-enters the viewport rect after having left it. |
| `On Distance Threshold Reached` | - | Fires once each time world distance from the player's own camera crosses DistanceThreshold, either direction. Never fires while DistanceThreshold <= 0. |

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

* [Presenter](../hud/presenter.md)
* [Enemy Nameplates](../recipes/enemy-nameplates.md)
