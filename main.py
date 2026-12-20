#!/usr/bin/env python3
"""The funniest text your dog would send you, as a one-line entry.

A dog does not experience "in a minute" the way a human does. To the
dog, that minute is an era: it ages, it witnesses history, and the
ball stays where the promise was made. The last clause is the evidence.
"""

import os

LINE = (
    "You said 'in a minute' 400 years ago. I've aged. I've seen "
    "things. The ball is still by the door."
)


def output_path():
    """Return /output/entry.txt when /output is usable, else a local file."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
