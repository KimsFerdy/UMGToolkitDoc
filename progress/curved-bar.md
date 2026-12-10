# Curved Bar

**A health or stamina bar bent along an arc, with a damage trail.**

![Curved Bar](../docs-assets/curved-bar.gif)

A bar that bends around a point, like the health and stamina arcs next to the crosshair in third-person shooters. Track, fill, trail and frame are brushes bent with the same 9-slice rules as [Radial Arc Button](../radial/radial-arc-button.md), so a Box brush keeps its end caps and frame corners crisp at any length. When the value drops, a trail holds for a moment and drains down to it, so big hits read at a glance.

**Good for:**

* Health and stamina next to the crosshair
* Ammo and heat arcs on weapons
* Boss bars that frame the screen

## Set It Up

1. Drag **Curved Bar** from the palette.
2. Set **Radius**, **Thickness**, **Start Angle** and **Sweep Angle**. Start Angle is the empty end.
3. Set **Track Brush**, **Fill Brush** and **Trail Brush**. Box brushes keep their caps.
4. At runtime call **Set Percent**. Pass **Instant** to skip the trail, e.g. on respawn.

## Tips & Gotchas

* Two bars with mirrored angles (e.g. Start 120 clockwise and Start 60 counter-clockwise) make a pair around the crosshair.
* **Trail Delay** and **Trail Speed** set how long the trail holds and how fast it drains.
* **Frame Brush** draws on top of everything for a border.
* Textures face outward. Tick **Texture Top Faces Center** to flip them.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Track Brush` | Slate Brush |  | Empty part of the bar, drawn along the whole arc. |
| `Trail Brush` | Slate Brush |  | The damage trail between the old and new value after a drop. |
| `Fill Brush` | Slate Brush |  | The filled part. Box (9-slice) keeps its end cap the same size at any percent. |
| `Frame Brush` | Slate Brush |  | Drawn on top along the whole arc, for a border or glass. Leave the image empty for none. |
| `Radius` | Float | `200` | Distance from the center of the circle to the middle of the bar, in pixels. |
| `Thickness` | Float | `14` | How thick the bar is, in pixels. |
| `Start Angle` | Float | `120` | Where the bar starts (the empty-to-full end), in degrees. 0 = right, 90 = down. |
| `Sweep Angle` | Float | `70` | How far the bar bends, in degrees. |
| `Clockwise` | Boolean | `true` | Which way the fill grows from Start Angle. |
| `Arc Resolution` | Integer | `12` | How smooth the curve is. 12 is plenty for most bars. |
| `Texture Top Faces Center` | Boolean | `false` | Off: the textures' top faces outward. On: it faces the circle's center. |
| `Percent` | Float | `1` | Current value, 0 to 1. Use Set Percent at runtime so the trail animates. |
| `Show Trail` | Boolean | `true` | Shows the damage trail when the value drops. |
| `Trail Delay` | Float | `0.4` | Seconds the trail waits before draining. |
| `Trail Speed` | Float | `0.6` | How fast the trail drains, in percent of the bar per second. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Percent(Float New Percent, Boolean Instant = false)` |  | Sets the bar's value. A drop leaves the trail behind to drain, a rise moves both right away.<br>`New Percent`: New value, 0 to 1.<br>`Instant`: Skips the trail, e.g. when respawning. |
| `Get Trail Percent()` | Float | Where the damage trail currently ends.<br>Returns: Trail value, 0 to 1. Equal to Percent once it has drained. *(pure)* |

## See Also

* [Radial Progress Bar](../progress/radial-progress-bar.md)
* [Radial Arc Button](../radial/radial-arc-button.md)
