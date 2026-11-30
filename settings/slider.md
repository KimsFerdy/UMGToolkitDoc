# Slider

**A themed slider that draws its fill, with steps and ruler ticks.**

![Slider](../docs-assets/slider.gif)

Stock sliders only draw a handle on a line. This one draws a fill from the start up to the handle, and lets you click anywhere on the track to jump there.

**Good for:**

* Volume and sensitivity sliders
* Brightness and FOV
* Crafting or bet amount pickers

## Set It Up

1. Drag **Slider** from the palette.
2. Set **Min Value**, **Max Value** and **Slider Size**.
3. Set **Track Brush**, **Fill Brush** and **Handle Brush**.
4. Bind **On Value Changed** (fires live while dragging).

## Tips & Gotchas

* Vertical sliders need a tall Slider Size, it doesn't swap on its own.
* **Snap To Steps** + **Step Size** for whole-number steps.
* **Segment Count** draws ruler ticks, they don't snap.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Value` | Float | `0` |  |
| `Min Value` | Float | `0` |  |
| `Max Value` | Float | `1` |  |
| `Orientation` | EOrientation | `Orient_Horizontal` | The drag/value axis. SliderSize is read literally regardless of this setting (e.g. a vertical slider needs a tall, narrow SliderSize authored directly - it is not auto-swapped), same literal-size convention as every other widget in this module. Vertical sliders keep MinValue at the bottom and MaxValue at the top (a volume slider fills upward). |
| `Slider Size` | Vector 2D | `200, 24` | Overall footprint of the whole control - this is a fully custom-paint widget, so unlike Button there's no content to size around. |
| `Snap To Steps` | Boolean | `false` | Snaps Value to the nearest multiple of StepSize on every change (SetValue, a click, or a drag). |
| `Step Size` | Float | `0.1` |  |
| `Disabled Tint` | Linear Color | `0.5, 0.5, 0.5, 1` | Multiplied into every drawn element's own tint when this widget is disabled (GetIsEnabled() == false), on top of the inherited render-opacity tint - the one visual concession a fully custom-paint widget needs for disabled state, since there's no separate DisabledBrush set the way Button has one per state. |
| `Track Brush` | Slate Brush |  |  |
| `Fill Brush` | Slate Brush |  | Drawn from the track's own start up to the handle's center - the fill visualization stock USlider doesn't give you at all. |
| `Track Thickness` | Float | `4` | Thickness of the track/fill along the CROSS axis (e.g. bar height for a horizontal slider), centered within SliderSize's own cross-axis extent. |
| `Handle Brush` | Slate Brush |  |  |
| `Handle Size` | Vector 2D | `20, 20` |  |
| `Segment Count` | Integer | `0` | Reference ruler ticks along the track, evenly spaced - purely decorative, not a functional divide, same convention as Layered Resource Bar's own SegmentCount. 0 or 1 draws none. |
| `Segment Tick Color` | Linear Color | `White` |  |
| `Segment Tick Thickness` | Float | `1` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Value(Float New Value)` |  | Runtime setter for Value - the one you'll actually call from outside code (e.g. syncing to a settings value). Necessary because a plain Blueprint "Set" on a BlueprintReadWrite UPROPERTY only writes memory, it doesn't push to the already-built Slate widget - same reason as every other runtime setter in this module. Clamps to [MinValue, MaxValue], then step-snaps if bSnapToSteps. No-ops (does not refresh or fire OnValueChanged) if the resulting value doesn't actually differ from the current one. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Value Changed` | `New Value` (Float) |  |
