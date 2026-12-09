# Weapon Wheel

![Weapon Wheel](../docs-assets/recipe-weapon-wheel.gif)

A full weapon wheel: hold a button to open it, slow time, pick with the mouse or stick, show the weapon's name in the middle, release to equip.

## What You Need

[Radial Menu](../radial/radial-menu.md), 8 [Radial Arc Buttons](../radial/radial-arc-button.md), a Text Block for the center label.

## Build the Widget

1. Make `WBP_WeaponWheel` with a Canvas Panel root.
2. Add a centered **Radial Menu**, Radius `200`, **Dead Zone Radius** `60`, **Wedge Margin Degrees** `3` (set on the menu).
3. Add 8 **Radial Arc Buttons**. Give their Background a dark translucent brush. Inner/Outer Radius `-45` / `45`.
4. Put an Image with the weapon icon in each one.
5. Add a Text Block in the center of the canvas, called `WeaponName`.

## Wire It Up

* **On Wedge Hovered**: Get Wedge Widget > Set Render Scale `1.1`. Set `WeaponName` from an array of names using Wedge Index.
* **On Wedge Unhovered**: scale back to `1`.
* **On Wedge Selected**: call your equip function with Wedge Index, then remove the wheel.
* **On Radial Menu Cancelled**: just remove the wheel.

## Open, Slow Time, Close

In your Player Controller:

1. On **Tab pressed**: Create Widget, Add to Viewport, **Set Global Time Dilation** `0.2`, show the mouse cursor and set input mode to Game and UI.
2. Every tick while open, if using a gamepad: **Update Selection From Direction** with the right stick, as it comes. For a hidden cursor, see Mouse Steering on the [Radial Menu](../radial/radial-menu.md) page.
3. On **Tab released**: call **Confirm Selection** on the menu, set time dilation back to `1` and hide the cursor.

Confirm Selection fires On Wedge Selected if something is hovered, or On Radial Menu Cancelled if not, so releasing in the middle cancels.

## Make It Feel Good

* Fade the wheel in with a Widget Animation on open.
* Play a tick sound in On Wedge Hovered.
* Give the Background a material with a soft glow for the hovered wedge (swap brushes with **Set Background**).
