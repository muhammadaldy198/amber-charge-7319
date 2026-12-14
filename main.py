"""make.fun entry: what your phone battery really thinks of you."""

import os
from pathlib import Path

LINE = "I'm at 3% and you just opened Battery Settings to find out who did this."

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(path=None):
    """Write LINE to path (default $ENTRY_OUTPUT or /output/entry.txt)."""
    out = Path(path or os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(write_entry())
