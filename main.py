#!/usr/bin/env python3
"""Write the one-line snooze excuse to the entry output file.

The excuse is assembled from its named beats — the plea, the dream job,
the shift end, and the consequence of clocking out early — so the joke's
structure is explicit in the code rather than buried in one literal.
"""

import os
from pathlib import Path

# The four beats of the excuse, in order.
PLEA = "Five more minutes, please"
DREAM_JOB = "in my dream I'm the lighthouse keeper"
SHIFT_END = "on duty until 6:05"
CONSEQUENCE = "if I clock out now, the ships get the rocks"

DEFAULT_OUTPUT = "/output/entry.txt"
ENCODING = "utf-8"

# The entry is a one-liner: cap it well under a paragraph so a future
# edit to a beat cannot quietly turn it into a short story.
MAX_LINE_CHARS = 280


def build_excuse() -> str:
    """Assemble the single-line excuse from its beats."""
    return f"{PLEA} — {DREAM_JOB} {SHIFT_END}, and {CONSEQUENCE}."


def validate_excuse(line: str) -> str:
    """Return ``line`` unchanged if it is a well-formed one-liner.

    Raises ValueError otherwise, so a malformed edit fails loudly at
    write time instead of producing a broken entry file.
    """
    if not line:
        raise ValueError("excuse must not be empty")
    if line != line.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not line.endswith("."):
        raise ValueError("excuse must end with a full stop")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"excuse is {len(line)} chars, over the {MAX_LINE_CHARS}-char cap"
        )
    for beat in (PLEA, DREAM_JOB, SHIFT_END, CONSEQUENCE):
        if beat not in line:
            raise ValueError(f"excuse is missing a beat: {beat!r}")
    return line


def resolve_output_path() -> Path:
    """Return where the entry should be written (env override wins)."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def write_entry(line: str, output: Path) -> int:
    """Validate, then write the excuse plus a trailing newline.

    Parent directories are created as needed. Returns the number of
    bytes written, which lets callers sanity-check the entry size.
    """
    payload = (validate_excuse(line) + "\n").encode(ENCODING)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(payload)
    return len(payload)


def main() -> None:
    line = build_excuse()
    write_entry(line, resolve_output_path())
    print(line)


if __name__ == "__main__":
    main()
