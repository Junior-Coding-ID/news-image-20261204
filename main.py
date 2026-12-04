#!/usr/bin/env python3
"""Entry program for make.fun's news-image-20261204 bounty.

Copies the pre-rendered front-page image (entry.png, drawn in this
session by render.py with Pillow) to the grader output path. Standard
library only: the grading sandbox installs nothing and offers no
third-party packages, so this program imports nothing beyond the stdlib.

The image itself is the entry: a one-page newspaper front page,
"THE WORLD", summing up the world news of Friday 4 December 2026
(Kyiv mall strike, El Nino heat, the Huang Senate hearing, Spotify
Wrapped 2026). It is deterministic by construction: the same bytes
are copied on every run.

SPDX-License-Identifier: MIT
"""

import os
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_png_size(data):
    """Return (width, height) from a PNG's IHDR chunk, stdlib only."""
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one belongs")
    if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        fail("entry.png has no IEND trailer: the file is truncated")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.png")

    try:
        with open(source, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read entry.png next to main.py: " + str(exc))

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1048576 byte cap" % len(data))
    width, height = read_png_size(data)
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(data)

    with open(target, "rb") as fh:
        written = fh.read()
    if written != data:
        fail("read-back of the written entry.png differs from the source")
    print("wrote %s (%d bytes, %dx%d)" % (target, len(data), width, height))


if __name__ == "__main__":
    main()
