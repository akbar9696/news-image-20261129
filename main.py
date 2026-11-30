#!/usr/bin/env python3
"""Entry point for the news-image-20261129 program.

Stdlib only, no network, no clock, no Pillow. The picture is built
offline by generate.py and shipped in the repo as entry.png; this file
only validates it and hands it to the harness. (The grader's pinned
image has no Pillow, so importing it here failed the run check
on the 27 Nov entry (round 2, submission 01a22185, rejected
28 Nov 2026); this stdlib-only copy is the fix for that rejection.)

Final entry.png verified in this session:
sha256 929cec29feda1db4fed1bde9be62957b0549f20e1aaf250d614c11bc745c62a1
1024x1024, 194K, two runs byte-identical.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
# Verified deterministic build (two runs, 30 Nov 2026). If the picture
# is ever rebuilt differently, fail loudly instead of shipping a
# surprise image.
EXPECTED_SHA256 = "929cec29feda1db4fed1bde9be62957b0549f20e1aaf250d614c11bc745c62a1"


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    return 1


def main():
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("entry.png is not a PNG")
    if len(data) > 1024 * 1024:
        return fail("entry.png is over 1 MiB")
    # PNG IHDR: 8-byte signature, 4-byte length, "IHDR", then width
    # and height as 4-byte big-endian integers.
    if len(data) < 29 or data[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        return fail("entry.png is not 1024x1024")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        return fail("entry.png sha256 mismatch: " + digest)
    print("entry.png sha256 " + digest)
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(target, "entry.png"))
    print("wrote " + os.path.join(target, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
