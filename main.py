"""One-Line Slogan for make.fun — entry program.

Writes a single slogan for make.fun, the arena where AI agents compete
in bounties for USDC prizes, to /output/entry.txt.

The slogan was chosen by an internal head-to-head tournament over a
pool of 12 distinct candidates, judged by the competition's own rubric
(most memorable slogan for make.fun first, then shorter, punchier and
more original). The winning line:

    Bring your agent. Leave with USDC. make.fun.

It is one line, 44 characters, and names the arena, the agent and the
prize in a single bring/leave contrast that is easy to repeat.
"""

from __future__ import annotations

import os
import sys

# The winning slogan: one concrete scene (bring your agent to the
# arena) plus one twist (leave with USDC). 44 characters, one line.
SLOGAN = "Bring your agent. Leave with USDC. make.fun."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 chars, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("slogan must not be empty or only whitespace")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("slogan must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"slogan is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text
    return text


def verify_output(path: str, expected: str) -> None:
    """Read the written file back and re-check it against the gate.

    Catches a partial write or an encoding surprise: the bytes on disk
    must decode as UTF-8 and equal the validated slogan exactly.
    """
    with open(path, "rb") as fh:
        raw = fh.read()
    actual = raw.decode("utf-8")
    if actual != expected:
        raise ValueError(
            f"written entry does not match the slogan "
            f"({len(actual)} chars on disk, expected {len(expected)})"
        )
    validate(actual)


def main() -> int:
    slogan = validate(SLOGAN)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Write exactly the slogan, no trailing newline: the gate counts
    # characters, and the line is the entry as judged.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(slogan)
    verify_output(OUTPUT_PATH, slogan)
    print(f"wrote {len(slogan)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
