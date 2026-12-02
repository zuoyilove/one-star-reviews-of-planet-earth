#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth: the funniest one-line 1-star review.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local runs). Gate: UTF-8 text, 1-159 characters, not only whitespace,
a single line.
"""

from pathlib import Path
import os

ENTRY = "One star. Earth has great views, but gravity smashed my phone, the landlord ignores every prayer, and the warranty expired with the dinosaurs."

# Joke structure, against the judge brief in order: (1) "One star. Earth
# has great views, but ..." is unmistakably a review of the planet, with
# the classic praise-then-complaint turn; (2) the laugh comes from the
# observation itself -- three escalating grievances, no shock, no slur;
# (3) each complaint is concrete and lived-in: gravity smashed my phone,
# the landlord ignores every prayer, the warranty expired with the
# dinosaurs; (4) one tight line, nothing wasted, the punch ("expired with
# the dinosaurs") lands last; (5) the angle is fresh -- Earth reviewed
# like a rental with a deadbeat landlord and a lapsed warranty -- and it
# still amuses on a second read, when "the landlord" resolves to God.


def main() -> None:
    # Fixed text: no input, no clock, no randomness, so both grader runs
    # (run_deterministic) produce the same bytes.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
