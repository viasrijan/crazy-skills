---
name: macos-applescript
description: Use when automating macOS applications and system features with AppleScript through the applescript MCP — Finder, System Settings, Safari/Chrome, Notes, Calendar, Reminders, Messages, Mail, Music, Shortcuts, windows, dialogs, notifications, clipboard, volume, dark mode, sleep, and app scripting. Covers permissions, safe recipes, JXA/osascript fallback, and confirmation rules.
---

# macOS AppleScript automation

The `applescript` MCP exposes one tool:

```text
applescript_execute({ code_snippet: "<AppleScript>", timeout?: seconds })
```

It runs the script with `osascript` and returns stdout. Use it for scriptable
apps and system features. Use `open-computer-use` or `macos-control` when an app
has no AppleScript dictionary or the UI is custom-drawn.

## Permissions

- **Automation** — macOS prompts the first time a script controls an app:
  System Settings → Privacy & Security → Automation → allow OpenCode/node to
  control that app.
- **Accessibility** — required for `System Events` UI scripting (menu clicks,
  keystrokes, window positions): System Settings → Privacy & Security →
  Accessibility → add the MCP's `node` binary.
- Some apps also need their own consent (Messages, Mail, Calendar, Contacts).
- If a script returns `-1743` ("Not authorized to send Apple events"), the
  Automation grant is missing or was denied; open the Automation pane and enable
  the target app.

```sh
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Automation"
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

## Rules

1. Prefer the app's AppleScript dictionary over UI scripting.
2. Never send, delete, purchase, shut down, or change a security setting without
   explicit user confirmation.
3. Do not put untrusted text into `do shell script` without escaping; it runs as
   the user.
4. Keep scripts short and return a value so you can verify.
5. If a script blocks (dialog), the MCP call blocks too; use dialogs only when
   the user is present.

## Core recipes

### System and app basics

```applescript
return system version of (system info)
```

```applescript
tell application "Finder" to activate
```

```applescript
open location "https://opencode.ai"
```

```applescript
tell application "Google Chrome"
  activate
  open location "https://example.com"
end tell
```

### Finder

```applescript
tell application "Finder"
  reveal POSIX file "/Users/schizof/Downloads"
  activate
end tell
```

```applescript
tell application "Finder"
  set sel to selection as alias list
  return sel
end tell
```

```applescript
tell application "Finder"
  make new folder at desktop with properties {name:"Scratch"}
end tell
```

Deleting is destructive — confirm first:

```applescript
tell application "Finder"
  delete POSIX file "/Users/schizof/Desktop/old-file.txt"
end tell
```

### Notes

```applescript
tell application "Notes"
  make new note at folder "Notes" with properties {name:"Title", body:"Body text"}
end tell
```

```applescript
tell application "Notes"
  return name of every note
end tell
```

### Calendar

```applescript
tell application "Calendar"
  tell calendar "Home"
    set startDate to current date
    set endDate to startDate + 1 * hours
    make new event with properties {summary:"Focus block", start date:startDate, end date:endDate}
  end tell
end tell
```

### Reminders

```applescript
tell application "Reminders"
  make new reminder with properties {name:"Follow up", due date:(current date) + 1 * days}
end tell
```

### Messages (confirm before sending)

```applescript
tell application "Messages"
  set targetService to 1st service whose service type = iMessage
  set targetBuddy to buddy "+15551234567" of targetService
  send "Running late" to targetBuddy
end tell
```

### Mail (create a draft, do not send)

```applescript
tell application "Mail"
  set msg to make new outgoing message with properties {subject:"Draft", content:"Hello", visible:true}
  tell msg to make new to recipient at end of to recipients with properties {address:"person@example.com"}
end tell
```

Sending requires `send msg`; only do that after confirmation.

### Music and system volume

```applescript
tell application "Music" to playpause
```

```applescript
set volume output volume 40
```

### Dark mode

```applescript
tell application "System Events"
  tell appearance preferences to set dark mode to not dark mode
end tell
```

### Notifications and dialogs

```applescript
display notification "Build finished" with title "OpenCode"
```

```applescript
display dialog "Delete the scratch folder?" buttons {"Cancel", "Delete"} default button "Cancel"
```

A dialog blocks until answered. Use it for confirmation only when the user is
watching.

### Clipboard

```applescript
set the clipboard to "text to copy"
```

```applescript
return the clipboard as text
```

Prefer `pbcopy`/`pbpaste` in shell when you only need clipboard text.

### Shortcuts

```applescript
do shell script "shortcuts run 'My Shortcut'"
```

List shortcuts first:

```sh
shortcuts list
```

### Window management (System Events)

```applescript
tell application "System Events"
  tell process "Safari"
    set position of window 1 to {0, 0}
    set size of window 1 to {1200, 800}
  end tell
end tell
```

### UI scripting (menu click and keystroke)

```applescript
tell application "System Events"
  tell process "Safari"
    click menu item "New Window" of menu "File" of menu bar 1
  end tell
end tell
```

```applescript
tell application "System Events"
  keystroke "s" using command down
end tell
```

### Open a System Settings pane

Use shell, not AppleScript:

```sh
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

### Sleep, restart, shut down

Confirm first. These are disruptive:

```applescript
tell application "System Events" to sleep
```

```applescript
tell application "System Events" to restart
```

```applescript
tell application "System Events" to shut down
```

## JXA fallback

If an app is better scripted with JavaScript for Automation, run it through
shell with `osascript -l JavaScript`. Prefer writing the script to a temp file
instead of fighting shell quoting:

```sh
osascript -l JavaScript -e 'Application("Finder").activate()'
```

## Common failures

| Error | Meaning | Fix |
|---|---|---|
| `-1743` | Automation denied | Enable the app in Privacy & Security → Automation |
| `-1728` | Object not found | The app's dictionary/name differs; inspect with `sdef` or use UI scripting |
| `-1719` | Invalid index/object | Re-check the window/element; the UI changed |
| `Accessibility permission denied` | System Events UI scripting blocked | Add `node` to Accessibility |
| Script hangs | A dialog is waiting | Answer it or cancel; avoid dialogs in unattended runs |

## Verification

- Return a value from the script (`return ...`) and inspect it.
- For UI changes, follow with `open-computer-use.get_app_state` or
  `macos-control.screenshot` and confirm the visible result.
- For file operations, verify with `ls`/`test -e` in shell.
