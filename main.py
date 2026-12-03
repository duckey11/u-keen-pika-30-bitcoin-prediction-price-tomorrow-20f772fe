#!/usr/bin/env python3
"""Bitcoin price prediction for tomorrow's close (4 Dec 2026). Stdlib only."""

import os

ENTRY_TEXT = (
    "Bitcoin closes tomorrow at $56,000. Today's 11% crash to $52,000, "
    "lowest since Aug 2024, was panic over post-quantum warnings, not "
    "on-chain damage, and buyers stepped in at $52k. Relief bounce, "
    "capped by $60k resistance. Wrong if it closes below $52,000; "
    "range $54,000-$58,000."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    created = False
    if not os.path.isdir(OUT_DIR):
        os.mkdir(OUT_DIR)
        created = True
    if created:
        os.chmod(OUT_DIR, 0o755)
    data = ENTRY_TEXT.encode("utf-8")
    fd = os.open(OUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
