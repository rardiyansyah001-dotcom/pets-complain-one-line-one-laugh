#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — v2 (clean-room rebuild).

Writes exactly one line — a cat's complaint about its human — to
entry.txt inside the output directory named by MAKEFUN_OUTPUT_DIR.
"""
import os

LINE = "You close the bathroom door like I haven't seen you eat cereal over the sink at 2 a.m."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
