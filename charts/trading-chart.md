# Trading Chart

**An interactive candlestick chart with a built-in market simulator and a trade system.**

![Trading Chart](../docs-assets/trading-chart.gif)

Zoom with the wheel, drag to pan, and it follows the newest candle until you pan away. Feed it prices yourself with **Push Tick**, or call **Start Simulation** for a fake market that runs on its own. Open trades with take profit and stop loss and watch the P/L live.

**Good for:**

* Stock market and crypto minigames
* Economy sims and trading posts
* Any live price display

## Set It Up

1. Drag **Trading Chart** into a slot that gives it room (stretch it in a Canvas or Overlay).
2. Set **Up Candle Brush** and **Down Candle Brush**.
3. Call **Start Simulation** for a self-running market.
4. Hook a Buy button to **Open Trade** (Direction, Amount, Take Profit, Stop Loss).

![Trigger Crash on a running market, price dropping hard and a stop loss closing the trade](../docs-assets/trading-chart-crash.gif)

## Market Simulation

* **Set Trend Up** / **Set Trend Down** / **Set Trend Sideways** steer it.
* **Set Liquidity**: higher means a calmer market, lower means wilder.
* **Trigger Crash** / **Trigger Boom** for a sudden move. **On Market Shock** fires so you can shake the screen.
* **Consolidate For** calms things down for a few seconds.

## Trades

**Open Trade** opens at the current price and returns an index. Amount is how much you stake, and P/L is that stake times the percent move. Take profit and stop loss close it on their own. **On Trade Closed** tells you why (manual, take profit or stop loss).

With **Trades Affect Market** on, big trades move the price. Turn it off for a practice mode.

## Timeframes

Feed one-minute candles and set **Aggregation Factor** to 5 for a five-minute view, or 60 for hourly. The raw data doesn't change.

## Tips & Gotchas

