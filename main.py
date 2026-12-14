#!/usr/bin/env python3
"""Write one line: the honest excuse for missing a deadline.

The line was chosen with a pairwise-tournament writing process
(see honest-excuse-candidates.md). This program writes it to
/output/entry.txt, falling back to entry.txt beside this file if
/output is not writable.
"""

import os

ENTRY = (
    "Sorry — I opened it every morning, stared at the title for "
    "eleven minutes, felt productive, and closed it like I'd "
    "visited a sick relative."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
