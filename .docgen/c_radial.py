PAGES = [
dict(slug='radial/radial-menu', title='Radial Menu', cls=['UUMGGrouperRadialMenu'], slot='UUMGGrouperSlot',
     tagline='A pie-slice selection wheel. Hover or click anywhere in a slice to pick it. Mouse, touch and gamepad.',
     gifs=[('radial-menu.gif', 'Weapon wheel with 8 Radial Arc Buttons, mouse sweeping around (hovered wedge scales up), then a gamepad stick doing the same')],
     intro='Radial Menu is a [Circular Panel](../layout/circular-panel.md) that turns the whole disc into one control. The pie is split into one slice per child, and pointing anywhere in a slice hovers it, not just over the icon. It fires events and leaves the look to you.',
     good=['Weapon and item wheels', 'Emote and ping wheels', 'Build menus and dialogue wheels'],
     setup=['Drag **Radial Menu** from the palette and center it.', 'Set **Radius**, **Start Angle** and **Sweep Angle** like a Circular Panel.', 'Add children: [Radial Arc Button](radial-arc-button.md) for drawn slices, [Radial Button](radial-button.md) for your own wedge art, or plain Images.', 'Bind **On Wedge Hovered** / **On Wedge Unhovered** for your highlight and **On Wedge Selected** for the pick.'],
     sections=[('Which Wedge Is Which', '''Wedges are the menu's children in Hierarchy order. **#0** sits at **Start Angle** (0 = right, 90 = down) and the rest follow clockwise, or counter-clockwise with **Clockwise** off. Each wedge owns the slice centered on it, and that slice is exactly what the mouse and stick test against.

Tick **Show Wedge Debug** to see it: every wedge's number and angle range, the slice edges, and a green arrow showing where #0 starts and which way the count goes. In Play it also shows the hovered wedge in yellow and the stick direction as a blue line. Turn it off before you ship.'''),
               ('Choosing How Selection Works', '''**Selection Mode** decides how many wedges stay selected:

* **Single**: one at a time. Selecting another fires **On Wedge Deselected** for the old one.
* **Multi**: any number. Confirming a selected wedge again unselects it.

**Select Trigger** decides what turns a hover into a selection:

| Trigger | How it plays | Typical game |
| --- | --- | --- |
| **On Hover** | Hovering selects right away | Fast wheels: flick and close |
| **On Confirm** | Hover, then click or call **Confirm Selection** | Pick, confirm, close |
| **On Stick Release** | Flick the stick at a wedge, let go | Open, flick, release |

**On Wedge Selected** fires for every pick, so close the wheel from there. **On Selection Changed** fires once per change, handy for restyling every wedge from **Get Selected Wedges**. In Multi mode with On Hover, sweeping the stick selects every wedge it crosses.'''),
               ('Gamepad', '''Every frame the wheel is open, call **Update Selection From Direction** with the stick's raw value. Leave **Input Y Points Up** on and pushing up picks the top wedge, no flipping needed. When the player confirms, call **Confirm Selection**. It shares the hover state with the mouse, so the same events fire.

For "hold a button, flick, release the button" wheels, tick **Keep Hover On Stick Center**. Otherwise the hover clears as the thumb leaves the stick, just before you confirm.'''),
               ('Mouse Steering (GTA-style)', '''The cursor stays hidden and the mouse only steers a direction:

1. Turn off **Use Cursor Pointer**.
2. On the open key pressed: show the wheel and call **Reset Direction Input**.
3. Every frame: pass the mouse delta (Enhanced Input **Mouse XY 2D-Axis**) to **Update Selection From Mouse Delta**.
4. On the open key released: call **Confirm Selection**.

**Mouse Delta Sensitivity** sets how short a flick reaches a wedge.'''),
               ('Cancel', 'Set **Dead Zone Radius** to make the middle of the wheel a "cancel" area. Releasing there, or confirming with nothing hovered, fires **On Radial Menu Cancelled**.'),
               ('Reordering Wedges', 'Players can drag one wedge onto another. **On Wedge Dropped** gives you both indexes, and you swap the content yourself (for example with Set Content on the two buttons).')],
     tips=['The wheel draws no highlight. Use **Get Wedge Widget** with the event\'s index and scale, tint or animate it.', 'Wedge content is display only, so a Button inside a wedge won\'t get its own clicks. Use the wheel\'s events.', 'Index 0 is the first child in the Hierarchy and indexes go around in order. **Show Wedge Debug** shows the numbers.', 'Call **Clear Selection** when the wheel opens if each opening should start with nothing selected.'],
     see=['radial/multi-ring-radial-menu', 'radial/radial-arc-button', 'recipes/weapon-wheel']),

dict(slug='radial/multi-ring-radial-menu', title='Multi-Ring Radial Menu', cls=['UUMGGrouperMultiRingRadialMenu'],
     tagline='Several rings in one wheel, for example categories outside and items inside.',
     gifs=[('multi-ring-menu.gif', 'Two-ring wheel: hovering the outer category ring, then the inner item ring, then dragging an item from the inner ring to the outer one')],
     intro='Each ring is a normal [Circular Panel](../layout/circular-panel.md) you drop inside this widget, each with its own Radius. The Multi-Ring menu sits on top and works out which ring and which slice you\'re pointing at. Every event gives you a **Ring Index** and a **Wedge Index**.',
     good=['Two-level crafting menus', 'Category > item wheels', 'Nested dialogue wheels'],
     setup=['Drag **Multi-Ring Radial Menu** from the palette and center it.', 'Add one **Circular Panel** per ring, each with a different **Radius**.', 'Add wedges into each ring, like a normal Radial Menu.', 'Bind **On Wedge Selected** and read Ring Index and Wedge Index.'],
     tips=['The border between two rings is halfway between their radii, worked out for you.', 'Give every ring its own Radius. Two rings at the same Radius can\'t both be reached.', 'The stick and mouse steering act on **Active Ring Index**. Switch it from your own input (for example a shoulder button). The cursor always picks the ring under it.', 'Selection works like the [Radial Menu](radial-menu.md): **Selection Mode**, **Select Trigger** and the same functions, with each pick stored as a Ring Index + Wedge Index pair.', 'Dragging from one ring onto another works. **On Wedge Dropped** gives the source and target ring.'],
     see=['radial/radial-menu']),

dict(slug='radial/radial-button', title='Radial Button', cls=['UUMGGrouperRadialButton'], slot='UUMGGrouperSlot',
     tagline='A wedge whose background turns to face outward while its icons stay upright.',
     gifs=[('radial-button.gif', 'Six Radial Buttons in a Circular Panel, each wedge background rotated outward, icons upright; hovering one')],
     intro='Use Radial Button when you already have wedge art. Draw your background pointing right (0 degrees) and the panel rotates each copy to face outward. Children stay upright and centered on the button.',
     good=['Wheels with hand-drawn wedge art', 'Cheap wedges on mobile (one rotated image, no custom geometry)'],
     setup=['Add **Radial Button** into a Circular Panel or Radial Menu.', 'Set **Background** to your wedge art, drawn pointing right.', 'Drop icons or text inside it.'],
     tips=['Works on its own too. Its own **On Clicked**, **On Hovered** and drag events fire wherever it is.', 'At runtime use **Set Background**. A plain Set won\'t update the image.', 'No wedge art? [Radial Arc Button](radial-arc-button.md) draws the curved slice for you.'],
     see=['radial/radial-arc-button', 'radial/radial-menu']),

dict(slug='radial/radial-arc-button', title='Radial Arc Button', cls=['UUMGGrouperRadialArcButton'], slot='UUMGGrouperSlot',
     tagline='Bends any flat brush into a real curved slice of the ring.',
     gifs=[('radial-arc-button.gif', 'Ring of Radial Arc Buttons, changing Wedge Margin Degrees from 0 to 5, then Inner/Outer Radius to make the band thicker')],
     intro='Radial Arc Button draws its own curved band, so you don\'t need pre-bent art. Inside a ring, it works out its own slice to match its neighbors, and Inner and Outer Radius become offsets from the ring\'s Radius. The same values look right on any ring size.',
     good=['Wheels without custom wedge art', 'Material-driven slices (glow, gradient, scrolling patterns)', 'Rings that change size at runtime'],
     setup=['Add **Radial Arc Button** into a Circular Panel or Radial Menu.', 'Set **Background** to a texture or material.', 'Set **Inner Radius** and **Outer Radius**. Inside a ring they\'re offsets, so `-20` / `20` is a 40 px band on the ring line.', 'For gaps between slices, set **Wedge Margin Degrees** on the parent panel.'],
     tips=['Icons inside sit in the middle of the band, not the middle of the circle.', '**Arc Resolution** sets how smooth the curve is. 12 is plenty for most wheels.', 'Set the Background brush **Draw As** to **Box** for a bent 9-slice: the corners keep their real pixel size and only the middle stretches along the arc. Margins set in the [Nine-Slice Editor](../editor/nine-slice-editor.md) carry over. **Border** does the same with a hollow middle.', 'The texture top faces outward. Tick **Texture Top Faces Center** to flip it.', 'On its own (outside a ring), Inner and Outer Radius are plain pixel distances.', 'Inside a Circular Panel or Radial Menu, **Arc Start Angle** and **Arc End Angle** are greyed out: the panel sets them from the wedge slice.'],
     see=['radial/radial-button', 'radial/radial-menu']),
]
