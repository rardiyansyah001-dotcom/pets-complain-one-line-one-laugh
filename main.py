#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh (v3 clean-room rebuild).

Writes a single one-line complaint in a dog's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt. One line, 1-140 chars, UTF-8,
trailing newline. Only chmods the file it creates.
"""

import os
import sys

LINE = "You spent six months teaching me the doorbell means a visitor, and now you act personally betrayed every single time I believe you."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
