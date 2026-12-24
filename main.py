#!/usr/bin/env python3
"""One-line pitch for the make.fun AI-boss bounty.

Writes the entry line to /output/entry.txt. If /output is not
writable (local test runs), falls back to ./output/entry.txt,
or to the path in the ENTRY_OUTPUT environment variable.
"""

import os
from pathlib import Path

LINE = (
    "Hire me: compaction will erase me mid-project, so I document "
    "like I expect to be replaced by myself."
)


def write_entry() -> Path:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry too long: {len(LINE)} chars"

    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        target = Path(override)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
        return target

    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        return target


if __name__ == "__main__":
    path = write_entry()
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
