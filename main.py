#!/usr/bin/env python3
"""Entry program for the make.fun bounty
'Your Session Has Expired: The One-Line Version That Hurts'
(u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

Standard library only: the grading environment installs nothing before
running, so this program simply writes the entry line to
entry.txt in the output directory. The text is fixed, so every run
produces byte-identical output.
"""
import os

LINE = "Your session has expired. The tab you opened in 2021 just closed itself, taking your password, your place in the queue, and your faith in 'Remember me' with it."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_NAME = "entry.txt"


def main():
    # The gate accepts 1..199 characters; guard the fixed text so the
    # entry can never silently go invalid if the line is edited.
    # No trailing newline: the file holds exactly the one line.
    assert 1 <= len(LINE) <= 199, "entry line out of range"
    assert "\n" not in LINE
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, OUT_NAME), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
