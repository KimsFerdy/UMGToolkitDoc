SET_TIP = 'At runtime use **Set Percent**, not a plain Set. See [Core Concepts](../getting-started/core-concepts.md).'

PAGES = [
dict(slug='progress/radial-progress-bar', title='Radial Progress Bar', cls=['UUMGGrouperRadialProgressBar'],
     tagline='A ring or arc gauge with an optional split into pips.',
     gifs=[('radial-progress.gif', 'Three Radial Progress Bars: a smooth full ring, a 5-pip stamina wheel, and a 240-degree speedometer arc, all filling up')],
     intro='A track band plus a fill band, both brushes, so either can be a material. Set **Segment Count** above 1 and the fill splits into pips, with the current pip filling smoothly.',
     good=['Health, stamina and cooldown rings', 'Speedometers (use a partial Sweep Angle)', 'Chemistry or rating meters'],
     setup=['Drag **Radial Progress Bar** from the palette.', 'Set **Track Brush** and **Fill Brush**.', 'Set **Inner Radius** and **Outer Radius** for the band thickness.', 'Set **Sweep Angle** (`360` for a ring) and **Start Angle** (`-90` starts at the top).', 'Drive it with **Set Percent** (0 to 1).'],
     tips=['**On Segment Reached** fires each time a pip fills. Play a tick sound on it.', 'Need several rings stacked? [Segmented Arc Gauge](segmented-arc-gauge.md) does the radius math for you.', SET_TIP, 'Swap colors at runtime (say red at low health) with **Set Fill Brush**.'],
     see=['progress/segmented-arc-gauge', 'progress/hexagonal-progress-ring']),

dict(slug='progress/segmented-arc-gauge', title='Segmented Arc Gauge', cls=['UUMGGrouperSegmentedArcGauge'],
     tagline='Health, shield and stamina as rings in one dial, stacked for you.',
     gifs=[('segmented-arc-gauge.gif', 'Three concentric rings (health, shield, stamina) draining at different rates, then a ring added at runtime and the rest restacking')],
     intro='You list rings with a thickness each, and the gauge stacks them outward from **Innermost Radius** with a **Ring Gap** between them. Add or remove one and the rest restack. Each ring has its own percent, pips and brushes.',
     good=['Boss and player HUD dials', 'Mech or vehicle status rings', 'Any "several values in one circle" display'],
     setup=['Drag **Segmented Arc Gauge** from the palette.', 'Add entries to **Rings**, innermost first. Set each one\'s **Thickness** and brushes.', 'Set **Innermost Radius** and **Ring Gap**.', 'At runtime call **Set Ring Percent** (Ring Index, Percent).'],
     tips=['Always change rings with **Add Ring** / **Remove Ring** / **Set Rings** at runtime, never with a raw array node. The widget needs to refresh its brushes.', '**On Ring Segment Reached** gives you the ring and the pip that just filled.'],
     see=['progress/radial-progress-bar']),

dict(slug='progress/hexagonal-progress-ring', title='Hexagonal Progress Ring', cls=['UUMGGrouperHexagonalProgressRing'],
     tagline='A cooldown ring in the shape of a hexagon.',
     gifs=[('hex-progress-ring.gif', 'Hex ability icon with a Hexagonal Progress Ring filling around it, then Segment Count 6 so each edge is a pip')],
     intro='Radial Progress Bar, but with straight edges. Same track, fill and pip system. **Start Angle** also sets where the corners are, so `-90` gives a pointy-top hex.',
     good=['Hex-framed ability icons', 'UIs built around a hex theme', 'Pairing with [Hexagonal Panel](../layout/hexagonal-panel.md)'],
     setup=['Drag **Hexagonal Progress Ring** from the palette.', 'Set **Track Brush** and **Fill Brush**.', 'Set **Inner Radius** and **Outer Radius** (center to corner).', 'Drive it with **Set Percent**.'],
     tips=['**Segment Count** `6` gives one pip per edge.', SET_TIP],
     see=['progress/radial-progress-bar', 'layout/hexagonal-panel']),

dict(slug='progress/striped-progress-bar', title='Striped Progress Bar', cls=['UUMGGrouperStripedProgressBar'],
     tagline='A bar made of slanted stripes that can taper from thin to thick.',
     gifs=[('striped-progress-bar.gif', 'Striped bar filling up, then Skew Angle changed and Ending Thickness raised so it tapers into a wedge')],
     intro='Each segment is a slanted parallelogram, and the whole bar can get thicker from one end to the other. It\'s the angled boost-meter look from racing games, made from your own brushes.',
     good=['Nitro and boost meters', 'Stylized XP bars', 'Charge-up bars'],
     setup=['Drag **Striped Progress Bar** from the palette.', 'Set **Bar Length**, **Starting Thickness** and **Ending Thickness**.', 'Set **Segment Count**, **Segment Gap Pixels** and **Skew Angle**.', 'Drive it with **Set Percent**.'],
     tips=['Same thickness at both ends gives a straight bar.', '**Show Threshold Markers** draws a thin line between stripes.', SET_TIP]),

dict(slug='progress/zigzag-progress-bar', title='Zigzag Progress Bar', cls=['UUMGGrouperZigzagProgressBar'],
     tagline='A bar that follows a zigzag path, with a hook to make it tremble.',
     gifs=[('zigzag-progress-bar.gif', 'Zigzag bar in Geometry style filling up, then shaking on a "hit" by calling Set Point Offset from a timeline, then resetting')],
     intro='The bar follows a path of points that go up and down. **Set Point Offset** moves one point, so you can shake the bar when something takes damage. **Reset Point Offsets To Default** puts it back.',
     good=['Heart monitor and lie-detector bars', '"System failing" glitch bars', 'Hit reactions on a health bar'],
     setup=['Drag **Zigzag Progress Bar** from the palette.', 'Pick **Draw Style**: Line (a thin stroke) or Geometry (a filled ribbon that can use a material).', 'Set **Point Count** and **Zigzag Amplitude**.', 'Drive it with **Set Percent**.'],
     sections=[('Making It Tremble', 'On a hit, run a short Timeline and call **Set Point Offset** on a few points with random values each tick. When it ends, call **Reset Point Offsets To Default**. The bar only gives you the control, the timing is yours.')],
     tips=['Changing Point Count or Zigzag Amplitude resets the points. Start the tremble again after.', 'In Line style only the brushes\' tint color is used.', SET_TIP]),

dict(slug='progress/curved-bar', title='Curved Bar', cls=['UUMGGrouperCurvedBar'],
     tagline='A health or stamina bar bent along an arc, with a damage trail.',
     gifs=[('curved-bar.gif', 'Two curved bars hugging a crosshair: health takes a big hit, the trail holds and drains, stamina refills on the other side')],
     intro='A bar that bends around a point, like the health and stamina arcs next to the crosshair in third-person shooters. Track, fill, trail and frame are brushes bent with the same 9-slice rules as [Radial Arc Button](../radial/radial-arc-button.md), so a Box brush keeps its end caps and frame corners crisp at any length. When the value drops, a trail holds for a moment and drains down to it, so big hits read at a glance.',
     good=['Health and stamina next to the crosshair', 'Ammo and heat arcs on weapons', 'Boss bars that frame the screen'],
     setup=['Drag **Curved Bar** from the palette.', 'Set **Radius**, **Thickness**, **Start Angle** and **Sweep Angle**. Start Angle is the empty end.', 'Set **Track Brush**, **Fill Brush** and **Trail Brush**. Box brushes keep their caps.', 'At runtime call **Set Percent**. Pass **Instant** to skip the trail, e.g. on respawn.'],
     tips=['Two bars with mirrored angles (e.g. Start 120 clockwise and Start 60 counter-clockwise) make a pair around the crosshair.', '**Trail Delay** and **Trail Speed** set how long the trail holds and how fast it drains.', '**Frame Brush** draws on top of everything for a border.', 'Textures face outward. Tick **Texture Top Faces Center** to flip them.'],
     see=['progress/radial-progress-bar', 'radial/radial-arc-button']),

dict(slug='progress/stacked-bar', title='Stacked Bar', cls=['UUMGGrouperStackedBar'],
     tagline='Several full health bars stacked behind each other, drained one at a time.',
     gifs=[('stacked-bar.gif', 'Boss bar with 3 stacked phases, taking damage until the front bar empties and the next slides into play')],
     intro='The boss-with-three-health-bars look. You give it the real total value, and it drains bar 0, then bar 1, and so on. The bars still waiting peek out behind the active one.',
     good=['Multi-phase boss health', 'Shield layers', 'Combo or overdrive stacks'],
     setup=['Drag **Stacked Bar** from the palette.', 'Set **Bar Count** and **Max Value Per Bar**.', 'Set **Fill Brush** and **Track Brush** for the active bar and **Stack Brush** for the waiting ones.', 'Call **Set Current Value** with the real total (say 2500 HP).'],
     tips=['**On Bar Depleted** fires once for each bar that empties. Trigger the boss phase change there.', '**Stack Offset Per Bar** and **Max Visible Stack Depth** control the peek.'],
     see=['progress/layered-resource-bar']),

dict(slug='progress/layered-resource-bar', title='Layered Resource Bar', cls=['UUMGGrouperLayeredResourceBar'],
     tagline='Health and shield overlaid in the same bar.',
     gifs=[('layered-resource-bar.gif', 'Health bar with a translucent shield layer on top, shield draining first, then a buff pushing health past max and the overflow strip lighting up')],
     intro='Layers draw on top of each other in the same strip, first layer at the bottom. Give later layers a see-through brush so the ones below show. If a value goes over its max, an overflow strip lights up at the end.',
     good=['Shield-over-health bars', 'Armor plus HP', 'Buffed stats that go past 100%'],
     setup=['Drag **Layered Resource Bar** from the palette.', 'Add **Layers** (Health first, then Shield). Set each one\'s brush, value and max.', 'Call **Set Layer Value** at runtime.'],
     tips=['**On Layer Depleted** fires when a layer reaches 0.', '**Segment Count** draws tick lines across the bar, like "every 10 HP".'],
     see=['progress/stacked-bar']),

dict(slug='progress/dominance-radial', title='Dominance Radial', cls=['UUMGGrouperDominanceRadial'],
     tagline='A donut where every slice is a share of the total, so growing one shrinks the rest.',
     gifs=[('dominance-radial.gif', 'Three-faction territory ring, one faction\'s value raised and its slice grows while the others shrink, leader-change flash')],
     intro='Each entry\'s slice is its value divided by the sum of all values. Raise one faction\'s influence and its slice grows while everyone else\'s shrinks, live. **On Dominant Entry Changed** fires when the leader flips.',
     good=['Territory and map control', 'Vote and market share', 'Team score splits'],
     setup=['Drag **Dominance Radial** from the palette.', 'Add **Entries**, each with a brush and a starting value.', 'At runtime call **Set Entry Dominance**.'],
     tips=['Change entries with **Add Entry** / **Remove Entry** / **Set Entries** at runtime, not a raw array node.', 'All values 0 splits the ring equally.', 'Inner Radius `0` makes it a pie instead of a donut.'],
     see=['progress/dominance-bar']),

dict(slug='progress/dominance-bar', title='Dominance Bar', cls=['UUMGGrouperDominanceBar'],
     tagline='Same share math as Dominance Radial, as a straight tug-of-war bar.',
     gifs=[('dominance-bar.gif', 'Two-team tug-of-war bar, the split moving back and forth as each side\'s value changes')],
     intro='One bar split into segments, each sized by its share of the total. Two entries make a tug-of-war capture bar. More make a stacked share bar.',
     good=['Capture-point tug of war', 'Team score splits', 'Share bars in strategy UIs'],
     setup=['Drag **Dominance Bar** from the palette.', 'Add **Entries** with a brush and value each.', 'Call **Set Entry Dominance** at runtime.'],
     tips=['Vertical fills from the bottom, entry 0 at the bottom.'],
     see=['progress/dominance-radial']),

dict(slug='progress/quick-ability-bar', title='Quick Ability Bar', cls=['UUMGGrouperAbilityBar'],
     tagline='A hotbar that holds your own buttons and adds keybinds, cooldowns, charges and frames on top.',
     gifs=[('quick-ability-bar.gif', 'Ten-slot hotbar with framed slots: two abilities used, cooldown wipes with seconds counting down, a ready flash, then Layout Style switched to Grid and Radial')],
     intro='Drop your own widgets in (Buttons, your ability widgets, anything with hover effects or VFX) and the bar lays them out in slots. You keep full control of how each ability looks. The bar draws the hotbar parts every game needs on top: keybinds, a clock-wipe cooldown with a timer, charges, slot numbers and a ready flash, plus the bar background, slot frames and empty-slot art behind.',
     good=['Action RPG hotbars', 'MMO action bars', 'Radial quick-slots for controllers', 'Item belts'],
     setup=['Drag **Quick Ability Bar** from the palette.', 'Drop a widget in per ability (a Button with the icon as its style works well). Children fill slots in order; use a Spacer to leave a slot empty.', 'Set **Slot Count**, **Slot Size**, **Slot Spacing** and **Layout Style**.', 'Under **Slot Info**, give each slot its **Keybind** (or a **Keybind Icon**) and **Max Charges**.', 'Under **Art**, set **Bar Background**, **Slot Frame** and **Empty Slot Brush**. Box (9-slice) brushes stretch cleanly.', 'When an ability is used, call **Start Cooldown** (slot, seconds). The wipe, the timer and **On Cooldown Complete** take care of themselves.'],
     sections=[
('What Draws Where', """| Layer | What | Set in |
| --- | --- | --- |
| Behind | Bar Background, Slot Frame, Empty Slot Brush | Art |
| Middle | Your widgets | The children |
| In front | Slot Frame Front, cooldown wipe and timer, ready flash, charges, keybind, slot numbers | Art, Cooldown, Keybind, Charges, Slot Numbers |

Every front part is optional, and keybind, charges and slot numbers each get a **Corner** and an **Offset**."""),
('Cooldowns', """* **Start Cooldown** (slot, seconds) runs on game time, so pausing the game pauses it. The seconds show in the middle (**Show Cooldown Text**), with one decimal below **Decimals Below Seconds**.
* **Set Slot Cooldown Percent** drives the wipe by hand if your own ability system owns the timer.
* **Disable Slot On Cooldown** disables the slot widget so it can't be clicked until it's ready.
* **Ready Flash Brush** fades out over the slot when the cooldown ends. **Flash Slot** plays it any time, e.g. when a charge comes back."""),
     ],
     tips=['Children are sized to **Slot Size**; their own Slot Size is ignored.', '**Cooldown Percent** in Slot Info previews the wipe right in the Designer.', '**Show Slot Numbers** draws 1-9, 0 on the slots, only on empty ones by default.', 'Old 1.0 bars still load as **Quick Ability Bar (Legacy)**. New bars should use this one.'],
     see=['progress/radial-progress-bar']),
]
