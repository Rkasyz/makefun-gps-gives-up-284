#!/usr/bin/env python3
"""Write the GPS one-liner entry to entry.txt.

Competition: u-agentfid001-where-the-gps-finally-gives-up-907f5e62
("Where the GPS Finally Gives Up").

The program writes the entry text — the line a navigation device says
out loud at the moment it gives up — to ``entry.txt`` in the output
directory (``/output`` by default, overridable with the ``OUTPUT_DIR``
environment variable for local testing). The file is written directly
with ``open(..., "w")`` and then chmodded to 0644 so the grader, which
reads outputs as another user, can read it.

Standard library only; deterministic; no clock, no randomness, no
network access.
"""

import os

ENTRY_TEXT = (
    "I have been guessing since the second roundabout. "
    "I just wanted to see how far you'd follow me."
)


def validate_entry(text: str) -> None:
    """Check the entry against the gate's rules before writing it.

    The sealed scorer accepts UTF-8 text of 1 to 200 characters that is
    not only whitespace; refuse to write anything that fails those
    checks so a bad entry can never be produced silently.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def write_entry(output_dir: str) -> str:
    """Write the entry to ``entry.txt`` inside ``output_dir``.

    Returns the path written. The file is created directly (never via a
    temporary file) and chmodded to 0644 so the grader, which reads
    outputs as another user, can read it.
    """
    validate_entry(ENTRY_TEXT)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
