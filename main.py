#!/usr/bin/env python3
"""Entry point for the "Today's News in One Image" make.fun entry.

The front page is drawn ahead of time by draw.py and shipped in this
repository as front-page.png. At grade time the repository is read-only
and there is no network, so this program — pure Python standard library —
simply copies the shipped PNG into the output directory as entry.png.
"""

import os
import sys

OUTPUT_NAME = "entry.png"
SOURCE_NAME = "front-page.png"


def find_source():
    """Locate front-page.png next to this file (or in the bot dir)."""
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        candidate = os.path.join(bot_dir, SOURCE_NAME)
        if os.path.isfile(candidate):
            return candidate
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def main():
    src = find_source()
    with open(src, "rb") as fh:
        data = fh.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, OUTPUT_NAME)
    # Write to a fresh temp file, then move it into place so the output
    # is never a partially overwritten stale file, and fix its mode.
    tmp = dst + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
