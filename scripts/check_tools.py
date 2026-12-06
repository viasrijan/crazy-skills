#!/usr/bin/env python3
"""Read-only freshness check for the tool registry.

Usage:
  python3 scripts/check_tools.py            # print a report
  python3 scripts/check_tools.py --write    # also write docs/TOOL_REPORT.md

Uses the authenticated `gh` CLI. It never edits the registry or installs
anything: review happens manually, weekly; changes are applied monthly and
never during a render.
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "docs" / "TOOL_REGISTRY.json"
REPORT = ROOT / "docs" / "TOOL_REPORT.md"
STALE_DAYS = 180


def gh(*args: str) -> dict | list | None:
    try:
        r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None


def main() -> None:
    entries = json.loads(REGISTRY.read_text(encoding="utf-8-sig"))
    today = date.today()
    lines = [
        "# Tool registry report",
        "",
        f"Checked: {today.isoformat()} (read-only; registry unchanged)",
        "",
        "| Tool | Status | Stars (Δ) | Last push | Flag |",
        "|---|---|---|---|---|",
    ]
    for e in entries:
        d = gh(f"repos/{e['repo']}")
        if not isinstance(d, dict):
            lines.append(f"| {e['name']} | {e['status']} | — | — | LOOKUP FAILED |")
            continue
        stars = d.get("stargazers_count", 0)
        pushed = (d.get("pushed_at") or "")[:10]
        archived = d.get("archived", False)
        lic = (d.get("license") or {}).get("spdx_id") or "none"
        delta = stars - int(e.get("stars", stars))
        age = (today - date.fromisoformat(pushed)).days if pushed else 9999
        flags = []
        if archived:
            flags.append("ARCHIVED")
        if age > STALE_DAYS:
            flags.append(f"STALE {age}d")
        if lic != e.get("license"):
            flags.append(f"LICENSE {e.get('license')}->{lic}")
        if delta < 0:
            flags.append("STARS DOWN")
        if not flags:
            flags.append("ok")
        lines.append(
            f"| [{e['name']}](https://github.com/{e['repo']}) | {e['status']} | "
            f"{stars} ({delta:+d}) | {pushed} | {', '.join(flags)} |"
        )
    lines += [
        "",
        "Review weekly; apply changes monthly and only in a render-free window.",
        "GPL/AGPL entries are external tools only — never vendor them into this MIT repo.",
        "",
    ]
    text = "\n".join(lines)
    print(text)
    if "--write" in sys.argv:
        REPORT.write_text(text, encoding="utf-8")
        print(f"Wrote {REPORT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
