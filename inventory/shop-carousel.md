# Shop Carousel

**An item shop that shows as a grid or a carousel, from the same item list.**

![Shop Carousel](../docs-assets/shop-carousel.gif)

Grid mode shows the whole catalog. Carousel mode shows one big focused item with smaller ones fading out to the sides. Both use the same **Items** list, with price tags, a currency icon and a "hot" badge.

**Good for:**

* In-game stores
* Card-pack and cosmetics shops
* Level or mode pickers

## Set It Up

1. Drag **Shop Carousel** from the palette.
2. Add **Items**: icon, price, name, rarity, Is Hot.
3. Set **Currency Icon Brush** and **Hot Badge Brush**.
4. Pick **Layout Style**. In Carousel mode, wire buttons to **Next Item** / **Previous Item**.
5. Bind **On Item Clicked** for buying.

## Tips & Gotchas

* The widget doesn't take money. **On Item Clicked** is your buy or select hook.
* **Max Visible Side Items** caps how many show on each side of the carousel.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Items` | Array of UMGGrouperShopItemData |  | The shop's own catalog, in display order. |
| `Layout Style` | UMGGrouperShopLayoutStyle | `Grid` |  |
| `Columns` | Integer | `4` |  |
| `Slot Size` | Vector 2D | `96, 96` |  |
| `Slot Spacing` | Float | `8` |  |
| `Active Category Filter` | Name | `NAME_None` | Only items whose own Category matches draw at full opacity - Grid layout only, same dim-don't-hide convention as Inventory Grid's own ActiveCategoryFilter. NAME_None disables filtering. |
| `Filtered Item Opacity` | Float | `0.3` |  |
| `Focused Index` | Integer | `0` | Which item sits centered/enlarged. Wraps automatically via NextItem/PreviousItem; out-of-range values from a direct edit are clamped at paint time. |
| `Focused Item Size` | Vector 2D | `160, 160` |  |
| `Side Item Size` | Vector 2D | `96, 96` |  |
| `Item Spacing` | Float | `16` | Gap between adjacent items (focused-to-side and side-to-side alike), in pixels. |
| `Side Item Opacity` | Float | `0.6` |  |
| `Max Visible Side Items` | Integer | `2` | How many items show on EACH side of the focused one - caps draw cost/visual clutter for a large catalog, same reasoning as Notification Feed's own MaxVisibleNotifications-style caps elsewhere in this module. |
| `Slot Background Brush` | Slate Brush |  |  |
| `Rarity Tier Colors` | Array of Linear Color |  | Indexed by an item's own RarityTier - same border-behind-the-background technique as Inventory Grid/Equipment Slots Ring. A RarityTier beyond this array's length draws no border. |
| `Rarity Border Thickness` | Float | `2` |  |
| `Hot Badge Brush` | Slate Brush |  | Drawn over an item's own top-left corner when bIsHot is set. |
| `Hot Badge Size` | Vector 2D | `24, 24` |  |
| `Currency Icon Brush` | Slate Brush |  | Drawn beside the price number - the "currency orb" from the original brainstorm. One shared icon for the whole shop; a multi-currency shop is beyond this widget's scope. |
| `Currency Icon Size` | Vector 2D | `16, 16` |  |
| `Price Font` | Slate Font Info |  |  |
| `Price Color` | Linear Color | `White` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Items(Array of UMGGrouperShopItemData New Items)` |  | Replaces the whole Items array and repaints - same reason as every other whole-array runtime setter in this module. |
| `Next Item()` |  | Moves the focused item forward, wrapping at the end. Carousel layout only, but safe to call either way. Fires OnFocusedIndexChanged. |
| `Previous Item()` |  | Moves the focused item backward, wrapping at the start. |
| `Set Focused Index(Integer Item Index)` |  | Jumps directly to ItemIndex. No-ops on an out-of-range index. |
| `Set Category Filter(Name Category)` |  | Sets which Category draws at full opacity (Grid layout only) - see ActiveCategoryFilter. |
| `Get Item Data(Integer Item Index)` | UMGGrouperShopItemData |  *(pure)* |
| `Get Focused Item Data()` | UMGGrouperShopItemData |  *(pure)* |
| `Get Item Count()` | Integer |  *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Focused Index Changed` | `New Focused Index` (Integer) | Fires when the focused item changes (NextItem/PreviousItem/SetFocusedIndex) - Carousel layout only. |
| `On Item Clicked` | `Item Index` (Integer), `Button` (Key) | Fires when an item is clicked - the "select/buy" cue, no built-in purchase logic (currency deduction etc. is game-specific). |

### Data Types

#### UMGGrouperShopItemData

One item in a Shop Carousel - see Items.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Item ID` | Name | `NAME_None` |  |
| `Icon Brush` | Slate Brush |  | Can be a Material, same as every other icon brush in this module. |
| `Price` | Integer | `0` |  |
| `Is Hot` | Boolean | `false` | Draws HotBadgeBrush over this item's corner - the "trending/limited-time" cue. |
| `Rarity Tier` | Integer | `0` | Indexes into the owning carousel's own RarityTierColors. |
| `Category` | Name | `NAME_None` | Used by SetCategoryFilter (Grid layout only) - purely a dev-defined tag, same as Inventory Grid's own Category. |
| `Display Name` | Text |  |  |

#### UMGGrouperShopLayoutStyle

How a Shop Carousel arranges its Items.

| Value | What it means |
| --- | --- |
| `Grid` | A fixed row-major grid, same layout formula as Drag-Drop Inventory Grid. |
| `Carousel` | One focused (centered, larger) item with the rest receding to either side - the "featured item" showcase look, the "carousel" this widget is named for. |
