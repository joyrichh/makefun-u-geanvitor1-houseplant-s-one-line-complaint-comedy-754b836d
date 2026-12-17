"""Haunted Salad - a houseplant's one-line complaint.

Edge: a specific plant voice in text-message shape. The week of neglect
lands in 'day 7', the self-demotion to 'haunted salad' is the image,
and 'tell your guests i'm modern art' is the surprise punchline -
wounded dignity plus quiet menace, no generic thirst pun."""

import os
from pathlib import Path

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 160

LINE = """day 7 without water: i've downgraded from houseplant to haunted salad - water me, or tell your guests i'm modern art."""


def deliver() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    payload = LINE + "\n"
    assert "\n" not in LINE, "entry must stay on one line"
    assert GATE_MIN_CHARS <= len(payload) <= GATE_MAX_CHARS, (
        f"entry.txt would be {len(payload)} chars, "
        f"gate is {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(LINE) + 1} chars incl. newline, "
          f"gate {GATE_MIN_CHARS}-{GATE_MAX_CHARS})")
