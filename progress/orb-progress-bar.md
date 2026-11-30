# Orb Progress Bar

**Pushes a percent into your material. The orb, liquid or glow is all your material.**

![Orb Progress Bar](../docs-assets/orb-progress-bar.gif)

This one draws nothing itself. It's an image with a material, and **Set Percent** writes the value into a scalar parameter. That means it works with any shape or effect your material can do.

**Good for:**

* Mana and health orbs
* Liquid-fill potion meters
* Any custom-shader gauge

## Set It Up

1. Make a material with a scalar parameter called `Percent` that controls the fill.
2. Drag **Orb Progress Bar** from the palette and set **Brush** to that material.
3. Call **Set Percent** (0 to 1).

## Tips & Gotchas

* Different parameter name? Change **Percent Parameter Name**.
* Use **Get Dynamic Material** to drive your material's other parameters too, like glow color or wave speed.
* It does nothing if Brush isn't a material.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Brush` | Slate Brush |  | The visual. Assign a plain texture/color for a flat placeholder look, or a Material for an actual circular/liquid/glow gauge - this widget doesn't care which; Percent is only ever pushed to a material, texture/color brushes just render statically. |
| `Color And Opacity` | Linear Color | `White` | Tint applied on top of Brush. |
| `Percent` | Float | `0` | How full the gauge is, 0-1. Call SetPercent at runtime instead of a plain Blueprint "Set" - see SetPercent. |
| `Percent Parameter Name` | Name | `TEXT("Percent")` | Name of the scalar parameter Percent is pushed into on Brush's dynamic material. Configurable rather than hardcoded - just needs to match whatever name your own material graph gives that parameter. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Percent(Float New Percent)` |  | Runtime setter for Percent - the one you'll actually call every frame/tick for a live gauge. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widget or the material parameter, so the change would silently not appear. No-ops harmlessly if Brush's resource isn't a Material (nothing to push a parameter into). |
| `Set Brush(Slate Brush New Brush)` |  | Runtime setter for Brush - see SetPercent for why this exists. Re-pushes the current Percent to the new Brush's material afterward. |
| `Get Dynamic Material()` | MaterialInstanceDynamic | Returns Brush's dynamic material instance, creating one on first call if Brush's resource object is a plain (non-dynamic) Material - same pattern and name as stock UImage's own GetDynamicMaterial(). Use this to push any OTHER parameters your own material defines (glow color, pulse speed, whatever) directly - this widget only ever owns Percent, it doesn't need to know about anything else your material exposes. Returns nullptr if Brush's resource isn't a Material at all. |
