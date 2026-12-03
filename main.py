#!/usr/bin/env python3
"""Funniest Doomsday Prediction entry for make.fun.

Writes one line to /output/entry.txt: the day the world ends, plus a
short funny reason. The date and the reason are one idea: January 19,
2038 is the day 32-bit Unix clocks roll over (the Y2K38 bug), so the
joke is built on that exact date.

Deterministic: no input, no randomness, no time, no network.
"""

import os

ENTRY = (
    "January 19, 2038: the Y2K38 bug sends every computer back to "
    "1901, where, finding no Wi-Fi, they politely end the world "
    "rather than live offline."
)


def main() -> None:
    # Gate self-check (mirrors the kit gate): one line, 1-200 chars,
    # and the doomsday date must be present in the line.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "January 19, 2038" in ENTRY, "entry must name the doomsday date"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
