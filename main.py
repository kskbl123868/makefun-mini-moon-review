#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt."""

import os
from pathlib import Path

# Second-person, one concrete Moon-only detail (a flag left to bleach
# in airless dust), and a sting in the closing clause.
LINE = (
    "Four billion years I pulled your tides; you visited once, "
    "left a flag to bleach in my dust, and never called again."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")


def main() -> None:
    validate(LINE)

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

    written = out.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("read-back verification failed")
    print(f"wrote {len(written)} characters to {out}: {written}")


if __name__ == "__main__":
    main()
