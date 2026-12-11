# UMGToolkit

**60+ runtime UMG widgets that stock Unreal doesn't ship. Radial menus, skill trees, drag-drop inventory, minimap, trading chart, settings rows, a gamepad cursor and more.**

![UMGToolkit](docs-assets/hero.gif)

Stock UMG gives you boxes, canvases and one progress bar. Everything else a game UI needs, like a weapon wheel, a talent tree, an inventory you can drag items around in or a minimap, you end up building yourself in Blueprint. Then you build it again in the next project.

UMGToolkit is 60 of those widgets, already built in C++. They sit in the Widget Designer palette next to the stock ones, under **UMG ToolKit**, each named **UMGTK** plus the widget name (UMGTK Radial Menu, UMGTK Button...). You drop them in, give them your own brushes and materials, and drive them from Blueprint.

## What's Inside

| Category | Widgets |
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

The full list with one line per widget is in [All Widgets](reference/all-widgets.md).

## How It Works

* **Native widgets.** Every widget is a real C++ UMG widget, not a Widget Blueprint you have to copy around. Drag it from the palette, set it up in the Details panel.
* **Your art, not ours.** Every visual is a Slate brush, so a texture, a color or a material. Nothing ships with a fixed look you have to fight.
* **Events, not animations.** Widgets don't animate themselves. They change state instantly and fire an event (opened, hovered, unlocked, dismissed), and you play your own Widget Animation or tween on it. That's why they fit any art style.
* **Blueprint first.** 220+ Blueprint functions and 90+ events. You don't need to touch C++, but the source is there if you want to.
* **Ships in your game.** The widgets live in a runtime module with no editor dependencies, so they package into shipping builds. The code is plain engine C++ (Core, Engine, UMG, Slate) with no platform-specific parts.

## Where to Start

New here? Do **[Installation](getting-started/installation.md)**, then **[Quick Start](getting-started/quick-start.md)**. You'll have a working weapon wheel in about 5 minutes.

Then read **[Core Concepts](getting-started/core-concepts.md)**. It's short, and it explains the three rules every widget follows. Most "why isn't this updating" questions are answered there.

Want to build a whole screen? The **Recipes** section walks through a [weapon wheel](recipes/weapon-wheel.md), a [talent tree](recipes/talent-tree.md), an [inventory screen](recipes/inventory-screen.md), an [options menu](recipes/options-menu.md), [enemy nameplates](recipes/enemy-nameplates.md) and a [stock market minigame](recipes/stock-market-minigame.md).

## Supported Engines

Unreal Engine 5.2 to 5.8, compiled and checked on each version for Windows (Win64), and compiled for Linux (game builds, UE 5.4). Developed and tested on Windows with UE 5.4. Mac, Android and iOS use the same platform-neutral code but are not tested yet; this page will say so once they are.

## Support

Found a bug or want a widget? Open an issue on [GitHub](https://github.com/KimsFerdy/UMGToolkitDoc/issues).
