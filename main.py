#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Writes the entry picture to /output/entry.png. The picture is a wordless
comedy scene: a tiny hamster in a red headband leaning back with its whole
body, hauling an enormous bakery croissant across a cozy kitchen counter
by a rope harness, leaving a trail of crumbs and butter skid marks.
No speech, captions, or lettering anywhere in the image.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "hamster-croissant.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1_048_576  # 1 MiB gate


def main() -> int:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("source is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"source is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    # IHDR width/height sit at bytes 16..24; the gate allows at most 1024x1024.
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        print(f"source is {width}x{height}, over the 1024x1024 gate", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write via a temp file so a second run never sees a half-written entry;
    # the output bytes are identical on every run (deterministic gate).
    tmp = OUTPUT + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, OUTPUT)
    print(f"wrote {OUTPUT} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
