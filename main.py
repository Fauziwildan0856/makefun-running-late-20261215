#!/usr/bin/env python3
"""The Last Duck's Citation — one-line running-late entry.

Premise (artifact-first): the joke is not the delay itself but the
paperwork it generates. A crossing guard formally logs 23 ducks as a
traffic obstruction, and the narrator is detained not by the ducks
but by having to sign the last duck's citation as its legal witness.
The tally (23), the official category (traffic obstruction), and the
signature-as-witness consequence escalate in three beats, with the
largest laugh landing in the final clause.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I was late because the crossing guard logged 23 ducks as a "
    "traffic obstruction, then made me sign the last duck's citation "
    "as its legal witness."
)

KEY_ARTIFACTS = (
    "crossing guard logged 23 ducks",
    "traffic obstruction",
    "sign the last duck's citation as its legal witness",
)

MIN_CHARS = 1
MAX_CHARS = 200


def verify(text: str) -> None:
    """Raise ValueError if the entry breaks any gate rule."""
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces only")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-200 chars")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    position = -1
    for artifact in KEY_ARTIFACTS:
        found = text.find(artifact, position + 1)
        if found < 0:
            raise ValueError(f"missing or out-of-order artifact: {artifact!r}")
        position = found


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and verify exactly what the grader will see.
    raw = entry_path.read_bytes()
    decoded = raw.decode("utf-8")  # raises on invalid UTF-8
    if not decoded.endswith("\n") or decoded.count("\n") != 1:
        raise ValueError("entry.txt must contain exactly one line")
    verify(decoded.rstrip("\n"))
    if decoded.rstrip("\n") != ENTRY:
        raise ValueError("read-back entry differs from ENTRY")
    print(f"OK: wrote {len(ENTRY)} chars to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
