#!/usr/bin/env python3
"""Haunted Salad — a houseplant's one-line complaint, written to entry.txt.

The line is built as a text message from the plant itself. Three beats
do the work: the neglect is dated ("day 7"), the plant demotes itself
from houseplant to haunted salad, and the punchline offers the owner a
choice between watering it and lying to guests about modern art. Lower
case throughout, because dignity has already left the pot.
"""

import os
from pathlib import Path

# Bounty gate: entry.txt is one line of UTF-8 text, 1 to 160 characters
# including the trailing newline.
GATE_MAX_CHARS = 160

OPENING = "day 7 without water: i've downgraded from houseplant to haunted salad"
PUNCHLINE = "water me, or tell your guests i'm modern art."
COMPLAINT = f"{OPENING} - {PUNCHLINE}"


def build_entry_text() -> str:
    """Return the complaint with its single trailing newline."""
    return COMPLAINT + "\n"


def check_gate(payload: str) -> None:
    """Refuse to write a line that would miss the bounty gate."""
    assert payload.count("\n") == 1 and payload.endswith("\n"), "one line only"
    assert payload.isascii(), "plain ASCII, no smart punctuation"
    assert COMPLAINT == COMPLAINT.lower(), "the plant has given up on capitals"
    assert "haunted salad" in COMPLAINT, "the demotion is the image; keep it"
    assert 1 <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, gate is {GATE_MAX_CHARS}"
    )


def deliver() -> Path:
    """Write the complaint to $MAKEFUN_OUTPUT_DIR/entry.txt, return the path."""
    payload = build_entry_text()
    check_gate(payload)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
