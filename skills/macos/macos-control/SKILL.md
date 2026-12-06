---
name: macos-control
description: Use when controlling macOS through the macos-control MCP — taking screenshots, OCR-reading the screen, finding text, clicking, double-clicking, typing, pressing keys, scrolling, launching apps, reading UI elements, or driving Chrome/Safari pages. Covers the see-think-act loop, Retina and multi-display coordinates, batch actions, permissions, and verification.
---

# macOS Control (screen + mouse + keyboard)

`macos-control` gives you eyes and hands: screenshot, OCR with coordinates, click,
type, scroll, launch apps, and read browser pages. Use it when the accessibility
tree is unavailable, when the target is a canvas/game/remote desktop, or when
coordinate clicking is the only route.

## Choose the right layer first

| Task | Best tool |
|---|---|
| Click a named button/field in a native app | `open-computer-use` (`get_app_state` → `click` with `element_index`) |
| Read a native app's structure | `open-computer-use` (`get_app_state`, `query`) |
| Canvas, game, remote desktop, custom-drawn UI | `macos-control` screenshot + OCR + `click_at` |
| Chrome/Safari page text or form | `macos-control` `get_page_text` / `get_page_elements` / `fill_by_label` |
| Scriptable app (Finder, Notes, Mail, Music…) | `applescript` MCP |
| System administration, processes, disks, network | shell (`macos-system` skill) |
| Voice input | Hex (hold Option) |

Prefer semantic targets over coordinates. Coordinates break when windows move,
scroll, or change size.

## Permissions (macOS TCC)

Two permissions are required, and they attach to the **helper processes**, not
just to the OpenCode window:

- **Screen Recording** — screenshots and OCR
- **Accessibility** — clicking, typing, reading UI elements

Grant these in **System Settings → Privacy & Security**:

1. **Accessibility** → add:
   - `/Users/schizof/.hermes/node/bin/node` (the MCP server: System Events, typing, UI elements)
   - `/Users/schizof/.macos-control-mcp/.venv/bin/python3.14` (Quartz mouse events)
2. **Screen Recording** → add:
   - `/Users/schizof/.hermes/node/bin/node` (`screencapture`)
   - `/Users/schizof/.macos-control-mcp/.venv/bin/python3.14` (Vision OCR helper)

Open the panes directly:

```sh
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture"
```

After granting, quit and reopen the MCP connection (or restart the OpenCode
service) so the new TCC decision is picked up.

For browser JavaScript (`execute_javascript`), also allow automation:

- Chrome: **View → Developer → Allow JavaScript from Apple Events**
- Safari: **Develop → Allow JavaScript from Apple Events** (enable the Develop menu first)
- macOS will prompt for **Automation** permission the first time; allow OpenCode/node.

## The see-think-act loop

1. **See** — `screenshot` or `screen_ocr` (use `app` to limit to one window).
2. **Think** — find the exact text/control and its coordinates.
3. **Act** — `click_at`, `type_text`, `press_key`, `scroll`, or `batch_actions`.
4. **Verify** — take a fresh screenshot or OCR and confirm the change.
5. Repeat; never chain blind clicks.

```text
screenshot → screen_ocr → find "Save" → click_at(centerX, centerY) → screenshot
```

## Tool reference

### See

- `screenshot({ app? })` — full screen or one app window, returns a PNG.
- `screen_ocr({ app?, compact?, max_elements?, min_confidence? })` — Apple Vision
  OCR; returns `text`, `x`, `y`, `width`, `height`, `centerX`, `centerY`,
  `confidence`. Coordinates are screen points, ready for `click_at`.
- `find_text_on_screen({ text, app? })` — shortcut for OCR + match.

### Act

- `click_at({ x, y, return_screenshot? })`
- `double_click_at({ x, y, return_screenshot? })`
- `type_text({ text, app? })` — focuses `app` first if given.
- `press_key({ key, modifiers?, app? })` — `key` is `a-z`, `0-9`, `return`,
  `tab`, `space`, `delete`, `escape`, arrows, `f1`–`f12`; modifiers are
  `command`, `shift`, `option`, `control`.
