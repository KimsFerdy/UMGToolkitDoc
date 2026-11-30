# Radial Button

**A wedge whose background turns to face outward while its icons stay upright.**

![Radial Button](../docs-assets/radial-button.gif)

Use Radial Button when you already have wedge art. Draw your background pointing right (0 degrees) and the panel rotates each copy to face outward. Children stay upright and centered on the button.

**Good for:**

* Wheels with hand-drawn wedge art
* Cheap wedges on mobile (one rotated image, no custom geometry)

## Set It Up

1. Add **Radial Button** into a Circular Panel or Radial Menu.
2. Set **Background** to your wedge art, drawn pointing right.
3. Drop icons or text inside it.

## Tips & Gotchas

* Works on its own too. Its own **On Clicked**, **On Hovered** and drag events fire wherever it is.
* At runtime use **Set Background**. A plain Set won't update the image.
* No wedge art? [Radial Arc Button](radial-arc-button.md) draws the curved slice for you.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Background` | Slate Brush |  | Brush rendered behind Content, rotated by BackgroundAngle. |
| `Background Angle` | Float | `0` | Rotation applied to Background only, in degrees - Content is never rotated. Leave this alone in normal use: the owning Circular Panel/Radial Menu sets it automatically every layout pass to match this button's own wedge angle. Only set it by hand if you're using this widget somewhere other than as direct wedge content (e.g. previewing it standalone). |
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
| `Set Background Angle(Float New Angle)` |  | Sets BackgroundAngle and immediately pushes the resulting rotation to the underlying Slate image, if it already exists. Called automatically by the owning Circular Panel/Radial Menu every layout pass. |
| `Set Background(Slate Brush New Background)` |  | Runtime setter for Background. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty), it does nothing to the already-built underlying Slate image, so the change would silently not appear. This pushes it through immediately. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Clicked` | - | Fires on a plain click (mouse down + up without exceeding the drag threshold) directly on this button - independent of whether it's placed inside a Radial Menu wedge (that panel's own wedge-level OnWedgeSelected is a separate, coexisting system). Works even if every child has no interactive elements of its own - so you no longer need to nest a Button inside just to make this widget directly clickable. |
| `On Hovered` | - | Fires when the cursor starts hovering this button directly. |
| `On Unhovered` | - | Fires when the cursor stops hovering this button directly. |
| `On Drag Detected` | - | Fires once a press on this button moves past Slate's drag threshold - a drag has genuinely started, as opposed to a click. Purely a notification; the drag is already underway by the time this fires. |
| `On Drag Enter` | - | Fires while a drag (started from another Radial Button/Radial Arc Button) is hovering over this button, before it's dropped - use for drop-target highlighting. |
| `On Drag Leave` | - | Fires when a drag (started from another Radial Button/Radial Arc Button) stops hovering over this button without dropping. |
| `On Dropped` | - | Fires when a drag (started from another Radial Button/Radial Arc Button) is released over this button. Only fires for drags that originated from one of our own interactive buttons; drops of anything else are ignored. |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Radial Arc Button](../radial/radial-arc-button.md)
* [Radial Menu](../radial/radial-menu.md)
