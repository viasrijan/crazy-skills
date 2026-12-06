# Agent links

This repo is the single source of truth for skills. Agents do not hold their
own copies: each linked entry is a symlink back to a folder here, or to one of
the externally linked packs in `docs/EXTERNAL_SKILLS.md`.

| Agent | Skill root | Linked set |
|---|---|---|
| OpenCode | `~/.config/opencode/skills` | 76 links: Core workflow/quality/review/security, video, macOS, design, the game-dev router plus core game disciplines, Remotion, Vercel web, PixelFX |
| FreeMilk | `~/Library/Application Support/FreeMilk/PCSkills` | 14 links + its 3 app skills (`browser-use`, `computer-use`, `reverse-engineer-anything`) |
| Antigravity | `~/.gemini/config/skills` | 14 links (same small set as FreeMilk) |

The full 266-skill catalog remains in `docs/CATALOG.md` / `docs/CATALOG.json`.
Install more on demand with `scripts/install.ps1 --pick <name>` on Windows or by
adding a symlink from the relevant agent root to `skills/<group>/<name>` here.

Backups of the previous skill folders are suffixed `.bak-2026-12-06` in each
agent's config directory. External pack clones live next to this repo on the
T5 and are never edited locally.
