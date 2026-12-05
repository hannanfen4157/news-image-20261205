#!/usr/bin/env python3
"""news-image-20261205 entry: copy the repo's own entry.png to the
output directory. Stdlib only: no third-party imports, no network.
The grading sandbox runs Python with the standard library alone,
so this program uses only os, shutil, struct and sys.
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        fail("entry.png not found next to main.py")

    with open(src, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png does not start with the PNG magic bytes")

    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        fail("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))
    if width < 1 or height < 1:
        fail("entry.png has an invalid size")

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as handle:
        handle.write(data)

    # Read back what was written and confirm it is byte-identical.
    with open(dst, "rb") as handle:
        written = handle.read()
    if written != data:
        fail("verification failed: output differs from entry.png")

    print("wrote %s (%dx%d, %d bytes)" % (dst, width, height, len(data)))


if __name__ == "__main__":
    main()
