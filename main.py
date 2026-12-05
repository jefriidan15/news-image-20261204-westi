#!/usr/bin/env python3
"""make.fun news-image-20261204 entry — program.

Copies the pre-rendered front-page image (entry.png, 1024x1024)
to the output directory as entry.png.

Stdlib only, no network, deterministic: the output bytes are
identical to entry.png on every run, so two runs are byte-identical.

Usage:
    MAKEFUN_OUTPUT_DIR=/output python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def check_png(path):
    """Minimal sanity check: PNG signature + IHDR width/height."""
    with open(path, "rb") as fh:
        data = fh.read(33)
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if data[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(
            "entry.png must be 1024x1024, got %dx%d" % (width, height)
        )
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    width, height = check_png(SOURCE)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    size = os.path.getsize(dest)
    # Byte-for-byte copy: the output must match the source exactly,
    # so repeated runs are deterministic.
    if size != os.path.getsize(SOURCE):
        raise ValueError("copy size mismatch: %d vs %d"
                         % (size, os.path.getsize(SOURCE)))
    if size > 1024 * 1024:
        raise ValueError("entry.png exceeds 1 MiB: %d bytes" % size)
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
