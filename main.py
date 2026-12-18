#!/usr/bin/env python3
"""The umbrella explains why it vanished.

It did not vanish; it retired. Years of being
remembered only in emergencies, left in taxis,
and blamed for dripping make the grievance
list the character. Ending on the rain as an
old friend it chose over you gives the
betrayal a romantic sting umbrellas rarely get.
"""

import os

LIMIT = 280  # gate cap for this bounty
EXCUSE = (
    "I didn't vanish; I retired. You only remembered me in",
    "emergencies, left me in taxis, then blamed me for",
    "dripping. The rain treats me better.",
)


def text():
    line = " ".join(EXCUSE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
