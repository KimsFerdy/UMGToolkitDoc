# Quick Start (5 Minutes)

![Quick Start (5 Minutes)](../docs-assets/quickstart-wheel.gif)

This builds a working weapon wheel: six wedges, a hover highlight, and a print when you pick one. It works with the mouse, and with a gamepad stick at the end.

## 1. Make a Widget Blueprint

In the Content Browser, right-click and pick **User Interface > Widget Blueprint**, then **User Widget**. Call it `WBP_WeaponWheel` and open it.

Add a **Canvas Panel** as the root if there isn't one.

## 2. Add a Radial Menu

Search the palette for **Radial Menu** and drag it onto the canvas. In its slot, set **Anchors** to the center and **Alignment** to `0.5, 0.5`, so it sits in the middle of the screen.

In the Details panel, set **Radius** to `160`.

## 3. Add Six Wedges

Drag a **Radial Arc Button** onto the Radial Menu six times. They spread around the circle on their own, and each one bends into a slice of the ring.

Select the Radial Menu and set **Wedge Margin Degrees** to `4`. You now have six separate slices with a gap between them.

Drop an **Image** into each Radial Arc Button and give it a weapon icon. The icons sit in the middle of each slice.

## 4. Highlight on Hover

Select the Radial Menu and go to the **Graph**. In the Details panel under **Events**, click **+** next to **On Wedge Hovered** and **On Wedge Unhovered**.

* On Wedge Hovered: **Get Wedge Widget** (Wedge Index) > **Set Render Scale** `1.15, 1.15`.
* On Wedge Unhovered: same thing, back to `1, 1`.

The Radial Menu never draws a highlight itself. You decide what hovering looks like.

## 5. Do Something on Select

Add **On Wedge Selected** and connect a **Print String** with the Wedge Index. Index 0 is the first wedge you added, and they go around in order.

Add the widget to the viewport from your Player Controller or Level Blueprint (**Create Widget** > **Add to Viewport**) and press Play. Hover and click.

## 6. Add a Gamepad (Optional)

While the wheel is open, every frame:

1. Read your stick as a 2D vector.
2. Call **Update Selection From Direction** with it. If pushing up selects the bottom wedge, flip the Y (multiply Y by -1).
3. On your confirm button, call **Confirm Selection**.

Both go through the same hover and select events as the mouse, so your highlight code from step 4 just works.

## Next

* Why the menu doesn't need a refresh call but a progress bar does: [Core Concepts](core-concepts.md)
* Two rings, categories outside and items inside: [Multi-Ring Radial Menu](../radial/multi-ring-radial-menu.md)
* The full wheel with icons, names and a center label: [Recipe: Weapon Wheel](../recipes/weapon-wheel.md)
