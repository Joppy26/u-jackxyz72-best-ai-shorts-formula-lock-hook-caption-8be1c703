#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes the formula (hook lock, caption system, retention beat map,
tool chain, beat-by-beat application to the example Short, series
carry-over) to /output/entry.txt. Deterministic: the entry is a
constant string, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "0-2s alarm 06:00, wallet up. 'My AI made money while I slept.' "
    "Loop: 'a trade failed.' "
    "word-by-word Montserrat Bold, bottom; yellow=money/time. "
    "0 alarm,2 balance,6 02:00,12 03:30,18 05:00,22 fail,26 balance,"
    "29 tomorrow? "
    "ChatGPT,11Labs,CapCut,9:16/30fps. "
    "Same frame+caps, new loop"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
