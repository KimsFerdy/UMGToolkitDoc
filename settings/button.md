# Button

**A themed button with four brushes and a built-in hold-to-confirm ring.**

![Button](../docs-assets/button.gif)

Underneath it's a real stock button, so hover, press, keyboard and gamepad focus all work as normal. On top you get four separate brushes (not just a tint) and an optional hold-to-confirm ring.

**Good for:**

* Menu buttons in your own art style
* "Hold E to interact" prompts
* Dangerous actions like Delete Save

## Set It Up

1. Drag **Button** from the palette.
2. Set **Normal Brush**, **Hovered Brush**, **Pressed Brush** and **Disabled Brush**.
3. Drop a Text or Image inside.
4. Bind **On Clicked**, or tick **Require Hold To Confirm** and bind **On Hold Confirmed**.

## Tips & Gotchas

* In hold mode, **On Clicked** never fires and letting go early does nothing.
* **On Hold Progress Changed** gives you the fill amount for a sound or rumble.
* Pick the hold mode in the Designer. Turning it on at runtime won't add the ring.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Normal Brush` | Slate Brush |  |  |
| `Hovered Brush` | Slate Brush |  |  |
| `Pressed Brush` | Slate Brush |  |  |
| `Disabled Brush` | Slate Brush |  |  |
| `Content Padding` | Margin | `8` |  |
| `Content Horizontal Alignment` | EHorizontalAlignment | `HAlign_Center` |  |
| `Content Vertical Alignment` | EVerticalAlignment | `VAlign_Center` |  |
| `Require Hold To Confirm` | Boolean | `false` | If true, a plain click does nothing - the button must be held down for HoldDuration seconds instead, with HoldRingBrush filling around it as a progress cue. |
| `Hold Duration` | Float | `1` |  |
| `Hold Ring Brush` | Slate Brush |  | Can be a Material, same as every other fill brush in this module. |
| `Hold Ring Radius` | Float | `40` | Outer radius of the ring, in pixels - centered on the button's own center, so size this relative to the button's own footprint. |
| `Hold Ring Thickness` | Float | `4` |  |
| `Hold Ring Arc Resolution` | Integer | `32` |  |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Clicked` | - | Fires on a plain click. Never fires while bRequireHoldToConfirm is true - use OnHoldConfirmed instead. |
| `On Hovered` | - |  |
| `On Unhovered` | - |  |
| `On Hold Progress Changed` | `Percent` (Float) | Fires repeatedly while holding, 0-1. Hold-to-confirm only. |
| `On Hold Confirmed` | - | Fires once the hold reaches HoldDuration. Hold-to-confirm only. |
