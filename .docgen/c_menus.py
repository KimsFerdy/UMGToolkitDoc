PAGES = [
dict(slug='menus/tab-folder', title='Tab Folder / Accordion', cls=['UUMGGrouperTabFolder'], slot='UUMGGrouperTabFolderSlot',
     tagline='Collapsible sections with clickable headers. One switch picks "one open" or "any open".',
     gifs=[('tab-folder.gif', 'Settings sections: Exclusive Expansion on (opening one closes the other), then off (several open at once)')],
     intro='Each child is a section body, and its Slot gives it a header text and icon. Clicking a header opens or closes it. **Exclusive Expansion** on makes it a tab folder (only one open), off makes it an accordion.',
     good=['Settings categories', 'FAQ and codex pages', 'Collapsible side panels'],
     setup=['Drag **Tab Folder** from the palette.', 'Drop a body widget in for each section (a Vertical Box works well).', 'On each, set **Header Text** and **Header Icon** under Slot.', 'Set **Header Brush** and **Header Expanded Brush**.'],
     tips=['Sections snap open. Animate from **On Section Expanded** / **On Section Collapsed**.', 'Open one from Blueprint with **Set Section Expanded**.', 'Long section? Put a Scroll Box inside it.'],
     see=['layout/accordion-flow']),

dict(slug='menus/modal-stack-manager', title='Modal Stack Manager', cls=['UUMGGrouperModalStackManager'], slot='UUMGGrouperModalStackSlot',
     tagline='Popups on top of popups, with real background blur and only the top one taking input.',
     gifs=[('modal-stack.gif', 'Pause menu > inventory > confirm dialog pushed in turn, each blurring the one behind, then popped back off one by one')],
     intro='**Push Modal** puts a widget on top. Everything under it stays visible, dimmed or blurred, but can\'t be clicked. **Pop Modal** takes the top one off. The blur is a real gaussian blur of whatever\'s behind, 3D scene included.',
     good=['Confirm dialogs over menus', 'Pause > settings > confirm chains', 'Any popup flow'],
     setup=['Drag **Modal Stack Manager** into a full-screen Canvas slot.', 'Create your popup widget and call **Push Modal** with it. Keep the returned slot.', 'On the slot, set **Blur Background** / **Blur Strength** or **Dim Background**, set alignment to Center, then call **Refresh Backdrop**.', 'Call **Pop Modal** to close it.'],
     tips=['**Close On Backdrop Clicked** (on by default) closes the top popup when you click outside it.', 'Set the slot alignment to Center, otherwise the popup fills the screen and there\'s no backdrop to click.', '**Pop Modal Content** closes a specific popup wherever it sits in the stack.', 'Popped widgets are only removed, not destroyed, so you can push the same one again.']),

dict(slug='menus/timeline-scroll-panel', title='Timeline Scroll Panel', cls=['UUMGGrouperTimelineScrollPanel'], slot='UUMGGrouperTimelineSlot',
     tagline='A scrolling timeline where each child sits at its own time value.',
     gifs=[('timeline-scroll.gif', 'Season roadmap timeline with alternating cards above and below the line, scrolling, then Scroll To Widget jumping to one')],
     intro='Each child has a **Time Value**, and the panel places it at that point along a scrolling track. Push markers above or below the line with the Slot Position Offset for a roadmap look.',
     good=['Quest logs and story timelines', 'Season and battle-pass tracks', 'Patch note history'],
     setup=['Drag **Timeline Scroll Panel** from the palette.', 'Set **Orientation** and **Pixels Per Unit**.', 'Drop markers in. On each, set **Time Value** under Slot.', 'Use **Position Offset** to put cards above or below the line.'],
     tips=['**Scroll To Widget** with Animate on glides to a marker.', 'Set Orientation and Show Scroll Bar before the widget is built. Changing them later doesn\'t update yet (see [Known Limitations](../advanced/known-limitations.md)).']),

dict(slug='menus/leaderboard-ladder', title='Leaderboard Ladder', cls=['UUMGGrouperLeaderboardLadder'], slot='UUMGGrouperLeaderboardSlot',
     tagline='A ranked, scrolling list that numbers itself and gives the top ranks medals.',
     gifs=[('leaderboard.gif', 'Leaderboard with gold/silver/bronze badges, local player row highlighted, scrolling down to it')],
     intro='Each child is a row. The ladder adds the rank column for you: a badge image for the top ranks, a number for the rest. Highlight the player\'s own row so it stands out.',
     good=['Leaderboards and scoreboards', 'Race results', 'Ranked lists of anything'],
     setup=['Drag **Leaderboard Ladder** from the palette.', 'Fill **Rank Badge Brushes** (index 0 = 1st place).', 'Add a row widget per entry, like a Player Card or a Horizontal Box.', 'Call **Set Slot Highlighted** on the local player\'s row.'],
     tips=['**Rank Override** on a slot shows ties (two players both "2") without moving rows.', '**Scroll To Widget** jumps to the player\'s row.'],
     see=['inventory/player-card']),

dict(slug='settings/settings-rows', title='Settings Rows',
     cls=['UUMGGrouperRow_Toggle', 'UUMGGrouperRow_BoolButtonList', 'UUMGGrouperRow_BoolDropdown',
          'UUMGGrouperRow_Slider01', 'UUMGGrouperRow_Stepper', 'UUMGGrouperRow_DirectInput',
          'UUMGGrouperRow_SliderStepped', 'UUMGGrouperRow_IntButtonList', 'UUMGGrouperRow_IntDropdown'],
     shared=['UUMGGrouperRowBase', 'UUMGGrouperRowBase_Bool', 'UUMGGrouperRowBase_Float', 'UUMGGrouperRowBase_Int'],
     tagline='Nine ready-made options-menu rows, a label plus a control, all sharing one style.',
     gifs=[('settings-rows.gif', 'Graphics options screen built only from rows: toggling V-Sync, dragging sensitivity, stepping FOV, picking quality from a dropdown'),
           ('settings-rows-restyle.gif', 'Same options screen, Card Background Style switched to Color and Accent Color changed, every row updating')],
     intro='Every option in a settings menu is a label next to a control. These rows are that, done once. Pick the row that fits the setting, set its **Label**, bind **On Value Changed**. They share one card style, so the whole menu matches.',
     good=['Graphics, audio and control settings', 'Game setup and lobby options', 'Debug and cheat menus'],
     sections=[
('Which Row to Use', '''| Value | Row | Looks like |
| --- | --- | --- |
| Bool | **Row Toggle** | A sliding switch |
| Bool | **Row Bool Button List** | Off / On buttons |
| Bool | **Row Bool Dropdown** | A dropdown with two options |
| Float | **Row Slider 01** | A slider with a value readout |
| Float | **Row Stepper** | `-` value `+` |
| Float | **Row Direct Input** | A number field |
| Int | **Row Slider Stepped** | A slider that snaps to whole steps |
| Int | **Row Int Button List** | A row of option buttons |
| Int | **Row Int Dropdown** | A dropdown |

Swapping a setting from one row to another in the same family keeps the same **Value** and **On Value Changed**, so it's a widget swap, not a rewire.'''),
('Set It Up', '''1. Add a Vertical Box (or a Scroll Box) for your menu.
2. Drop a row in for each setting and set its **Label**.
3. Set the range or options (Min, Max, Step, option labels) on the row.
4. Bind **On Value Changed** and apply the setting.
5. When the menu opens, call **Refresh Value** with the current setting. It updates the row without firing On Value Changed, so you don't loop back into your own code.'''),
('Styling', '''Every row shares:

* **Card Background Style**: None (default, see-through), Color (**Card Color**) or Image (**Card Image Brush**).
* **Accent Color** for the control.
* **Label Font** and **Label Color**.
* **Content Horizontal Alignment** / **Content Vertical Alignment** for where the control sits.

Rows also have their own Value, Caption or Option fonts where that text exists.'''),
     ],
     tips=['Switching Content Horizontal Alignment to or from Fill needs a rebuild (compile the Widget Blueprint). Switching between the other options updates live.', 'Built on the [Button](button.md), [Toggle Switch](toggle-switch.md) and [Slider](slider.md) below.'],
     see=['recipes/options-menu', 'settings/toggle-switch', 'settings/slider']),

dict(slug='settings/button', title='Button', cls=['UUMGGrouperButton'],
     tagline='A themed button with four brushes and a built-in hold-to-confirm ring.',
     gifs=[('button.gif', 'Button cycling normal/hover/pressed brushes, then a hold-to-confirm button with the ring filling and firing')],
     intro='Underneath it\'s a real stock button, so hover, press, keyboard and gamepad focus all work as normal. On top you get four separate brushes (not just a tint) and an optional hold-to-confirm ring.',
     good=['Menu buttons in your own art style', '"Hold E to interact" prompts', 'Dangerous actions like Delete Save'],
     setup=['Drag **Button** from the palette.', 'Set **Normal Brush**, **Hovered Brush**, **Pressed Brush** and **Disabled Brush**.', 'Drop a Text or Image inside.', 'Bind **On Clicked**, or tick **Require Hold To Confirm** and bind **On Hold Confirmed**.'],
     tips=['In hold mode, **On Clicked** never fires and letting go early does nothing.', '**On Hold Progress Changed** gives you the fill amount for a sound or rumble.', 'Pick the hold mode in the Designer. Turning it on at runtime won\'t add the ring.']),

dict(slug='settings/toggle-switch', title='Toggle Switch', cls=['UUMGGrouperToggleSwitch'],
     tagline='A sliding iOS-style switch, or a classic checkbox, from one widget.',
     gifs=[('toggle-switch.gif', 'Toggle Switch flipping on and off with the knob sliding (tweened), then Draw Style set to Checkbox')],
     intro='**Draw Style** picks Toggle Switch or Checkbox, same bool underneath. The knob position is its own property, so a tween can slide it smoothly instead of snapping.',
     good=['Settings on/off options', 'Filter toggles', 'Anywhere a checkbox looks too plain'],
     setup=['Drag **Toggle Switch** from the palette.', 'Pick **Draw Style**.', 'Set **Track On Brush**, **Track Off Brush** and **Knob Brush** (or the checkbox brushes).', 'Bind **On Check State Changed**.'],
     tips=['To animate the knob, tween **Set Knob Position Normalized** from 0 to 1 when it changes.', '**Set Checked** and **Toggle Checked** fire the event too, same as a click.']),

dict(slug='settings/slider', title='Slider', cls=['UUMGGrouperSlider'],
     tagline='A themed slider that draws its fill, with steps and ruler ticks.',
     gifs=[('slider.gif', 'Volume slider dragging with the fill following, then Snap To Steps on with tick marks')],
     intro='Stock sliders only draw a handle on a line. This one draws a fill from the start up to the handle, and lets you click anywhere on the track to jump there.',
     good=['Volume and sensitivity sliders', 'Brightness and FOV', 'Crafting or bet amount pickers'],
     setup=['Drag **Slider** from the palette.', 'Set **Min Value**, **Max Value** and **Slider Size**.', 'Set **Track Brush**, **Fill Brush** and **Handle Brush**.', 'Bind **On Value Changed** (fires live while dragging).'],
     tips=['Vertical sliders need a tall Slider Size, it doesn\'t swap on its own.', '**Snap To Steps** + **Step Size** for whole-number steps.', '**Segment Count** draws ruler ticks, they don\'t snap.']),

dict(slug='input/analog-cursor', title='Analog Cursor', cls=['UUMGGrouperAnalogCursor'], slot='UUMGGrouperSlot',
     tagline='A cursor you move from a gamepad stick that clicks real widgets and the 3D world, no mouse needed.',
     gifs=[('analog-cursor.gif', 'Gamepad moving a reticle cursor over a stock mouse-only menu, hovering and clicking buttons, then clicking an object in the 3D world')],
     intro='You give it a position, it sends real mouse events at that spot through the same path a physical mouse uses. Every widget hovers and clicks like normal, even ones built only for the mouse. **Get World Hit Result** traces into the 3D world from the cursor, and works with no mouse plugged in.',
     good=['Gamepad support for mouse-first menus', 'Couch co-op with a cursor per player', 'Console-style cursor navigation'],
     setup=['Drag **Analog Cursor** into a full-screen Canvas slot.', 'Drop an Image inside for the cursor graphic (optional).', 'Every frame, run your stick value through **Apply Radial Deadzone**, then call **Move Cursor By Input** with the result. Set **Speed** to your pixels per second times delta seconds.', 'On your confirm button, call **Press** on pressed and **Release** on released.'],
     tips=['Run one enabled cursor per **User Index**. Two for the same user will fight.', 'The cursor graphic never blocks clicks.', 'Untick **Enabled** to stop events while keeping the graphic moving.', '**Lock To Screen** is on by default, so there is no need to clamp the position yourself. **Screen Edge Padding** stops the cursor short of the edge.', 'Want to place the cursor directly, from touch or a D-pad step? Use **Set Cursor Position** instead.'],
     see=['radial/radial-menu']),

dict(slug='editor/nine-slice-editor', title='Nine-Slice Editor', cls=['UNineSliceData'], index=False,
     tagline='Drag four margin handles over a UI texture and save them as a reusable asset.',
     gifs=[('nine-slice-editor.gif', 'Right-click a UI texture > Create Nine-Slice Data, dragging the four margin handles, then the same frame stretched to three sizes without distortion')],
     intro='Nine-slicing keeps a frame\'s corners sharp when you stretch it. Finding the right margins in the brush settings is fiddly. This editor lets you drag them over a preview and saves them as a **Nine Slice Data** asset.',
     setup=['Set your texture\'s **Texture Group** to **UI**.', 'Right-click it in the Content Browser and pick **Create Nine-Slice Data**.', 'The editor opens. Drag the four handles to where the corners end.', 'Save. Use **Normalized Margin** as the brush\'s Margin (Draw As: Box).'],
     tips=['Reimported the texture at a new size? The asset knows its margins are stale and tells you to redo them.', 'Also under **Window > Nine-Slice Editor**. Double-click a Nine Slice Data asset to open it.', 'Editor only. Nothing from it ends up in your build except the margins you use.']),
]
