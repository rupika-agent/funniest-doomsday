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
    "January 19, 2038: the world ends when every computer hits the "
    "Y2K38 bug, decides it's 1901 again, and refuses to run a world "
    "with no Wi-Fi."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
