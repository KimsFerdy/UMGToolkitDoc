PAGES = [
dict(slug='README', title='UMGToolkit', tagline='60+ runtime UMG widgets that stock Unreal doesn\'t ship. Radial menus, skill trees, drag-drop inventory, minimap, trading chart, settings rows, a gamepad cursor and more.',
     gifs=[('hero.gif', 'Fast montage: weapon wheel firing, Bento Grid tiling in, inventory drag-merge, Presenter line snapping to a part, constellation unlocking, crosshair charging, Trading Chart candle closing, Analog Cursor clicking a button')],
     intro='''Stock UMG gives you boxes, canvases and one progress bar. Everything else a game UI needs, like a weapon wheel, a talent tree, an inventory you can drag items around in or a minimap, you end up building yourself in Blueprint. Then you build it again in the next project.

UMGToolkit is 60 of those widgets, already built in C++. They sit in the Widget Designer palette next to the stock ones, under **UMG ToolKit**, each named **UMGTK** plus the widget name (UMGTK Radial Menu, UMGTK Button...). You drop them in, give them your own brushes and materials, and drive them from Blueprint.''',
     sections=[
('What\'s Inside', '''| Category | Widgets |
| --- | --- |
| [Layout Panels](layout/grid-panel.md) | Grid, Oblique, Circular, Triangular, Hexagonal, Radar, Bento Grid, Orbital Stat Viewer, Flow Box, Fill Flow, Accordion Flow |
| [Radial Menus](radial/radial-menu.md) | Radial Menu, Multi-Ring Radial Menu, Radial Button, Radial Arc Button |
| [Progress Bars & Gauges](progress/radial-progress-bar.md) | Radial, Segmented Arc, Hexagonal Ring, Striped, Zigzag, Curved, Stacked, Layered Resource, Dominance Radial, Dominance Bar, Quick Ability Bar |
| [Trees & Progression](systems/tree-panel.md) | Tree Panel, Reward Ladder, Skill Web |
| [Inventory & Shop](inventory/inventory-grid.md) | Drag-Drop Inventory Grid, Equipment Slots Ring, Shop Carousel, Tactical Formation Selector, Player Card |
| [HUD & World-Space UI](hud/minimap-radar.md) | Minimap Radar, World Follower, Presenter, Floating Combat Text, Notification Feed, Crosshair Modifiers |
| [Charts](charts/sparkline.md) | Sparkline, Data Chart, Multi-Stat Radar Chart, Trading Chart |
| [Menus & Lists](menus/tab-folder.md) | Tab Folder / Accordion, Modal Stack Manager, Timeline Scroll Panel, Leaderboard Ladder |
| [Settings Menus](settings/settings-rows.md) | 9 Settings Rows, Button, Toggle Switch, Slider |
| [Input](input/analog-cursor.md) | Analog Cursor |
| [Editor Tools](editor/nine-slice-editor.md) | Nine-Slice Editor |

The full list with one line per widget is in [All Widgets](reference/all-widgets.md).'''),
('How It Works', '''* **Native widgets.** Every widget is a real C++ UMG widget, not a Widget Blueprint you have to copy around. Drag it from the palette, set it up in the Details panel.
* **Your art, not ours.** Every visual is a Slate brush, so a texture, a color or a material. Nothing ships with a fixed look you have to fight.
* **Events, not animations.** Widgets don't animate themselves. They change state instantly and fire an event (opened, hovered, unlocked, dismissed), and you play your own Widget Animation or tween on it. That's why they fit any art style.
* **Blueprint first.** 220+ Blueprint functions and 90+ events. You don't need to touch C++, but the source is there if you want to.
* **Ships in your game.** The widgets live in a runtime module with no editor dependencies, so they package into shipping builds. The code is plain engine C++ (Core, Engine, UMG, Slate) with no platform-specific parts.'''),
('Where to Start', '''New here? Do **[Installation](getting-started/installation.md)**, then **[Quick Start](getting-started/quick-start.md)**. You'll have a working weapon wheel in about 5 minutes.

Then read **[Core Concepts](getting-started/core-concepts.md)**. It's short, and it explains the three rules every widget follows. Most "why isn't this updating" questions are answered there.

Want to build a whole screen? The **Recipes** section walks through a [weapon wheel](recipes/weapon-wheel.md), a [talent tree](recipes/talent-tree.md), an [inventory screen](recipes/inventory-screen.md), an [options menu](recipes/options-menu.md), [enemy nameplates](recipes/enemy-nameplates.md) and a [stock market minigame](recipes/stock-market-minigame.md).'''),
('Supported Engines', 'Unreal Engine 5.2 to 5.8, compiled and checked on each version for Windows (Win64), and compiled for Linux (game builds, UE 5.4). Developed and tested on Windows with UE 5.4. Mac, Android and iOS use the same platform-neutral code but are not tested yet; this page will say so once they are.'),
('Support', 'Found a bug or want a widget? Open an issue on [GitHub](https://github.com/KimsFerdy/UMGToolkitDoc/issues).'),
     ]),

dict(slug='getting-started/installation', title='Installation',
     gifs=[('install-palette.png', 'Widget Designer palette with the UMG ToolKit category expanded')],
     sections=[
('From Fab', '''1. Open the **Epic Games Launcher**, go to **Fab Library** and find **UMGToolkit**.
2. Click **Install to Engine** and pick your engine version.
3. Open your project, go to **Edit > Plugins**, search for **UMGToolkit** and tick it.
4. Restart the editor when it asks.'''),
('Check It Worked', '''Open any Widget Blueprint. In the **Palette** panel there's now a **UMG ToolKit** category with all the widgets in it.

If you don't see it, type "UMGTK" in the palette search box to list every widget in the kit. The same name works in Blueprint pickers and Cast nodes (Cast To UMGTK Radial Menu). In C++ and Python the classes keep their real names, e.g. `UUMGGrouperRadialMenu`.'''),
('What Gets Installed', '''Two modules:

* **UMGGrouper** (Runtime): all the widgets. This one ships in your packaged game.
* **UMGToolkit** (Editor): the [Nine-Slice Editor](../editor/nine-slice-editor.md). Editor only, it never ends up in a build.

No content, no project settings and no extra plugins. Nothing changes in your project until you place a widget.'''),
('Using It From C++', '''Blueprint-only projects can skip this. If you want to use the widgets from C++, add the runtime module to your `.Build.cs`:

```csharp
PublicDependencyModuleNames.AddRange(new string[] { "UMG", "UMGGrouper" });
```

Widget class names start with `UUMGGrouper`, for example `UUMGGrouperRadialMenu`.'''),
('Next', '[Quick Start](quick-start.md): build a weapon wheel in 5 minutes.'),
     ]),

dict(slug='getting-started/quick-start', title='Quick Start (5 Minutes)',
     intro='This builds a working weapon wheel: six wedges, a hover highlight, and a print when you pick one. It works with the mouse, and with a gamepad stick at the end.',
     gifs=[('quickstart-wheel.gif', 'The finished quick-start wheel: hovering wedges with the mouse, each one scaling up, then clicking one')],
     sections=[
('1. Make a Widget Blueprint', '''In the Content Browser, right-click and pick **User Interface > Widget Blueprint**, then **User Widget**. Call it `WBP_WeaponWheel` and open it.

Add a **Canvas Panel** as the root if there isn't one.'''),
('2. Add a Radial Menu', '''Search the palette for **Radial Menu** and drag it onto the canvas. In its slot, set **Anchors** to the center and **Alignment** to `0.5, 0.5`, so it sits in the middle of the screen.

In the Details panel, set **Radius** to `160`.'''),
('3. Add Six Wedges', '''Drag a **Radial Arc Button** onto the Radial Menu six times. They spread around the circle on their own, and each one bends into a slice of the ring.

Select the Radial Menu and set **Wedge Margin Degrees** to `4`. You now have six separate slices with a gap between them.

Drop an **Image** into each Radial Arc Button and give it a weapon icon. The icons sit in the middle of each slice.'''),
('4. Highlight on Hover', '''Select the Radial Menu and go to the **Graph**. In the Details panel under **Events**, click **+** next to **On Wedge Hovered** and **On Wedge Unhovered**.

* On Wedge Hovered: **Get Wedge Widget** (Wedge Index) > **Set Render Scale** `1.15, 1.15`.
* On Wedge Unhovered: same thing, back to `1, 1`.

The Radial Menu never draws a highlight itself. You decide what hovering looks like.'''),
('5. Do Something on Select', '''Add **On Wedge Selected** and connect a **Print String** with the Wedge Index. Index 0 is the first wedge you added, and they go around in order.

Add the widget to the viewport from your Player Controller or Level Blueprint (**Create Widget** > **Add to Viewport**) and press Play. Hover and click.'''),
('6. Add a Gamepad (Optional)', '''While the wheel is open, every frame:

1. Read your stick as a 2D vector.
2. Call **Update Selection From Direction** with it, as it comes. The menu flips Y for you (**Input Y Points Up**).
3. On your confirm button, call **Confirm Selection**.

Both go through the same hover and select events as the mouse, so your highlight code from step 4 just works.'''),
('Next', '''* Why the menu doesn't need a refresh call but a progress bar does: [Core Concepts](core-concepts.md)
* Two rings, categories outside and items inside: [Multi-Ring Radial Menu](../radial/multi-ring-radial-menu.md)
* The full wheel with icons, names and a center label: [Recipe: Weapon Wheel](../recipes/weapon-wheel.md)'''),
     ]),

dict(slug='getting-started/core-concepts', title='Core Concepts',
     intro='Every widget in UMGToolkit follows the same few rules. Five minutes here saves a lot of "why isn\'t it updating" later.',
     sections=[
('Three Kinds of Widget', '''| Kind | What you put in it | Examples |
| --- | --- | --- |
| **Panels** | Child widgets. The panel decides where each child goes. | Grid Panel, Circular Panel, Radial Menu, Tree Panel, Flow Box, Tab Folder |
| **Data widgets** | An array of entries in the Details panel. The widget draws everything itself. | Inventory Grid, Quick Ability Bar, Shop Carousel, Minimap Radar, all the progress bars and charts |
| **Content widgets** | One child, wrapped in a frame or behavior. | Player Card, Button |

Panels give each child extra **Slot** properties. Select a child in the Hierarchy and look under **Slot** in the Details panel, for example a Tree Panel child's **Node ID** and **Parent ID**.'''),
('Rule 1: Use the Setter at Runtime', '''In Blueprint, a plain **Set** on a widget variable (like Set Percent on the variable directly) only changes the number in memory. The widget on screen doesn't know it changed.

So every widget has setter functions: **Set Percent**, **Set Slot Cooldown**, **Set Entry Dominance**, **Set Value** and so on. Use those at runtime and the widget redraws straight away.

In the Designer you can edit properties normally, the preview updates live.

For panels, call **Refresh Layout** after you change a shape setting (like Radius or Columns) from Blueprint.

The exceptions are widgets that follow the 3D world (Presenter, World Follower, Minimap Radar, Floating Combat Text). They re-read their target every frame, so a plain Set works there too.'''),
('Rule 2: Widgets Don\'t Animate Themselves', '''No widget in the plugin has a built-in tween. Every change is instant, and every change fires an event:

* Tab Folder: **On Section Expanded** / **On Section Collapsed**
* Notification Feed: **On Notification Added** / **Dismissed** / **Removed**
* Radial Menu: **On Wedge Hovered** / **Unhovered**
* Accordion Flow: **On Tile Expanded** / **Collapsed**

You hook your own Widget Animation, Timeline or tween library to those events. That's on purpose: a built-in slide-and-bounce would look wrong in half the games out there.

Widgets that remove things (Notification Feed, Floating Combat Text) do it in two steps. First they mark the entry as *dismissing* and fire an event, so you can play an exit animation. Then you call Remove, or a grace timer removes it for you.'''),
('Rule 3: Every Visual Is a Brush', '''Every fill, track, frame, icon and background is a **Slate Brush**. A brush can be:

* A texture
* A flat color (Draw As: Box or Image with no texture)
* A **material**, for glows, gradients, scrolling patterns or liquid fills

The widgets have no glow or bloom pass of their own. If you want a glowing health ring, give the fill brush a glowing material.'''),
('Angles and Directions', '''All the round widgets use the same convention:

* `0` degrees points right, `90` points down, `-90` (or `270`) points up. This is screen space, where Y goes down.
* **Start Angle** is where the first item or the empty end of a gauge sits. Gauges default to `-90`, so they start at 12 o'clock.
* **Sweep Angle** `360` is a full circle. Less gives you an arc, like a speedometer.
* **Clockwise** flips the direction.'''),
('Indexes vs Handles', '''Most widgets with arrays (Quick Ability Bar slots, Segmented Arc Gauge rings, Data Chart series) take an **index**. Removing an entry shifts every later index down by one, so don't keep an index across a removal.

Widgets where entries appear and vanish all the time (Notification Feed, Floating Combat Text) give you a **handle** instead. A handle never changes, and **Is ... Valid** tells you if it's still around.'''),
('World-Space Widgets Go Full Screen', '''Presenter, World Follower, Floating Combat Text and Analog Cursor work out positions across the whole screen. Put them in a Canvas Panel slot stretched to fill the screen (anchors at full stretch, offsets 0). In a small box, they can only draw inside that box.'''),
('Next', 'Pick a widget from the sidebar, or start with a [Recipe](../recipes/weapon-wheel.md).'),
     ]),
]
