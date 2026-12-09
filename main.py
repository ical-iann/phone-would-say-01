"""The Funniest Thing Your Phone Would Say — one-line entry.

Writes a single line, in the phone's voice, to /output/entry.txt.
Deterministic: no network, no randomness, no clock.
"""

import os

ENTRY = (
    "I've seen your screen time, your 3 a.m. searches, and 47,000 "
    "screenshots you'll never open again — I don't need a new battery, "
    "I need witness protection."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
