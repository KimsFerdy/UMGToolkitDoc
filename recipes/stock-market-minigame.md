# Stock Market Minigame

![Stock Market Minigame](../docs-assets/recipe-stock-market.gif)

A trading minigame: a live market, a Buy and Sell button, a balance, and random crashes.

## Setup

1. Stretch a **Trading Chart** across most of the screen.
2. On Construct: **Set Trend Sideways**, **Set Liquidity** `1`, **Start Simulation** (`0.25`).
3. Add Buy and Sell buttons and a balance text.

## Trading

* **Buy**: **Open Trade** (Buy, 100, take profit at price x 1.02, stop loss at price x 0.98). Get the current price with **Get Latest Close**.
* **Sell**: same with Sell and the levels flipped.
* Bind **On Trade Closed** and add the closed trade's realized P/L to your balance.

## Events

On a random timer, call **Trigger Crash** or **Trigger Boom**, or switch the trend. Bind **On Market Shock** to shake the camera.

## Smoother Prices

Stop the simulation and drive prices yourself: each tick, tween a float to the next price and call **Update Latest Price** from the tween's update, then **Push Tick** at the end. The candles move smoothly between ticks.
