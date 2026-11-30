FULL = 'Stretch this widget over the whole screen (Canvas slot anchors at full stretch). It works out positions across the whole viewport.'

PAGES = [
dict(slug='hud/minimap-radar', title='Minimap Radar', cls=['UUMGGrouperMinimapRadar'],
     tagline='A round minimap with blips that follow real actors, north-up or rotating with the player.',
     gifs=[('minimap-radar.gif', 'Minimap in a level: enemies moving as blips, one going out of range and pinning to the rim, then Rotate With Forward toggled on')],
     intro='Each blip follows an actor (or sits at a fixed world spot). The map is centered on **Center Actor** and covers **World Range** units. Blips out of range can pin to the rim or vanish.',
     good=['Shooter and RPG minimaps', 'Objective and enemy tracking', 'Sonar-style displays'],
     setup=['Drag **Minimap Radar** from the palette.', 'Set **Center Actor** to the player pawn (from Blueprint).', 'Set **World Range** and **Minimap Pixel Radius**.', 'Set **Background Brush** (use a round-masked material for the circle look).', 'Call **Add Blip** for each actor you want to show.'],
     tips=['**Rotate With Forward** turns the map so the player always faces up.', 'Untick a blip\'s **Clamp To Edge** to hide it when out of range.', '**Center Icon Brush** draws the player arrow in the middle.'],
     see=['hud/world-follower']),

dict(slug='hud/world-follower', title='World Follower', cls=['UUMGGrouperWorldFollower'], slot='UUMGGrouperSlot',
     tagline='Pins any widget to a world position or actor, and decides what happens at the screen edge.',
     gifs=[('world-follower.gif', 'Nameplate over an enemy following it, enemy walks off screen and the nameplate slides along the edge (Clamp), then Fade and Disappear compared')],
     intro='Put one widget inside (a nameplate, a health bar, a waypoint) and it rides the target\'s spot on screen. When the target leaves the screen, **Edge Behavior** decides: Clamp slides it along the edge, Fade fades it out, Disappear hides it.',
     good=['Enemy nameplates and health bars', 'Off-screen objective arrows', 'Interaction prompts over objects'],
     setup=['Drag **World Follower** into a full-screen Canvas slot.', 'Drop your nameplate widget inside it.', 'Set **World Target Actor** (or **World Target Location**) from Blueprint.', 'Set **World Space Offset**, for example `0, 0, 120` to float above the head.', 'Pick **Edge Behavior**.'],
     tips=[FULL, 'The child\'s Slot **Position Offset** works as an extra screen-space nudge.', '**On Screen Edge Reached** / **Exited** fire whatever the Edge Behavior is. Use them for a sound or flash.', '**Distance Threshold** fires **On Distance Threshold Reached** when the camera crosses that distance, handy to fade nameplates far away.'],
     see=['hud/presenter', 'recipes/enemy-nameplates']),

dict(slug='hud/presenter', title='Presenter', cls=['UUMGGrouperPresenter'], slot='UUMGGrouperSlot',
     tagline='A callout panel with a line drawn to a real object in the 3D scene.',
     gifs=[('presenter.gif', 'Car in a showroom, three callout panels each with a line to the wheel, engine and door; camera orbits and the lines stay attached')],
     intro='You place the panel. The line runs from the panel to wherever the target is on screen, every frame, even as the camera moves. Think of a car configurator pointing at the actual wheel.',
     good=['Product and car configurators', 'Tutorial callouts pointing at things', 'Architecture walkthroughs'],
     setup=['Drag **Presenter** into a full-screen Canvas slot.', 'Drop your callout panel inside. Place it with the Slot **Position Offset**.', 'Set **World Target Actor** or **World Target Location**.', 'Set **Line Start Anchor Normalized** for where on the panel the line starts (default is bottom center).', 'Optional: **End Marker Brush** for a pin at the target.'],
     tips=[FULL, '**Edge Behavior** defaults to None here. Set Clamp to keep the end marker on screen.', '**Is Target On Screen** tells you if the line is drawing.', 'Several callouts means several Presenters, one per panel.'],
     see=['hud/world-follower']),

dict(slug='hud/floating-combat-text', title='Floating Combat Text', cls=['UUMGGrouperFloatingCombatText'],
     tagline='Damage and heal numbers at a world position. One call per hit.',
     gifs=[('floating-combat-text.gif', 'Hitting enemies, numbers popping off them (crits bigger and orange), each rising and fading via a tween on the Added event')],
     intro='Call **Spawn Combat Text** with where the hit happened, the text and a color. The number stays at that spot in the world as the camera moves, then expires after its lifetime. The rise-and-fade motion is yours, driven off **On Combat Text Added**.',
     good=['Damage and heal numbers', 'XP and gold pickups', 'Status text like "Immune" or "Blocked"'],
     setup=['Drag **Floating Combat Text** into a full-screen Canvas slot.', 'Set **Font** and **Default Lifetime**.', 'On each hit, call **Spawn Combat Text** (World Location, Text, Color).'],
     tips=[FULL, 'It keeps the spawn point, it doesn\'t follow a moving target. That\'s on purpose, numbers should stay where the hit was.', 'For crits, pass a bigger icon or a different color.', '**Remove Combat Text** clears one early, for example when the target dies.'],
     see=['hud/notification-feed']),

dict(slug='hud/notification-feed', title='Notification Feed', cls=['UUMGGrouperNotificationFeed'],
     tagline='Stacked toasts with an icon, title, message and an auto-dismiss bar.',
     gifs=[('notification-feed.gif', 'Achievement toasts stacking in, countdown bars running out, each sliding away on dismiss, stack reflowing')],
     intro='**Add Notification** gives back a handle. The toast stays until its time runs out or you dismiss it. Dismissing doesn\'t remove it straight away: it fires **On Notification Dismissed** so your exit animation can play, then you call **Remove Notification** (or a grace timer does).',
     good=['Achievement and unlock toasts', 'Quest updates', 'Chat and system messages'],
     setup=['Drag **Notification Feed** from the palette.', 'Set **Entry Size**, **Entry Spacing** and the brushes and fonts.', 'Call **Add Notification** (Icon, Title, Message, Duration). Duration 0 means it stays until dismissed.', 'Bind **On Notification Added** for your slide-in and **On Notification Dismissed** for your slide-out.'],
     tips=['**Max Visible Notifications** pushes the oldest out when a new one arrives.', '**Stack From Top** picks which edge new toasts appear at.', '**Get Notification Visual Slot Index** tells you where a toast sits, for working out animation start points.', 'Without exit animations it still works, the grace period removes dismissed toasts.'],
     see=['hud/floating-combat-text']),

dict(slug='hud/crosshair-modifiers', title='Crosshair Modifiers', cls=['UUMGGrouperCrosshairModifier'],
     tagline='A crosshair that spreads, shows hit markers and fills a charge ring.',
     gifs=[('crosshair.gif', 'Crosshair spreading while moving and firing, hit markers flashing (crit bigger and red), charge ring filling on a held shot')],
     intro='Four lines, an optional center dot, a hit marker and a charge ring, all in one widget. **Set Spread Pixels** widens it, **Trigger Hit Marker** flashes the X, **Set Charge Percent** fills the ring.',
     good=['Shooter crosshairs', 'Bow and charged-shot aiming', 'Hit confirmation'],
     setup=['Drag **Crosshair Modifiers** from the palette and center it.', 'Set **Line Length**, **Line Thickness**, **Base Gap** and color.', 'Each frame, call **Set Spread Pixels** from your weapon\'s spread.', 'On hit, call **Trigger Hit Marker** (pass true for a crit).'],
     tips=['It snaps to new values. Interpolate the spread yourself for a smooth look.', 'Turn off single lines (say Show Top Line) for a T-shaped reticle.', 'The hit marker hides itself after **Hit Marker Display Duration**.'],
     see=['progress/radial-progress-bar']),
]

