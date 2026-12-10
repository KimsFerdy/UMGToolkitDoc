# Radial Arc Button

**Bends any flat brush into a real curved slice of the ring.**

![Radial Arc Button](../docs-assets/radial-arc-button.gif)

Radial Arc Button draws its own curved band, so you don't need pre-bent art. Inside a ring, it works out its own slice to match its neighbors, and Inner and Outer Radius become offsets from the ring's Radius. The same values look right on any ring size.

**Good for:**

* Wheels without custom wedge art
* Material-driven slices (glow, gradient, scrolling patterns)
* Rings that change size at runtime

## Set It Up

1. Add **Radial Arc Button** into a Circular Panel or Radial Menu.
2. Set **Background** to a texture or material.
3. Set **Inner Radius** and **Outer Radius**. Inside a ring they're offsets, so `-20` / `20` is a 40 px band on the ring line.
4. For gaps between slices, set **Wedge Margin Degrees** on the parent panel.

## Tips & Gotchas

* Icons inside sit in the middle of the band, not the middle of the circle.
* **Arc Resolution** sets how smooth the curve is. 12 is plenty for most wheels.
* Set the Background brush **Draw As** to **Box** for a bent 9-slice: the corners keep their real pixel size and only the middle stretches along the arc. Margins set in the [Nine-Slice Editor](../editor/nine-slice-editor.md) carry over. **Border** does the same with a hollow middle.
* The texture top faces outward. Tick **Texture Top Faces Center** to flip it.
* On its own (outside a ring), Inner and Outer Radius are plain pixel distances.
* Inside a Circular Panel or Radial Menu, **Arc Start Angle** and **Arc End Angle** are greyed out: the panel sets them from the wedge slice.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Background` | Slate Brush |  |  |
| `Inner Radius` | Float | `-20` | Inner edge of the band. Inside a Circular Panel or Radial Menu it's an offset from the panel's Radius (-20 = 20 px inside the ring), on its own it's a plain pixel radius. |
| `Outer Radius` | Float | `20` | Outer edge of the band. Same rule as Inner Radius: an offset from the panel's Radius inside a ring (20 = 20 px outside it), plain pixels on its own. |
| `Arc Resolution` | Integer | `12` |  |
| `Texture Top Faces Center` | Boolean | `false` | Off: the texture's top faces outward, so a frame with a title bar reads upright on the top wedge. On: the top faces the ring's center (the 1.0 behavior). |
| `Arc Start Angle` | Float | `-22.5` | Where the arc starts, in degrees (0 = right, Y-down). Only used on a standalone button: inside a Circular Panel or Radial Menu the panel sets it from the wedge's slot every layout, so it's greyed out there. |
| `Arc End Angle` | Float | `22.5` | Where the arc ends, in degrees. Same rule as ArcStartAngle: greyed out and panel-driven inside a Circular Panel or Radial Menu. |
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
| `Is Arc Range Driven By Panel()` | Boolean | True when this button sits in a Circular Panel or Radial Menu, which means the panel owns ArcStartAngle/ArcEndAngle.<br>Returns: Whether the arc range is driven by the parent panel. *(pure)* |
| `Set Arc Range(Float In Start Angle, Float In End Angle)` |  | Sets ArcStartAngle/ArcEndAngle and immediately pushes them to the underlying arc widget, if it already exists. Called automatically by the owning Circular Panel/Radial Menu every layout pass, so calling it yourself only sticks on a standalone button. |
| `Set Effective Radii(Float In Effective Inner Radius, Float In Effective Outer Radius)` |  | Pushes the actual absolute pixel radii the arc is drawn at (and that this button's own child content's arc-midpoint default is computed from) down to the underlying Slate widget - WITHOUT touching the authored InnerRadius/OuterRadius offset properties above, so repeated layout passes never compound this owning panel's Radius into them more than once. Called automatically by the owning Circular Panel/Radial Menu every layout pass with Radius + InnerRadius/OuterRadius already added in; only call this by hand if using this widget somewhere other than direct wedge content. |
| `Set Inner Radius(Float New Inner Radius)` |  | Runtime setters for the remaining style properties. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty), it does nothing to the already-built underlying Slate widget, so the change would silently not appear until something else happened to force a full rebuild. These push the change through immediately. |
| `Set Outer Radius(Float New Outer Radius)` |  | See SetInnerRadius. Also asks the owning Circular Panel/Radial Menu to refresh its layout, since OuterRadius drives that panel's own auto-sizing of this wedge's slot (see RearrangeChildren) - without that, the slot's own bounding/hit-test box wouldn't grow or shrink to match. |
| `Set Arc Resolution(Integer New Arc Resolution)` |  | See SetInnerRadius. |
| `Set Background(Slate Brush New Background)` |  | See SetInnerRadius. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Clicked` | - |  |
| `On Hovered` | - |  |
| `On Unhovered` | - |  |
| `On Drag Detected` | - |  |
| `On Drag Enter` | - |  |
| `On Drag Leave` | - |  |
| `On Dropped` | - |  |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Radial Button](../radial/radial-button.md)
* [Radial Menu](../radial/radial-menu.md)
