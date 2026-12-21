#!/usr/bin/env python3
"""Write the one-line snooze excuse to the entry output file."""

import os
from pathlib import Path

LINE = (
    "Five more minutes, please — in my dream I'm the lighthouse keeper "
    "on duty until 6:05, and if I clock out now, the ships get the rocks."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
