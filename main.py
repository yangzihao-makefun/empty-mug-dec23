#!/usr/bin/env python3
"""One text: an empty mug begs for a 3 p.m. refill.

Empty since nine, watching the water bottle get ideas.
The mug texts like a neglected partner: lowercase, a
little wounded, and threatening to involve the kettle.
"""

import os

LIMIT = 160
LINE = ("hi it's me, your mug. it's 3pm, i've been empty since "
        "9, and the water bottle is getting ideas. refill me "
        "before i start texting the kettle.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 23: lowercase wounded tone kept; the
# kettle threat is the closer, output unchanged.
# Tested Dec 23: entry.txt is 140 characters, inside the 160 cap.
