#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one line in a dog's voice, airing a grievance about its human,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a dog calls out the fake throw -- the human pretends to launch
the ball, the dog sprints after nothing, and the human acts like the dog
is the fool. Scene-first, one concrete held image (the ball that never
left the hand), laugh lands on the last words.
"""

import os
import stat

LINE = "He fakes the throw, I sprint after a ball that never left his hand, and somehow I'm the idiot?"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
