#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to entry.txt.

Drafting notes (candidates considered, then revised twice):
  1. "[Name], saw [trigger] - [benefit]?"            -- clean, but benefit vague.
  2. "[Name], [peer] got [result] - [company] next?" -- proof, but stat unverifiable.
  3. "[Name], idea for [company] after [trigger]"    -- no spam, but no reason to open.
  4. "[Name], how are you handling [pain]?"           -- conversational, survey-like.
  5. "[outcome] for [company] in [timeframe]?"        -- specific, reads as a sales claim.
  6. "[Name], noticed [problem] - fix in [time]?"     -- urgent, but overpromises speed.
Revision 1 dropped fake stats and vague "idea" hooks. Revision 2 kept the
urgent, verifiable observation and swapped the time promise for a concrete,
ready-made fix the recipient can simply say yes to. Three obvious slots,
example follows the formula slot-for-slot.
"""

import os
from pathlib import Path

TEXT = (
    "Formula: [Name], noticed [problem] \u2014 want [specific fix]?\n"
    "Example: Priya, noticed three broken checkout links at Northwind "
    "\u2014 want the patched URLs?"
)


def main() -> None:
    words = TEXT.split()
    assert len(words) < 40, f"entry must be under 40 words, got {len(words)}"
    assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")

    readback = entry_path.read_text(encoding="utf-8")
    assert readback == TEXT, "readback does not match entry text"
    print(f"wrote {entry_path}: {len(words)} words, {len(TEXT)} chars")
    print(readback)


if __name__ == "__main__":
    main()
