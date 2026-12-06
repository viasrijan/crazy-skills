---
name: macos-system
description: Use when administering macOS from OpenCode's shell — system information, processes, disk space, network, power, displays, audio, clipboard, screenshots, Shortcuts CLI, defaults, launch agents, software updates, file permissions, and safe diagnostics. Covers when to use shell instead of AppleScript or the UI MCPs.
---

# macOS system control (shell)

OpenCode's shell is the fastest way to inspect and change system state. Use
AppleScript for app-level automation and `open-computer-use`/`macos-control` for
UI actions; use shell for everything below.

## Safety first

- **Never run `sudo` without asking.** The user must approve admin actions.
- **No destructive commands without confirmation**: `rm -rf`, `diskutil erase*`,
  `dd`, `shutdown`, `reboot`, `kill -9`, `launchctl bootout`, `chmod -R`,
  `chown -R`, `defaults delete`.
- Prefer `trash` over `rm` when available; otherwise move to `~/.Trash`.
- Read the command's effect before running it; quote paths.
- Do not disable security features (SIP, firewall, FileVault, TCC) unless the
  user explicitly asks.

## System information

```sh
sw_vers
uname -m
system_profiler SPSoftwareDataType SPHardwareDataType
sysctl -n machdep.cpu.brand_string
uptime
who
last -5
```

## Processes

```sh
ps aux | head -n 20
pgrep -fl "AppName"
top -l 1 -n 10 -o cpu
lsof -i :3000
```

Kill only after identifying the process:

```sh
kill <pid>          # graceful
kill -9 <pid>       # last resort, confirm
```

Launch agents and daemons:

```sh
launchctl list | head -n 40
launchctl print gui/$(id -u)/com.example.agent
```

## Disk

```sh
df -h
du -sh ~/Downloads ~/Library/Caches 2>/dev/null
diskutil list
diskutil info /
tmutil listlocalsnapshots /
```

Do not delete caches or snapshots without explaining the impact.

## Network

```sh
networksetup -listallnetworkservices
ifconfig
scutil --dns
route -n get default
ping -c 3 1.1.1.1
dig example.com +short
curl -I https://example.com
lsof -i -P | grep LISTEN
```

## Power

```sh
pmset -g
pmset -g assertions
caffeinate -u -t 300      # keep awake 5 minutes
```

Sleep/restart/shutdown are disruptive — confirm first:

```sh
pmset sleepnow
sudo shutdown -r now
sudo shutdown -h now
```

## Displays

```sh
system_profiler SPDisplaysDataType
```

If `displayplacer` is installed:

```sh
displayplacer list
displayplacer "id:<id> res:1920x1080 scaling:on origin:(0,0) degree:0"
```

## Audio

```sh
osascript -e 'set volume output volume 50'
osascript -e 'output volume of (get volume settings)'
```

If `SwitchAudioSource` is installed:

```sh
SwitchAudioSource -c
SwitchAudioSource -s "MacBook Pro Speakers"
```

## Clipboard

```sh
pbpaste
printf 'text' | pbcopy
```

Do not overwrite the clipboard without asking.

## Screenshots

```sh
screencapture -x /tmp/screen.png          # whole screen, no sound
screencapture -i /tmp/selection.png       # interactive selection
screencapture -l$(osascript -e 'tell app "Safari" to id of window 1') /tmp/window.png
```

## Shortcuts CLI

```sh
shortcuts list
shortcuts run "My Shortcut"
echo "input" | shortcuts run "My Shortcut"
shortcuts view "My Shortcut"
```

## Defaults (preferences)

```sh
defaults read com.apple.dock
defaults read com.apple.finder AppleShowAllFiles
defaults write com.apple.finder AppleShowAllFiles -bool true
killall Finder
```

`defaults` changes are cached; `killall cfprefsd` may be needed, and it can
disrupt apps. Confirm before writing.

## Files and search

```sh
ls -la
find ~/Downloads -name "*.zip" -mtime -7
mdfind "kind:pdf invoice"
open .
open -a "Google Chrome" https://example.com
xattr -l file
chmod 644 file
```

## Notifications

```sh
osascript -e 'display notification "Done" with title "OpenCode"'
```

## Software updates

```sh
softwareupdate -l
brew update
brew outdated
```

Installing updates or packages changes the system; ask first.

## Window management

Shell cannot move windows directly. Use AppleScript:

```sh
osascript -e 'tell application "System Events" to tell process "Safari" to set position of window 1 to {0,0}'
```

Or use `open-computer-use` for accessibility-driven window actions.

## Verification

- Check exit codes: `command; echo $?`.
- Re-read state after a change (`df -h`, `pmset -g`, `ps`, `defaults read`).
- For network changes, verify with `curl`/`ping` and `scutil --dns`.
- For file changes, verify with `ls -l` or `test -e`.
