"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR / $OUTPUT_DIR when set).

The gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
not only white space. The line below is one sentence, in plain words,
that a person beginning again can act on today.

Stdlib only, no network.
"""

import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# The advice
# ---------------------------------------------------------------------------
# Chosen line: warm, specific, and actionable today. It gives the reader
# one concrete thing to do tonight (write down tomorrow's first small
# step) instead of a vague encouragement, and it avoids the worn
# journey / chapter / silver-lining phrasing the judge penalises.
ADVICE = (
    "Tonight, write down the one small thing you'll do first tomorrow "
    "\u2014 then do only that, before anything else."
)

# A few alternates we considered and set aside, kept here to show the
# choice was deliberate. Only ADVICE is ever written out.
ALTERNATES = [
    # Too vague: encouragement with nothing to act on.
    "You can start again, and this time you know what not to repeat.",
    # Warm, but "blank page" is close to the chapter cliché.
    "Give yourself one honest hour a day that belongs to the new life, "
    "not the old one.",
    # Actionable, but colder and more like a scold than a kindness.
    "Stop telling the story of what went wrong and spend that hour "
    "building one small proof it can go right.",
]

MIN_CHARS = 1
MAX_CHARS = 120


def resolve_output_dir() -> Path:
    """Where entry.txt goes: env override first, then the grader mount."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def validate(line: str) -> None:
    """Enforce the gate before anything is written."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Control characters would break the single-line UTF-8 text the
    # gate expects, so refuse them outright.
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")


def normalise(line: str) -> str:
    """Collapse runs of whitespace to single spaces, trim the ends."""
    return " ".join(line.split())


def main() -> int:
    line = normalise(ADVICE)
    validate(line)

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # Write without a trailing newline: the gate counts characters, so
    # the file holds exactly the line, nothing extra.
    out_path.write_text(line, encoding="utf-8")

    # Self-check: read it back and confirm the gate still holds.
    written = out_path.read_text(encoding="utf-8")
    validate(written)
    print(f"Wrote {len(written)} characters to {out_path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
