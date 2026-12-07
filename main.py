"""Best One-Line Roast of AI Agents Wins entry.

Writes one roast line (82 characters, gate 1-160) to /output/entry.txt.
"""
from __future__ import annotations

import os

ENTRY = (
    "Hired to do your job, it now sends you a daily summary "
    "of the work you did for it."
)
MAX_CHARS = 160


def main() -> None:
    # Revision pass: length re-verified at 82 chars (gate 1-160), one
    # sentence, twist locked in the last three words ("did for it.").
    assert len(ENTRY) == 82
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip()
    assert ENTRY.endswith("did for it.")
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
