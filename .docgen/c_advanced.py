PAGES = [
dict(slug='recipes/weapon-wheel', title='Weapon Wheel',
     intro='A full weapon wheel: hold a button to open it, slow time, pick with the mouse or stick, show the weapon\'s name in the middle, release to equip.',
     gifs=[('recipe-weapon-wheel.gif', 'Holding Tab: time slows, wheel fades in, stick sweeps across wedges with the center name updating, release equips')],
     sections=[
('What You Need', '[Radial Menu](../radial/radial-menu.md), 8 [Radial Arc Buttons](../radial/radial-arc-button.md), a Text Block for the center label.'),
('Build the Widget', '''1. Make `WBP_WeaponWheel` with a Canvas Panel root.
2. Add a centered **Radial Menu**, Radius `200`, **Dead Zone Radius** `60`, **Wedge Margin Degrees** `3` (set on the menu).
3. Add 8 **Radial Arc Buttons**. Give their Background a dark translucent brush. Inner/Outer Radius `-45` / `45`.
4. Put an Image with the weapon icon in each one.
5. Add a Text Block in the center of the canvas, called `WeaponName`.'''),
('Wire It Up', '''* **On Wedge Hovered**: Get Wedge Widget > Set Render Scale `1.1`. Set `WeaponName` from an array of names using Wedge Index.
* **On Wedge Unhovered**: scale back to `1`.
* **On Wedge Selected**: call your equip function with Wedge Index, then remove the wheel.
* **On Radial Menu Cancelled**: just remove the wheel.'''),
('Open, Slow Time, Close', '''In your Player Controller:

1. On **Tab pressed**: Create Widget, Add to Viewport, **Set Global Time Dilation** `0.2`, show the mouse cursor and set input mode to Game and UI.
2. Every tick while open, if using a gamepad: **Update Selection From Direction** with the right stick, as it comes. For a hidden cursor, see Mouse Steering on the [Radial Menu](../radial/radial-menu.md) page.
3. On **Tab released**: call **Confirm Selection** on the menu, set time dilation back to `1` and hide the cursor.

Confirm Selection fires On Wedge Selected if something is hovered, or On Radial Menu Cancelled if not, so releasing in the middle cancels.'''),
('Make It Feel Good', '* Fade the wheel in with a Widget Animation on open.\n* Play a tick sound in On Wedge Hovered.\n* Give the Background a material with a soft glow for the hovered wedge (swap brushes with **Set Background**).'),
     ]),

dict(slug='recipes/talent-tree', title='Talent Tree',
     intro='A talent tree with points to spend: locked nodes are greyed out, clicking an available node spends a point and opens up its children.',
     gifs=[('recipe-talent-tree.gif', 'Spending points: clicking a node, it lights up, children become available, points counter going down')],
     sections=[
('Build the Tree', '''1. Add a **Tree Panel** with Branch Style Line.
2. Add a node widget for each talent (an Image with a frame works). Set **Node ID** and **Parent ID** on each.
3. On Construct, call **Set Node Locked** on every root's children with Scope **Entire Flow**, Treatment **Locked Look**, so only the roots are open.'''),
('Spending Points', '''Bind **On Node Clicked**:

1. If you have no points, or this node is already learned, stop.
2. Add the Node ID to a "Learned" set and subtract a point.
3. Call **Set Node Locked** (Node ID, false, Scope **Direct Children**, Locked Look) so its children open up.
4. Use **Get Node Widget** to swap the node to a "learned" look.'''),
('Save and Load', 'Save the Learned set. On load, run step 3 for each saved Node ID in tree order.'),
('Need Two Prerequisites?', 'If a talent needs two others, use [Skill Web](../systems/skill-web.md) instead. Same events and lock calls.'),
     ]),

dict(slug='recipes/inventory-screen', title='Inventory Screen',
     intro='An inventory with a paper doll: pick items up into the grid, drag them around, right-click to equip.',
     gifs=[('recipe-inventory.gif', 'Picking up items (they stack), dragging in the grid, right-clicking a helmet to equip it on the paper doll')],
     sections=[
('Layout', 'A Horizontal Box with a **Drag-Drop Inventory Grid** on the left (Columns 6) and an **Equipment Slots Ring** on the right with Head, Chest, Weapon, Boots and two Ring slots (both rings with Slot Type `Ring`).'),
('Picking Up', 'When the player picks something up, call **Add Item** on the grid with its ID, icon, count, max stack, rarity and category. If it returns -1, the bag is full.'),
('Equipping', '''Bind the grid's **On Slot Clicked**. On a right click:

1. Read the slot data and look up the item's slot type (Head, Weapon...) in your own data table.
2. **Find Slot Index By Type** on the ring.
3. **Equip Item** on the ring, then **Clear Slot** on the grid.

Unequipping is the reverse from the ring's **On Slot Clicked**: **Add Item** back into the grid, then **Unequip Item**.'''),
('Filters and Sorting', 'Add buttons that call **Set Category Filter** ("Weapon", "Armor", or empty for all) and **Sort By Rarity Tier**.'),
     ]),

dict(slug='recipes/options-menu', title='Options Menu',
     intro='A graphics options menu built from Settings Rows, wired to the engine\'s Game User Settings.',
     gifs=[('recipe-options-menu.gif', 'Opening the options menu, changing quality and V-Sync, pressing Apply and the scene changing')],
     sections=[
('Rows', '''| Setting | Row |
| --- | --- |
| V-Sync | Row Toggle |
| Overall Quality (Low/Medium/High/Epic) | Row Int Button List |
| Resolution Scale | Row Slider 01 |
| Frame Rate Limit | Row Int Dropdown |
| Mouse Sensitivity | Row Stepper |'''),
('Load Current Values', 'On Construct, get **Game User Settings** and call **Refresh Value** on each row with the current value. Refresh Value doesn\'t fire On Value Changed, so nothing gets applied by accident.'),
('Apply', 'Bind each row\'s **On Value Changed** to the matching Game User Settings setter (Set VSync Enabled, Set Overall Scalability Level...). Add an Apply button that calls **Apply Settings** and **Save Settings**.'),
('Make It Yours', 'Set **Card Background Style** to Color on every row for the dark card look, and pick an **Accent Color** per section.'),
     ]),

dict(slug='recipes/enemy-nameplates', title='Enemy Nameplates',
     intro='A nameplate with a health bar over every enemy, sliding along the screen edge when they\'re off screen and fading out far away.',
     gifs=[('recipe-nameplates.gif', 'Several enemies with nameplates, one walking off screen (plate pinned at the edge), one walking far away (plate fades)')],
     sections=[
('Build the Plate', '1. Make `WBP_Nameplate`: a Canvas Panel root stretched full screen, with a **World Follower** filling it.\n2. Inside the follower, a Vertical Box with the name and a [Layered Resource Bar](../progress/layered-resource-bar.md) (health + shield).\n3. Set **Edge Behavior** to Clamp, **World Space Offset** to `0, 0, 120`.'),
('One Per Enemy', 'In the enemy\'s Begin Play: Create Widget, Add to Viewport, set the follower\'s **World Target Actor** to self. Keep the widget in a variable and remove it when the enemy dies.\n\nWhen the enemy takes damage, call **Set Layer Value** on the bar.'),
('Fade With Distance', 'Set **Distance Threshold** to `3000`. Bind **On Distance Threshold Reached** and play a fade animation in or out.'),
('Lots of Enemies?', 'For dozens on screen, one Widget Component per enemy can be cheaper. World Follower is great for bosses, objectives and a handful of targets.'),
     ]),

dict(slug='recipes/stock-market-minigame', title='Stock Market Minigame',
     intro='A trading minigame: a live market, a Buy and Sell button, a balance, and random crashes.',
     gifs=[('recipe-stock-market.gif', 'Buying, price climbing, take profit hit and balance going up; then a crash triggering a stop loss')],
     sections=[
('Setup', '1. Stretch a **Trading Chart** across most of the screen.\n2. On Construct: **Set Trend Sideways**, **Set Liquidity** `1`, **Start Simulation** (`0.25`).\n3. Add Buy and Sell buttons and a balance text.'),
('Trading', '* **Buy**: **Open Trade** (Buy, 100, take profit at price x 1.02, stop loss at price x 0.98). Get the current price with **Get Latest Close**.\n* **Sell**: same with Sell and the levels flipped.\n* Bind **On Trade Closed** and add the closed trade\'s realized P/L to your balance.'),
('Events', 'On a random timer, call **Trigger Crash** or **Trigger Boom**, or switch the trend. Bind **On Market Shock** to shake the camera.'),
('Smoother Prices', 'Stop the simulation and drive prices yourself: each tick, tween a float to the next price and call **Update Latest Price** from the tween\'s update, then **Push Tick** at the end. The candles move smoothly between ticks.'),
     ]),

dict(slug='reference/all-widgets', title='All Widgets'),

dict(slug='reference/widget-helpers', title='Widget Helpers', cls=['UUMGGrouperWidgetHelpers'], index=False,
     intro='Blueprint functions that work on a widget inside any UMGToolkit panel, without knowing which slot type it\'s in. Search for them in any Blueprint graph.',
     tips=['They return false (or empty) for widgets inside stock UMG panels.', '**Reparent Widget** moves a widget to another panel in one call.']),

dict(slug='reference/conventions', title='Conventions Cheat Sheet',
     sections=[
('Runtime Changes', '| You want to... | Do this |\n| --- | --- |\n| Change a value on a bar or gauge | Call its **Set...** function |\n| Change a panel\'s shape (Radius, Columns) | Set it, then **Refresh Layout** |\n| Add or remove array entries (rings, entries, slots) | Use **Add...** / **Remove...** / **Set...**, never a raw array node |\n| Follow a world target | Plain Set works, it\'s read every frame |'),
('Angles', '| Value | Points |\n| --- | --- |\n| `0` | Right |\n| `90` | Down |\n| `180` | Left |\n| `-90` / `270` | Up |\n\nSweep `360` = full circle. Gauges start at `-90` (12 o\'clock).'),
('Events vs Animation', 'Widgets snap. Look for **On ... Added / Dismissed / Removed**, **On ... Expanded / Collapsed**, **On ... Hovered / Unhovered** and play your own animation there.'),
('Indexes and Handles', 'Arrays use indexes, which shift when you remove something. Notification Feed and Floating Combat Text use handles, which never change. Check them with **Is ... Valid**.'),
('Palette', 'Everything is under **UMG ToolKit** in the Widget Designer palette. Class names in C++ start with `UUMGGrouper`.'),
     ]),

dict(slug='advanced/known-limitations', title='Known Limitations',
     intro='Things that don\'t work yet, or work in a way you might not expect. Each one has a workaround.',
     sections=[
('Layout and Trees', '''* **Tree Panel** has no zoom or pan. Wrap it in a Scroll Box (or your own zoom widget) for big trees.
* **Tree Panel** always grows top to bottom. No left-to-right mode yet.
* No drag-to-reparent in the **Designer**. Set Parent ID by hand there. At runtime, drag and drop works through On Node Dropped.
* **Slot Horizontal/Vertical Alignment** on UMGToolkit panels doesn't do anything yet. Use Position Offset.'''),
('Radial Menus', '''* **Radial Menu** owns all input over the disc, so a Button inside a wedge won't get its own click. Use On Wedge Selected.
* **Radial Menu** draws no hover highlight. Do it in On Wedge Hovered.
* **Multi-Ring Radial Menu**: a stick direction can't say which ring you mean, so stick and mouse steering use **Active Ring Index**. Switch it from your own input.'''),
('Rendering', '''* **Inventory Grid** and **Crosshair Modifiers** don't fade with a parent's Render Opacity. Fade their own Render Opacity, or their brushes' tint, instead.
* **Timeline Scroll Panel**: changing Orientation or Show Scroll Bar after the widget is built doesn't update. Set them in the Designer.'''),
('Other', '''* **Button**: turning Require Hold To Confirm on at runtime won't add the ring. Pick the mode in the Designer.
* **Presenter** and **World Follower** haven't been tested at unusual DPI / UI scale settings. Report anything off.
* No demo content is bundled. The [Recipes](../recipes/weapon-wheel.md) walk through full setups.'''),
     ]),

dict(slug='advanced/troubleshooting', title='Troubleshooting',
     sections=[
('I changed a value and nothing happened', 'You used a plain Set node at runtime. Use the widget\'s **Set...** function, or **Refresh Layout** for panels. See [Core Concepts](../getting-started/core-concepts.md).'),
('My widget is invisible', '''* Check the brushes. A brush with no texture and Draw As **None** draws nothing.
* Check the size. Many widgets have their own size property (Bar Size, Slot Size, Radius), and a 0 there draws nothing.
* Progress bars at Percent 0 only show the track. Is the track brush set?'''),
('Presenter / World Follower is in the wrong place', 'Stretch it over the full screen. In a small slot it can only draw inside that slot. Also check that a Player Controller exists (it projects through the owning player).'),
('Radial Menu: stick picks the opposite wedge', 'Check **Input Y Points Up** on the menu. Leave it on and pass the raw stick value; if your Blueprint already flips Y, remove that flip. Tick **Show Wedge Debug** and compare the blue line with your thumb.'),
('A Reward Ladder rung never unlocks', 'The Node ID in the data asset doesn\'t match the Tree Panel\'s. Check the Output Log for "is not claimed by any slot".'),
('Events fire twice', 'You bound the event in both the Designer and Event Construct, or bound it in Construct of a widget that gets constructed again. Bind once.'),
('Combat text or nameplates jitter', 'Make sure the widget isn\'t inside a box that resizes. Put it in a full-screen Canvas slot.'),
('Still stuck?', 'Open an issue on [GitHub](https://github.com/KimsFerdy/UMGToolkitDoc/issues) with your engine version and a screenshot of the widget\'s Details panel.'),
     ]),

dict(slug='advanced/faq', title='FAQ',
     sections=[
('Do I need C++?', 'No. Everything is set up in the Widget Designer and driven from Blueprint.'),
('Does it work on mobile?', 'The widgets are plain engine C++ with no editor or platform-specific code, and radial menus, drag and drop and sliders take touch input. An Android test build is coming right after launch; this answer will be updated with the result.'),
('Does it work with a gamepad?', 'Radial Menu takes a stick direction directly. For everything else, [Analog Cursor](../input/analog-cursor.md) gives the controller a real cursor. Button, Toggle Switch and the Settings Rows also take normal UMG focus navigation.'),
('Can I make it match my art style?', 'Yes. Every visual is a brush, so a texture, a color or a material. Nothing has a look baked in.'),
('Why don\'t the widgets animate?', 'So they fit any game. Each one fires events when its state changes, and you play your own animation. See [Core Concepts](../getting-started/core-concepts.md).'),
('Do I need the plugin in my shipped game?', 'Yes, the runtime module ships with your game since the widgets live there. The editor module (Nine-Slice Editor) doesn\'t.'),
('Can I use these inside my own Widget Blueprints?', 'Yes, that\'s the normal way. Drop them into any Widget Blueprint like stock widgets.'),
('Is there demo content?', 'Not bundled yet. The [Recipes](../recipes/weapon-wheel.md) section walks through full screens.'),
('Standard vs Professional license?', 'Same plugin, same features. The tier only changes the seat count.'),
     ]),

dict(slug='advanced/changelog', title='Changelog',
     sections=[('1.1', '''* First release: 60 runtime widgets and the Nine-Slice Editor.
* Unreal Engine 5.2 and up.''')]),
]
