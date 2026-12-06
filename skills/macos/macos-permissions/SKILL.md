---
name: macos-permissions
description: Use when a macOS automation tool reports permission denied, blank screenshots, empty OCR, blocked clicks/typing, AppleScript error -1743, or when setting up Accessibility, Screen Recording, Automation, Full Disk Access, or Input Monitoring for OpenCode, Open Computer Use, macos-control, or AppleScript. Covers TCC panes, exact helper paths, resets, and verification.
---

# macOS permissions (TCC) for automation

macOS protects automation behind TCC. A permission granted to the OpenCode window
does **not** always cover the helper processes that actually take screenshots,
post mouse events, or send Apple events. When something fails, identify the
responsible binary and grant that binary.

## The panes

```sh
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Automation"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_ListenEvent"
```

Add a binary with the **+** button, then press **Cmd+Shift+G** and paste its
full path. Toggle it on. Quit and reopen the process after granting.

## This machine's control stack

| Capability | Responsible process | Permission |
|---|---|---|
| Open Computer Use snapshots/actions | `/Users/schizof/.hermes/node/lib/node_modules/open-computer-use/dist/Open Computer Use.app` | Accessibility + Screen Recording |
| Open Computer Use guardian | `OCU Guardian` (installed by `open-computer-use locked-use enable`) | Accessibility + Input Monitoring |
| `macos-control` UI tree, typing, keys | `/Users/schizof/.hermes/node/bin/node` | Accessibility |
| `macos-control` mouse events | `/Users/schizof/.macos-control-mcp/.venv/bin/python3.14` | Accessibility |
| `macos-control` screenshots/OCR | `node` and the Python binary above | Screen Recording |
| AppleScript app control | the MCP's `node` process | Automation (per target app) |
| AppleScript UI scripting | the MCP's `node` process | Accessibility |
| Reading protected files | OpenCode / Terminal | Full Disk Access |

## Check status

```sh
open-computer-use doctor --json
```

Expected when ready:

```json
{"accessibilityTrusted":true,"allGranted":true,"missingPermissions":[],"screenCaptureGranted":true}
```

`macos-control` has no doctor. Test it:

```text
screenshot({ app: "Finder" })
screen_ocr({ max_elements: 5 })
get_ui_elements({ app: "Finder" })
```

- Screenshot/OCR fails or is blank → Screen Recording.
- `get_ui_elements` returns `Accessibility permission denied` → Accessibility for `node`.
- Clicks do nothing → Accessibility for the Python binary.

AppleScript:

```applescript
tell application "System Events" to return name of first process whose frontmost is true
```

- `-1743` → Automation denied for the target app.
- `Accessibility permission denied` → Accessibility for `node`.

## Common fixes

### The app is listed but still denied

1. Toggle it off and on.
2. Quit the helper process and let OpenCode restart it.
3. If it still fails, remove it from the list and re-add the exact binary path.

### Granting a helper binary

1. Open the pane.
2. Click **+**.
3. **Cmd+Shift+G**, paste the path, press Return.
4. Select the binary, click **Open**.
5. Toggle it on.
6. Restart the MCP connection.

### Restart the MCP servers

```sh
pkill -f 'macos-control-mcp' 2>/dev/null
pkill -f 'open-computer-use.*mcp' 2>/dev/null
```

OpenCode reconnects automatically. If not:

```sh
opencode service restart
opencode mcp list
```

### Reset a bad denial

Only when a denial is stuck and you will re-grant:

```sh
tccutil reset Accessibility
tccutil reset ScreenCapture
tccutil reset AppleEvents
```

These reset the permission for **all** apps in that service. Use the narrowest
reset possible, then re-grant. Do not script TCC database edits.

### Full Disk Access

Needed for protected folders (Mail, Messages, Safari data, Time Machine, some
`~/Library` paths). Add **OpenCode** (or the terminal app) in the Full Disk
Access pane. Restart the app after granting.

### Automation prompts never appear

Launch the target app once, then run the AppleScript again. If the prompt was
denied, enable the app manually in the Automation pane. Some apps (Messages,
Mail, Calendar) also require their own in-app consent.

## Verification checklist

- [ ] `open-computer-use doctor --json` reports `allGranted: true`.
- [ ] `macos-control` screenshot returns a visible image.
- [ ] `macos-control` `get_ui_elements` returns a tree.
- [ ] A harmless click/type lands in the intended app.
- [ ] AppleScript returns a value without `-1743`.
- [ ] No permission dialog is left waiting.
