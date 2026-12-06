# Maintenance: skills and tools

## Cadence

- **Weekly, manually:** `python3 scripts/check_tools.py --write` and read
  `docs/TOOL_REPORT.md`. It is read-only; it never installs or edits the registry.
- **Monthly, manually:** review the report, decide status changes, then apply.
  Never apply changes while a render is running.
- **On demand:** a skill can be linked from `docs/CATALOG.md` with one symlink
  into an agent root (see `docs/AGENT_LINKS.md`).

## Status values

| Status | Meaning |
|---|---|
| `adopted` | In active use; linked into at least one agent or the studio. |
| `trial` | Promising but new, noisy, or not yet verified on our machine. |
| `watch` | Track releases; do not link yet. |
| `rejected` | Checked and deliberately not used; keep the reason in `notes`. |

## Promotion / replacement rules

1. Verify the repo directly: stars, last push, license, open issues. Do not
   trust a tweet, blog or README benchmark. Self-reported benchmarks are a
   claim, not evidence.
2. A very new repo with extreme star growth gets `trial`, not `adopted`, until
   it has been smoke-tested locally for at least a week.
3. MIT / Apache-2.0 may be vendored into this MIT repo with attribution.
   GPL / AGPL / unlicensed repos stay external: link the binary or skill, never
   copy source here.
4. Replace a tool only when it passes a real local task, not a benchmark table.
   Record what it replaces and what it does **not** replace in `notes`.
5. When replacing, keep the old entry as `rejected` or `watch` with the reason;
   do not silently delete history.

## Discovery sources

Check these periodically rather than trusting social-media lists:

1. `rust-unofficial/awesome-rust` — 61k stars, actively curated, CC0.
2. GitHub search:
   `topic:rust stars:>2000 pushed:>DATE`, plus `topic:image-processing` and
   `topic:3d`.
3. Hacker News Algolia API:
   `hn.algolia.com/api/v1/search_by_date?query=rust%20cli&tags=story`.

Social posts frequently cite repos with implausible star velocity or no repo at
all. Verify with `gh api repos/<owner>/<repo>` before adding anything.

## Known gaps

No pure-Rust CLI replaces yt-dlp at scale; the popular Tauri GUIs bundle
yt-dlp and ffmpeg, so they are wrappers, not replacements. No ≥2k-star Rust CLI
replaces sox or general ffmpeg audio processing. Keep using the incumbents for
those jobs and record the gap rather than adopting a wrapper.

## Current registry

`docs/TOOL_REGISTRY.json` is the data file; `docs/TOOL_REPORT.md` is generated
output. `scripts/check_tools.py` is the only checker — keep it read-only.
