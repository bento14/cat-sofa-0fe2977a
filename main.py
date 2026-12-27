#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes exactly one image to /output/entry.png: a plump orange tabby
sitting upright beside a deep-teal sofa, paws pressed together, huge
innocent eyes on the camera, a puff of stuffing stuck on its head --
while the seat cushion beside it is ripped open by three long claw
tears with stuffing bursting out, orange fur drifts through the air,
a cushion lies toppled on the floor, and a paw print in spilled
stuffing leads straight to the cat. No text, no caption, no collage.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = "/output/entry.png"

# The competition gate: /output/entry.png must be a whole PNG or JPEG,
# at most 1 MiB and at most 1024x1024 pixels. Verify before copying so
# a bad asset fails loudly here instead of scoring Valid = 0.
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_gate(path: str) -> tuple[int, int, int]:
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a whole PNG (bad signature/IHDR)")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height, size


def main() -> None:
    width, height, size = check_gate(SOURCE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()
