"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting (v2).

Writes one line (at most 200 characters) to the output directory as
entry.txt: the excuse for skipping a pointless work meeting. The joke is
a single concrete scene, told flat: the writer joined the wrong meeting
by mistake, found it had snacks and no agenda, and decided to stay
there instead. No wifi, no cat, no dentist, no "quick sync" -- a fresh
angle: the wrong meeting turned out to be the better one.
"""

import os
import sys

LINE = (
    "Can't make it \u2014 I joined the wrong meeting, it had snacks and "
    "no agenda, and I've decided to stay there."
)

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def output_dir() -> str:
    """The directory the grader reads the entry from (/output by default)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def fits_gate(text: str) -> bool:
    """True when the line clears the gate the grader measures in bytes."""
    return len(text.encode("utf-8")) <= MAX_CHARS


def place_entry(text: str, target: str) -> bool:
    """Write the line, then read it back and confirm nothing drifted."""
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, "r", encoding="utf-8") as handle:
        return handle.read() == text


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: the excuse is empty", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: the excuse must be a single line", file=sys.stderr)
        return 1
    if not fits_gate(text):
        print(
            f"error: the excuse is {len(text.encode('utf-8'))} bytes, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, OUTPUT_NAME)
    if not place_entry(text, target):
        print("error: written entry does not match the excuse", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