* **Snap To Latest** jumps back to following the newest candle.
* **Price Decimals** 0 suits a game currency, 5 suits forex.
* Untick **Enable Zoom And Pan** for a display-only chart.
* **Update Latest Price** moves the price without counting a tick, so a tween can drive it smoothly.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Candles` | Array of UMGGrouperTradingCandle |  |  |
| `Aggregation Factor` | Integer | `1` |  |
| `Ticks Per Candle` | Integer | `10` |  |
| `Max Candle History` | Integer | `500` |  |
| `First Visible Candle Index` | Integer | `0` |  |
| `Visible Candle Count` | Integer | `60` |  |
| `Follow Latest` | Boolean | `true` |  |
| `Min Zoom Candles` | Integer | `10` |  |
| `Max Zoom Candles` | Integer | `240` |  |
| `Zoom Candles Per Wheel Step` | Integer | `6` |  |
| `Enable Zoom And Pan` | Boolean | `true` |  |
| `Desired Chart Size` | Vector 2D | `600, 300` |  |
| `Price Axis Width` | Float | `70` |  |
| `Price Decimals` | Integer | `2` |  |
| `Target Price Grid Line Count` | Integer | `5` |  |
| `Price Range Padding Percent` | Float | `0.05` |  |
| `Price Label Font` | Slate Font Info |  |  |
| `Price Label Color` | Linear Color | `1, 1, 1, 0.7` |  |
| `Horizontal Grid Color` | Linear Color | `1, 1, 1, 0.1` |  |
| `Vertical Grid Interval` | Integer | `10` |  |
| `Vertical Grid Color` | Linear Color | `1, 1, 1, 0.06` |  |
| `Grid Line Thickness` | Float | `1` |  |
| `Up Candle Brush` | Slate Brush |  |  |
| `Down Candle Brush` | Slate Brush |  |  |
| `Candle Width Ratio` | Float | `0.7` |  |
| `Wick Thickness` | Float | `1` |  |
| `Show Last Price Line` | Boolean | `true` |  |
| `Price Lines` | Array of UMGGrouperTradingPriceLine |  |  |
| `Order Flow Buyer Percent` | Float | `50` |  |
| `Drift Sensitivity` | Float | `0.002` |  |
| `Volatility Percent` | Float | `0.003` |  |
| `Market Liquidity` | Float | `1` |  |
| `Trades` | Array of UMGGrouperTradePosition |  |  *(read only)* |
| `Trades Affect Market` | Boolean | `true` |  |
| `Trade Impact Sensitivity` | Float | `0.0005` |  |
| `Show Open Trade Lines` | Boolean | `true` |  |
| `Entry Line Color` | Linear Color | `1, 1, 1, 0.85` |  |
| `Take Profit Line Color` | Linear Color | `0.2, 1, 0.3` |  |
| `Stop Loss Line Color` | Linear Color | `1, 0.25, 0.25` |  |
| `Trade Line Thickness` | Float | `1` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Candles(Array of UMGGrouperTradingCandle New Candles)` |  | Replaces the whole raw history in one go, resets the tick lifecycle, and re-pins the view to the end if bFollowLatest. The bulk-load entry point; the live feed uses PushTick instead. |
| `Push Tick(Float Price)` |  | The counted lifecycle tick - one call is one tick of the current candle's life. Updates the latest candle's Close and stretches High/Low to include Price; the tick that completes TicksPerCandle closes the candle (fires OnCandleClosed) and opens the next one flat at its Close. On an empty chart, opens the very first candle flat at Price. This is the one to call from your feed timer - and pair with UpdateLatestPrice per frame between ticks for the live breathing-candle look (see the class comment). |
| `Update Latest Price(Float Price)` |  | Morphs the latest candle exactly like PushTick (Close set, High/Low stretched) but WITHOUT counting a lifecycle tick - the QuickTween hook: tween one float toward each new tick target and call this from the tween's per-frame callback, and the candle moves live while its lifecycle stays driven purely by real PushTick calls. On an empty chart, opens the first candle flat at Price (tick count stays untouched at zero). |
| `Start New Candle()` |  | Manually closes the current candle (fires OnCandleClosed, resets the tick count) and opens the next one flat at its Close - for driving the lifecycle off your own clock instead of counted ticks. Does nothing on an empty chart. |
| `Add Candle(Float Open, Float High, Float Low, Float Close)` |  | Appends one complete OHLC candle - the bulk/history entry point, same repair rule as Sparkline's AddCandle: High/Low are expanded to contain Open/Close if the passed values don't already. Respects MaxCandleHistory. Doesn't touch the tick lifecycle. |
| `Start Simulation(Float Tick Interval Seconds = 0.5)` |  | Starts the chart's own internal timer, generating a live simulated price feed via PushTick every TickIntervalSeconds - a genuinely self-contained "fake market," no external driver (QuickTween or otherwise) required to see it move. Does nothing if already running - call StopSimulation first to change the interval. Fancy per-event animation (a shake on OnMarketShock, a flash on OnCandleClosed) is still yours to add via QuickTween or anything else; this only generates data. |
| `Stop Simulation()` |  | Stops the internal simulation timer. The chart keeps whatever candles it already has - call PushTick/UpdateLatestPrice/StartSimulation again whenever you like. |
| `Is Simulation Running()` | Boolean |  *(pure)* |
| `Set Order Flow(Float Buyer Percent)` |  | Runtime setter for OrderFlowBuyerPercent (clamped 0-100) - see that property's own comment, this is the one real drift mechanism every trend/crash/boom convenience call below builds on. |
| `Set Liquidity(Float New Liquidity)` |  | Runtime setter for MarketLiquidity (clamped to a small positive floor) - "how much money it takes to move this market." |
| `Set Trend Up(Float Strength = 0.6)` |  | Convenience wrapper over SetOrderFlow: Strength 0-1 is how far above neutral (50) the buyer percent sits - 1.0 is maximum uptrend bias. A standing bias, not a one-shot - stays in effect until you call this/SetTrendDown/SetTrendSideways/SetOrderFlow again. |
| `Set Trend Down(Float Strength = 0.6)` |  | Mirrors SetTrendUp, biasing sellers instead. |
| `Set Trend Sideways()` |  | Resets order flow to neutral (50/50) - plain random wander, no directional bias. |
| `Consolidate For(Float Seconds, Float Volatility Multiplier = 0.2)` |  | Temporarily scales VolatilityPercent down to VolatilityMultiplier (0-1, e.g. 0.2 = 20% of normal noise) for Seconds, then automatically restores full volatility - a flat, boring consolidation range without touching OrderFlow at all, so it layers independently on top of whatever trend is already set (a consolidating uptrend just grinds up quietly instead of drifting up AND wobbling). Calling this again before the window ends replaces it rather than stacking. |
| `Trigger Crash(Float Severity = 0.5)` |  | Immediate, one-shot sudden price drop (roughly Severity 0-1, 1 = dramatic) applied as a single PushTick regardless of whether a simulation timer is running or how far into its interval it is - the "it just happened, right now" button. Fires OnMarketShock. Does nothing on an empty chart - there's no current price for a percentage move to apply to. |
| `Trigger Boom(Float Severity = 0.5)` |  | Mirrors TriggerCrash, a sudden rise instead. |
| `Open Trade(UMGGrouperTradeDirection Direction, Float Amount, Float Take Profit Price = 0, Float Stop Loss Price = 0)` | Integer | Opens a new position at the CURRENT price (GetLatestClose()) and returns its index into Trades - you can't open a trade at any other price, since it represents an order filled right now. Amount is a stake, not a unit count - see UMGGrouperTradePosition's own comment. If bTradesAffectMarket, immediately nudges price through the ordinary PushTick path (see that property's comment) before returning - so the trade's own impact can, in principle, immediately trigger its own TP/SL if TradeImpactSensitivity is set aggressively enough (not a bug - a real fill can do the same). Returns INDEX_NONE on an empty chart - there's no current price to open at. |
| `Close Trade At(Integer Trade Index)` | Boolean | Closes an open trade at the current price, computing and storing RealizedPnL/ClosePrice (CloseReason = Manual) and firing OnTradeClosed. Returns false (no-op) on an out-of-range index or a trade that's already closed. |
| `Get Trade(Integer Trade Index)` | UMGGrouperTradePosition | Bounds-checked read of one trade's own data (Trades is already a BlueprintReadOnly property you can index directly, this is the safe equivalent) - out-of-range returns a default (all-zero) position. *(pure)* |
| `Get Trade Current Pn L(Integer Trade Index)` | Float | For an open trade, computed fresh against GetLatestClose() every call - changes as the market moves. For a closed one, returns the same frozen RealizedPnL stored on the trade. 0 on an out-of-range index. *(pure)* |
| `Get Trade Count()` | Integer |  *(pure)* |
| `Get Open Trade Count()` | Integer | How many entries in Trades currently have bIsOpen true. *(pure)* |
| `Clear Closed Trades()` |  | Removes every CLOSED trade from Trades, leaving open ones untouched - call this periodically in a long play session so trade history doesn't grow forever. Shifts the indices of any remaining (open) trades, same as every other index-based removal in this module - don't hold onto a TradeIndex across this call. |
| `Set Aggregation Factor(Integer New Aggregation Factor)` |  | Runtime setter for AggregationFactor (clamped to >= 1) - the "switch timeframe" call. Pure data math + a repaint; the raw history is untouched. |
| `Snap To Latest()` |  | Re-engages bFollowLatest and scrolls the view back to the newest candle - the "snap back to now" button every trading chart has after you've panned into history. |
| `Add Price Line(Float Price, Linear Color Color, Text Label)` | Integer | Appends a price line (TP/SL/entry/alert level) and returns its index in PriceLines. |
| `Remove Price Line At(Integer Index)` | Boolean | Removes the price line at Index. Returns false (and removes nothing) on an out-of-range index. |
| `Set Price Line Price(Integer Index, Float New Price)` | Boolean | Moves an existing price line to a new price - tweenable, e.g. a trailing stop-loss sliding via QuickTween. Returns false on an out-of-range index. |
| `Get Display Candle Count()` | Integer | How many display (post-aggregation) candles the current data resolves to - the space FirstVisibleCandleIndex/VisibleCandleCount live in. *(pure)* |
| `Get Display Candle(Integer Display Index)` | UMGGrouperTradingCandle | The aggregated candle at a display index (Open = bucket's first Open, Close = last Close, High = max, Low = min). Returns a default candle on an out-of-range index. *(pure)* |
| `Get Latest Close()` | Float | The latest raw candle's Close - the natural "tween from here to the next tick target" start value for the QuickTween loop. 0 on an empty chart. *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Candle Closed` | `Candle Index` (Integer), `Closed Candle` (UMGGrouperTradingCandle) |  |
| `On Market Shock` | `Is Crash` (Boolean), `New Price` (Float) |  |
| `On Trade Closed` | `Trade Index` (Integer), `Closed Trade` (UMGGrouperTradePosition) |  |

### Data Types

#### UMGGrouperTradingCandle

One OHLC candle on a Trading Chart. Its own struct rather than reusing Sparkline's UMGGrouperCandlestickPoint, so neither widget's header depends on the other - same fields, though.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Open` | Float | `0` |  |
| `High` | Float | `0` |  |
| `Low` | Float | `0` |  |
| `Close` | Float | `0` |  |

#### UMGGrouperTradingPriceLine

One horizontal reference line pinned to a price - the v1 TP/SL mechanism (plain lines; the TradingView-style translucent profit/loss ZONES are a planned later pass).

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Price` | Float | `0` |  |
| `Color` | Linear Color | `White` |  |
| `Thickness` | Float | `1` |  |
| `Label` | Text |  |  |

#### UMGGrouperTradePosition

One open or closed simulated position on a Trading Chart - see that class's OpenTrade/ CloseTradeAt/Trades. Amount is the stake, not a unit count - RealizedPnL/GetTradeCurrentPnL are both Amount times the percentage move from EntryPrice, so a $100 stake on a 5% favorable move returns $5 regardless of the instrument's own price scale (pips vs. whole numbers vs. crypto).

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Direction` | UMGGrouperTradeDirection | `Buy` |  |
| `Entry Price` | Float | `0` |  |
| `Amount` | Float | `0` |  |
| `Take Profit Price` | Float | `0` |  |
| `Stop Loss Price` | Float | `0` |  |
| `Is Open` | Boolean | `true` |  |
| `Close Price` | Float | `0` |  |
| `Realized Pn L` | Float | `0` |  |
| `Close Reason` | UMGGrouperTradeCloseReason | `Manual` |  |

#### UMGGrouperTradeDirection

| Value | What it means |
| --- | --- |
| `Buy` |  |
| `Sell` |  |

#### UMGGrouperTradeCloseReason

| Value | What it means |
| --- | --- |
| `Manual` |  |
| `TakeProfit` |  |
| `StopLoss` |  |

## See Also

* [Sparkline](../charts/sparkline.md)
* [Stock Market Minigame](../recipes/stock-market-minigame.md)
