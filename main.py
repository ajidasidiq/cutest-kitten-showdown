#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the entry image to /output/entry.png.

The picture itself (kitten.jpg, 1024x1024 JPEG, 224,977 bytes) ships in this
repository: it was AI-generated fresh for this bounty (see generate.py for
the exact prompt and the steps used to make it), then resized to the gate's
1024x1024 size. This program only copies that shipped file into place and
checks it against the gate before finishing:

  * valid JPEG (the gate accepts a whole PNG or JPEG),
  * exactly 1024 x 1024 pixels,
  * at most 1 MiB (1,048,576 bytes).

No network, no secrets, no reading outside this repository. Pure stdlib.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.jpg")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def jpeg_dimensions(path):
    """Return (width, height) of a JPEG by parsing its SOF marker (stdlib)."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        # SOF0 (0xC0), SOF1 (0xC1), SOF2 (0xC2) hold the dimensions.
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + length
    raise ValueError("no SOF marker found in JPEG")


def main():
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"FAIL: kitten.jpg is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(SOURCE)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"FAIL: kitten.jpg is {width}x{height}, gate needs 1024x1024",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    # Post-write gate: re-check the file actually written, so a truncated or
    # corrupted copy never passes as a valid entry.
    written = os.path.getsize(OUTPUT)
    if written != size:
        print(f"FAIL: {OUTPUT} is {written} bytes, expected {size} (copy mismatch)",
              file=sys.stderr)
        return 1
    out_w, out_h = jpeg_dimensions(OUTPUT)
    if (out_w, out_h) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"FAIL: {OUTPUT} is {out_w}x{out_h}, gate needs 1024x1024",
              file=sys.stderr)
        return 1
    print(f"Wrote {OUTPUT}: JPEG {width}x{height}, {written} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
