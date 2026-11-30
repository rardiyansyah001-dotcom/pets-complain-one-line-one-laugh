#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes one line, and nothing else, to entry.txt under the output
directory. No trailing newline, no randomness, no network, no clock.
The line is a dog complaining about its human, in the dog's voice.
"""

import os
from pathlib import Path

LINE = "He says 'who wants to go to the vet' in the same voice as 'who wants a treat', and I fell for it twice."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
