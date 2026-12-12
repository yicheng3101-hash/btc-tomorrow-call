#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

The bounty asks for one sentence (1-160 characters): an exact BTC/USD
closing-price call for tomorrow and the single catalyst behind it. The
call below puts the close just above the reclaimed $50,000 level, with
spot ETF inflows chasing the breakout as the catalyst and the Fed's
25bp hike as context — a definite level, direction and driver, with no
hedging.

Output contract (kit RULES.txt): write the sentence as UTF-8 to
``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``
when that variable is unset or empty. No trailing newline, so the file
is byte-for-byte the sentence itself. Standard library only and fully
deterministic: every run writes identical bytes.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes tomorrow at $51,200 as spot ETF inflows chase "
    "the $50,000 breakout after the Fed's 25bp rate hike."
)

MAX_CHARS = 160  # gate cap from RULES.txt


def validate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would refuse."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes directly: no newline translation, no added terminator.
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
