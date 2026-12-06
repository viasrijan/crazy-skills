---
name: macos-hands-free
description: Use when operating the Mac hands-free with Hex voice dictation plus the macOS control MCPs — dictating commands into OpenCode, confirming risky actions aloud, using Annotate screen recordings, and chaining voice input to open-computer-use, macos-control, applescript, or shell actions.
---

# Hands-free macOS control

The loop is: **speak → Hex transcribes → OpenCode acts → verify**. Hex runs
locally and pastes into the focused app; the control MCPs do the acting.

## Dictate into OpenCode

1. Click the OpenCode prompt box so it has focus.
2. Hold **Option**, speak, release.
3. Hex transcribes on-device and pastes at the cursor.
4. Press Return (or let OpenCode submit, depending on your setup).

If the text lands in the wrong app, focus OpenCode first. Check with:

```sh
hex status
```

Useful CLI:

```sh
hex dictation toggle          # start/stop without holding Option
hex dictation start --print   # record, print transcript to stdout
hex paste-last                # re-paste the last dictation (⌥⇧V)
hex transcribe file.m4a       # transcribe an audio/video file
```

## Voice → action patterns

Say what you want, not the tool calls:

- "Open Safari and go to opencode.ai."
- "Take a screenshot and tell me what's on screen."
- "Click the Save button in TextEdit."
- "Turn on dark mode."
- "What's the battery level?"
- "Find the file I downloaded today and reveal it in Finder."
- "Read the text in the frontmost window."

The agent chooses `open-computer-use` for semantic UI, `macos-control` for
screens/OCR/coordinates, `applescript` for scriptable apps, or shell for system
state.

## Confirmation rules

Voice is ambiguous, so confirm before anything irreversible or externally
visible:

- sending messages or email
- deleting files or clearing data
- purchases, approvals, uploads
- shutdown, restart, logout
- changing security or privacy settings
- installing or removing software

Read the action back in one sentence and wait for a clear "yes". For a spoken
confirmation, `applescript` can show a dialog, but a typed confirmation in
OpenCode is safer.

## Annotate (screen + voice → OpenCode)

If Hex's Annotate is enabled, **⌥⇧S** records the screen while you draw and talk.
Stopping writes a bundle (video, ink, word-timed transcript) and routes it to an
OpenCode session. This is the best way to explain a UI bug or a desired change
hands-free.

```sh
hex annotate start | stop | status
hex annotate list
hex annotate route latest
hex annotate send latest --to ses_...
```

## Spoken replies

Hex provides voice **input**. It does not speak OpenCode's replies. If you want a
full conversation loop, install a TTS-capable MCP (for example a voice-interface
MCP) or use macOS `say` for short confirmations:

```sh
say "Done"
```

## Permissions

Voice input needs Microphone permission for Hex. Control needs Accessibility,
Screen Recording, and Automation for the helper binaries — see the
`macos-permissions` skill for exact paths and panes.

## Failure modes

| Symptom | Fix |
|---|---|
| Dictation pastes nowhere | Focus the target field; check `hex status` |
| Hex not running | `hex start` |
| Wrong app receives text | Focus OpenCode first, or use `hex dictation start --print` |
| Action needs a permission | Follow `macos-permissions` |
| Agent misheard a name | Add it to Hex Vocabulary, then repeat |
| Destructive command spoken | Stop; require typed confirmation |
