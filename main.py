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


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: the excuse is empty", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: the excuse must be a single line", file=sys.stderr)
        return 1
    # The gate counts UTF-8 bytes, not characters: the em-dash is 3 bytes,
    # so measure the encoded form, not len(text).
    size = len(text.encode("utf-8"))
    if size > MAX_CHARS:
        print(
            f"error: the excuse is {size} bytes, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read the file back: the grader scores exactly what landed on disk,
    # so a short or garbled write must fail loudly here, not silently there.
    with open(target, "r", encoding="utf-8") as fh:
        if fh.read() != text:
            print(
                "error: written entry does not match the excuse",
                file=sys.stderr,
            )
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