PAGES += [
dict(slug='charts/sparkline', title='Sparkline', cls=['UUMGGrouperSparkline'],
     tagline='A tiny history graph: line, bar or candlestick, with a scrolling ticker.',
     gifs=[('sparkline.gif', 'Three sparklines: a heartbeat monitor line sweeping, a bar chart ticking, and candlesticks forming live')],
     intro='Call **Add Value** and the line scrolls along, dropping the oldest point after **Max Data Points**. Switch **Style** between Line, Bar and Candlestick without touching anything else.',
     good=['Heartbeat and EKG monitors', 'FPS and ping graphs', 'Price tickers next to an item'],
     setup=['Drag **Sparkline** from the palette.', 'Pick a **Style**.', 'Call **Add Value** on a timer or tick (Line and Bar), or **Add Candle** / **Update Latest Candle** (Candlestick).'],
     sections=[('Heartbeat Monitor', 'Set **Baseline Value**, untick **Auto Scale**, set Min and Max around the baseline, and call **Reset To Baseline** once. Now each **Add Value** carves a spike into a flat resting line, like a hospital monitor.')],
     tips=['**Draw Grid** adds reference lines or a tiled cell image behind the data.', 'Want labeled axes? Use [Data Chart](data-chart.md). Want zoom and pan? Use [Trading Chart](trading-chart.md).'],
     see=['charts/data-chart', 'charts/trading-chart']),

dict(slug='charts/data-chart', title='Data Chart', cls=['UUMGGrouperDataChart'],
     tagline='A labeled chart with your own axis ticks and several line or bar series.',
     gifs=[('data-chart.gif', 'Data Chart with two line series and one bar series on labeled axes, points being added live to one series')],
     intro='You choose exactly which values get a tick and label on each axis. Each series has real X and Y points, its own style and color. Overlay bars under lines, or several lines at once.',
     good=['Stats and analytics screens', 'Damage-over-time comparisons', 'Economy and resource graphs'],
     setup=['Drag **Data Chart** from the palette.', 'Fill **X Axis Ticks** and **Y Axis Ticks** (at least 2 each).', 'Add **Series**, each with a Style (Line or Bar) and colors.', 'At runtime, **Add Series** gives you an index. Then call **Add Point** with it.'],
     tips=['A tick with no label shows its value.', '**Max Points Per Series** scrolls old points off.', 'Removing a series shifts the later indexes down.'],
     see=['charts/sparkline']),

dict(slug='charts/radar-chart', title='Multi-Stat Radar Chart', cls=['UUMGGrouperRadarChart'],
     tagline='The RPG spider-web stat chart.',
     gifs=[('radar-chart.gif', 'Five-stat radar chart with colored axes blending, values changing as a different character is picked')],
     intro='One axis per stat, spaced evenly around the center, filled and outlined. Each stat can have its own color, and the colors blend across the shape.',
     good=['Character stat screens', 'Comparing two units (stack two charts)', 'Weapon and car stats'],
     setup=['Drag **Multi-Stat Radar Chart** from the palette.', 'Add at least 3 **Stats** (label, value, color).', 'Set **Max Value** (default 100) and **Radius**.', 'At runtime call **Set Stat Value** or **Set Stats**.'],
     tips=['For a comparison, stack two charts in an Overlay and give the top one a see-through fill.', '**Grid Ring Count** 0 hides the background web.'],
     see=['inventory/player-card']),

dict(slug='charts/trading-chart', title='Trading Chart', cls=['UUMGGrouperTradingChart'],
     tagline='An interactive candlestick chart with a built-in market simulator and a trade system.',
     gifs=[('trading-chart.gif', 'Live simulated market: candles forming, wheel zoom and drag pan, then opening a long trade with TP/SL lines and the P/L label updating'),
           ('trading-chart-crash.gif', 'Trigger Crash on a running market, price dropping hard and a stop loss closing the trade')],
     intro='Zoom with the wheel, drag to pan, and it follows the newest candle until you pan away. Feed it prices yourself with **Push Tick**, or call **Start Simulation** for a fake market that runs on its own. Open trades with take profit and stop loss and watch the P/L live.',
     good=['Stock market and crypto minigames', 'Economy sims and trading posts', 'Any live price display'],
     setup=['Drag **Trading Chart** into a slot that gives it room (stretch it in a Canvas or Overlay).', 'Set **Up Candle Brush** and **Down Candle Brush**.', 'Call **Start Simulation** for a self-running market.', 'Hook a Buy button to **Open Trade** (Direction, Amount, Take Profit, Stop Loss).'],
     sections=[
('Market Simulation', '''* **Set Trend Up** / **Set Trend Down** / **Set Trend Sideways** steer it.
* **Set Liquidity**: higher means a calmer market, lower means wilder.
* **Trigger Crash** / **Trigger Boom** for a sudden move. **On Market Shock** fires so you can shake the screen.
* **Consolidate For** calms things down for a few seconds.'''),
('Trades', '''**Open Trade** opens at the current price and returns an index. Amount is how much you stake, and P/L is that stake times the percent move. Take profit and stop loss close it on their own. **On Trade Closed** tells you why (manual, take profit or stop loss).

With **Trades Affect Market** on, big trades move the price. Turn it off for a practice mode.'''),
('Timeframes', 'Feed one-minute candles and set **Aggregation Factor** to 5 for a five-minute view, or 60 for hourly. The raw data doesn\'t change.'),
     ],
     tips=['**Snap To Latest** jumps back to following the newest candle.', '**Price Decimals** 0 suits a game currency, 5 suits forex.', 'Untick **Enable Zoom And Pan** for a display-only chart.', '**Update Latest Price** moves the price without counting a tick, so a tween can drive it smoothly.'],
     see=['charts/sparkline', 'recipes/stock-market-minigame']),
]
