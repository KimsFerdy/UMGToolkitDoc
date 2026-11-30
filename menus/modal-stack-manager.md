# Modal Stack Manager

**Popups on top of popups, with real background blur and only the top one taking input.**

![Modal Stack Manager](../docs-assets/modal-stack.gif)

**Push Modal** puts a widget on top. Everything under it stays visible, dimmed or blurred, but can't be clicked. **Pop Modal** takes the top one off. The blur is a real gaussian blur of whatever's behind, 3D scene included.

**Good for:**

* Confirm dialogs over menus
* Pause > settings > confirm chains
* Any popup flow

## Set It Up

1. Drag **Modal Stack Manager** into a full-screen Canvas slot.
2. Create your popup widget and call **Push Modal** with it. Keep the returned slot.
3. On the slot, set **Blur Background** / **Blur Strength** or **Dim Background**, set alignment to Center, then call **Refresh Backdrop**.
4. Call **Pop Modal** to close it.

## Tips & Gotchas

* **Close On Backdrop Clicked** (on by default) closes the top popup when you click outside it.
* Set the slot alignment to Center, otherwise the popup fills the screen and there's no backdrop to click.
* **Pop Modal Content** closes a specific popup wherever it sits in the stack.
* Popped widgets are only removed, not destroyed, so you can push the same one again.

## Reference

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Dim Background` | Boolean | `true` | Tints the area behind this modal. Most stacked-dialog UIs want at least some dimming, even without a full blur. |
| `Dim Color` | Linear Color | `0, 0, 0, 0.6` |  |
| `Blur Background` | Boolean | `false` | Applies a real gaussian blur to everything behind this modal (native Slate SBackgroundBlur - samples the actual backbuffer, not just other Slate widgets). |
| `Blur Strength` | Float | `8` |  |
| `Close On Backdrop Clicked` | Boolean | `true` | If true, clicking anywhere on this modal's own backdrop pops it. Only ever takes effect while this modal is the topmost - a buried modal's backdrop never receives input at all, see SetIsTopmost. |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Push Modal(Widget Content)` | UMGGrouperModalStackSlot | Adds Content as a new modal on TOP of the stack (drawn above every existing one, and the only one that receives input) and returns its slot so you can configure DimColor/bBlurBackground/bCloseOnBackdropClicked/etc, then call RefreshBackdrop() on it. |
| `Pop Modal()` |  | Removes the topmost modal. No-op if the stack is empty. |
| `Pop Modal Content(Widget Content)` |  | Removes a specific modal wherever it sits in the stack, not necessarily the topmost - e.g. dismissing a buried, no-longer-relevant dialog (a session-timeout popup) out from under a newer one (a confirm dialog) without closing the newer one first. No-op if Content isn't currently one of this panel's modals. |
| `Pop All Modals()` |  | Pops every modal, topmost first, each one firing its own OnModalPopped. |
| `Get Top Modal Content()` | Widget | The currently topmost (interactive) modal's content, or nullptr if the stack is empty. |
| `Get Modal Count()` | Integer |  |
| `Get Modal Stack Slot(Integer Modal Index)` | UMGGrouperModalStackSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. Index 0 is the bottom of the stack (pushed first), the last index is the current topmost. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Modal Pushed` | `Modal Content` (Widget) | Fired right after a modal is pushed onto the stack (from PushModal only - Designer-authored children present at construction time don't fire this, same convention Tab Folder's OnSectionExpanded uses). |
| `On Modal Popped` | `Modal Content` (Widget) | Fired right after a modal is popped off the stack - from PopModal, PopModalContent, PopAllModals, or a backdrop click. The widget has already been detached from this panel by this point, but is not destroyed - it's safe to re-push it later. |
