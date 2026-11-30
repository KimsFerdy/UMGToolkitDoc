# Options Menu

![Options Menu](../docs-assets/recipe-options-menu.gif)

A graphics options menu built from Settings Rows, wired to the engine's Game User Settings.

## Rows

| Setting | Row |
| --- | --- |
| V-Sync | Row Toggle |
| Overall Quality (Low/Medium/High/Epic) | Row Int Button List |
| Resolution Scale | Row Slider 01 |
| Frame Rate Limit | Row Int Dropdown |
| Mouse Sensitivity | Row Stepper |

## Load Current Values

On Construct, get **Game User Settings** and call **Refresh Value** on each row with the current value. Refresh Value doesn't fire On Value Changed, so nothing gets applied by accident.

## Apply

Bind each row's **On Value Changed** to the matching Game User Settings setter (Set VSync Enabled, Set Overall Scalability Level...). Add an Apply button that calls **Apply Settings** and **Save Settings**.

## Make It Yours

Set **Card Background Style** to Color on every row for the dark card look, and pick an **Accent Color** per section.
