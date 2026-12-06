# Externally linked skill packs

These are trusted, popular packs that are **not copied** into this MIT repo:
two have no license file at their root, and one has ~27 MB of assets. They are
cloned locally on the T5 and linked into agents from here. This file is the
registry — the repo remains the sorting/linking authority.

| Pack | Repo | Stars | License | Local path | Why linked |
|---|---|---|---|---|---|
| Forma | `wrong-nebula/forma` | 10.6k | GPL-3.0 | `../forma` | Trial: headless Rust geometry/CAD kernel, linked as a skill only — never vendored (GPL) |
| Remotion | `remotion-dev/skills` | 8.9k | none at root | `../remotion-skills/skills` | Official, version 4.0.548 matches the installed renderer |
| Vercel web | `vercel-labs/agent-skills` | 35.5k | none at root | `../web-skills/skills` | Official React/Next/Vercel guidance |
| PixelFX | `patch-gg/pixelfx` | 11.5k | MIT | `../pixelfx-skills/skills` | 27 MB of effect assets |

Paths are relative to this repo's root. Verify with `git log -1` in each clone
before linking. Do not edit these clones — upstream updates come from `git pull`.
