# Known Limitations

Things that don't work yet, or work in a way you might not expect. Each one has a workaround.

## Layout and Trees

* **Tree Panel** has no zoom or pan. Wrap it in a Scroll Box (or your own zoom widget) for big trees.
* **Tree Panel** always grows top to bottom. No left-to-right mode yet.
* No drag-to-reparent in the **Designer**. Set Parent ID by hand there. At runtime, drag and drop works through On Node Dropped.
* **Slot Horizontal/Vertical Alignment** on UMGToolkit panels doesn't do anything yet. Use Position Offset.

## Radial Menus

* **Radial Menu** owns all input over the disc, so a Button inside a wedge won't get its own click. Use On Wedge Selected.
* **Radial Menu** draws no hover highlight. Do it in On Wedge Hovered.
* **Multi-Ring Radial Menu**: a stick direction can't say which ring you mean, so stick and mouse steering use **Active Ring Index**. Switch it from your own input.

## Rendering

* **Inventory Grid** and **Crosshair Modifiers** don't fade with a parent's Render Opacity. Fade their own Render Opacity, or their brushes' tint, instead.
* **Timeline Scroll Panel**: changing Orientation or Show Scroll Bar after the widget is built doesn't update. Set them in the Designer.

## Other

* **Button**: turning Require Hold To Confirm on at runtime won't add the ring. Pick the mode in the Designer.
* **Presenter** and **World Follower** haven't been tested at unusual DPI / UI scale settings. Report anything off.
* No demo content is bundled. The [Recipes](../recipes/weapon-wheel.md) walk through full setups.