- `scroll({ direction, amount? })`
- `batch_actions({ actions, delay_between_ms?, return_screenshot? })` — up to 20
  steps in one call. Preferred for multi-step flows; stops on the first error.

### Apps and accessibility

- `launch_app({ name })` — exact app name, e.g. `Google Chrome`, not `Chrome`.
- `list_running_apps()`
- `get_ui_elements({ app })` — accessibility tree; needs Accessibility.
- `click_element({ app, name })` — click a named UI element.

### Browser pages

- `get_page_text({ browser? })` — visible text, faster than OCR.
- `get_page_elements({ browser? })` — buttons, inputs, links, selects.
- `click_by_text({ text, element_type?, index?, browser? })`
- `fill_by_label({ label, value, browser? })`
- `select_option({ label, option, browser? })`
- `execute_javascript({ code, browser? })` — returns the JS result.

Use `browser: "chrome"` or `"safari"` explicitly. These act on the active tab.

### Clipboard

- `get_clipboard()` / `set_clipboard({ text })` — do not overwrite the user's
  clipboard without asking.

## Coordinates: Retina and displays

- OCR returns **screen points**, not raw screenshot pixels. On a Retina display
  the PNG may be 2× larger; do not click the pixel position you see in the image.
  Use the OCR `centerX`/`centerY`, or divide image pixels by the scale factor.
- `click_at` uses the same logical point space as OCR.
- Full-screen OCR uses the main display. For a window on another monitor, pass
  `app` so the window bounds are used, or use `open-computer-use` on that app.
- Menu bar is included in full-screen captures; app-window captures start at the
  window's top-left.
- After scrolling or resizing, re-run OCR; old coordinates are stale.

## Reliable patterns

### Click a button by text

```text
1. screen_ocr({ app: "TextEdit", compact: true })
2. find the element whose text matches "Save"
3. click_at({ x: centerX, y: centerY })
4. screenshot({ app: "TextEdit" }) to verify
```

### Fill a form

```text
1. get_page_elements({ browser: "chrome" })  // or screen_ocr for native apps
2. click the field
3. type_text({ text: "..." })
4. press_key({ key: "tab" })                  // next field
5. click the submit button
6. get_page_text() or screenshot to verify
```

### Batch a known sequence

```json
[
  { "action": "launch_app", "name": "Notes" },
  { "action": "key", "key": "n", "modifiers": ["command"] },
  { "action": "set_clipboard", "text": "Meeting notes" },
  { "action": "key", "key": "v", "modifiers": ["command"] }
]
```

`batch_actions` returns one screenshot by default; set `return_screenshot: false`
for speed, then verify separately.

## Safety rules

- Ask before deleting, sending, purchasing, approving, uploading, or changing
  anything externally visible.
- Never type passwords, 2FA codes, or API keys into a page; never open a password
  manager unless the user explicitly asks.
- Do not click "Allow", "Install", or "Continue" on security dialogs without
  explicit confirmation.
- Prefer reversible actions; when unsure, screenshot and ask.
- Do not use coordinate clicking on a window you have not identified.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `Accessibility permission denied` | Add `node` and the Python binary to Accessibility; restart the MCP |
| Blank/black screenshots, OCR empty | Add `node`/Python to Screen Recording; restart the MCP |
| `screen_ocr` times out on first run | First Vision call loads frameworks; retry once |
| Clicks do nothing | Accessibility missing for the Python binary, or the target window is not frontmost |
| `App not found` | Use the exact name from `list_running_apps` |
| Browser JS fails | Enable "Allow JavaScript from Apple Events" and grant Automation |
| Coordinates off | Re-run OCR after scrolling/moving; check Retina scaling and display |

## Verification checklist

- [ ] Screenshot shows the expected window.
- [ ] OCR text matches the target control.
- [ ] Action returned without an error.
- [ ] Fresh screenshot/OCR confirms the result.
- [ ] No unintended window, app, or data change.
