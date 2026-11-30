# Core Concepts

Every widget in UMGToolkit follows the same few rules. Five minutes here saves a lot of "why isn't it updating" later.

## Three Kinds of Widget

| Kind | What you put in it | Examples |
| --- | --- | --- |
| **Panels** | Child widgets. The panel decides where each child goes. | Grid Panel, Circular Panel, Radial Menu, Tree Panel, Flow Box, Tab Folder |
| **Data widgets** | An array of entries in the Details panel. The widget draws everything itself. | Inventory Grid, Quick Ability Bar, Shop Carousel, Minimap Radar, all the progress bars and charts |
| **Content widgets** | One child, wrapped in a frame or behavior. | Player Card, Button |

Panels give each child extra **Slot** properties. Select a child in the Hierarchy and look under **Slot** in the Details panel, for example a Tree Panel child's **Node ID** and **Parent ID**.

## Rule 1: Use the Setter at Runtime

In Blueprint, a plain **Set** on a widget variable (like Set Percent on the variable directly) only changes the number in memory. The widget on screen doesn't know it changed.

So every widget has setter functions: **Set Percent**, **Set Slot Cooldown**, **Set Entry Dominance**, **Set Value** and so on. Use those at runtime and the widget redraws straight away.

In the Designer you can edit properties normally, the preview updates live.

For panels, call **Refresh Layout** after you change a shape setting (like Radius or Columns) from Blueprint.

The exceptions are widgets that follow the 3D world (Presenter, World Follower, Minimap Radar, Floating Combat Text). They re-read their target every frame, so a plain Set works there too.

## Rule 2: Widgets Don't Animate Themselves

No widget in the plugin has a built-in tween. Every change is instant, and every change fires an event:

* Tab Folder: **On Section Expanded** / **On Section Collapsed**
* Notification Feed: **On Notification Added** / **Dismissed** / **Removed**
* Radial Menu: **On Wedge Hovered** / **Unhovered**
* Accordion Flow: **On Tile Expanded** / **Collapsed**

You hook your own Widget Animation, Timeline or tween library to those events. That's on purpose: a built-in slide-and-bounce would look wrong in half the games out there.

Widgets that remove things (Notification Feed, Floating Combat Text) do it in two steps. First they mark the entry as *dismissing* and fire an event, so you can play an exit animation. Then you call Remove, or a grace timer removes it for you.

## Rule 3: Every Visual Is a Brush

Every fill, track, frame, icon and background is a **Slate Brush**. A brush can be:

* A texture
* A flat color (Draw As: Box or Image with no texture)
* A **material**, for glows, gradients, scrolling patterns or liquid fills

The widgets have no glow or bloom pass of their own. If you want a glowing health ring, give the fill brush a glowing material.

## Angles and Directions

All the round widgets use the same convention:

* `0` degrees points right, `90` points down, `-90` (or `270`) points up. This is screen space, where Y goes down.
* **Start Angle** is where the first item or the empty end of a gauge sits. Gauges default to `-90`, so they start at 12 o'clock.
* **Sweep Angle** `360` is a full circle. Less gives you an arc, like a speedometer.
* **Clockwise** flips the direction.

## Indexes vs Handles

Most widgets with arrays (Quick Ability Bar slots, Segmented Arc Gauge rings, Data Chart series) take an **index**. Removing an entry shifts every later index down by one, so don't keep an index across a removal.

Widgets where entries appear and vanish all the time (Notification Feed, Floating Combat Text) give you a **handle** instead. A handle never changes, and **Is ... Valid** tells you if it's still around.

## World-Space Widgets Go Full Screen

Presenter, World Follower, Floating Combat Text and Analog Cursor work out positions across the whole screen. Put them in a Canvas Panel slot stretched to fill the screen (anchors at full stretch, offsets 0). In a small box, they can only draw inside that box.

## Next

Pick a widget from the sidebar, or start with a [Recipe](../recipes/weapon-wheel.md).
