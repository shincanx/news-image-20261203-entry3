#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261203.

Writes the pre-rendered front-page image to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png). Standard library only, no network, fully
deterministic: the same committed bytes are copied on every run.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png is not 1024x1024")
    size = os.path.getsize(SRC)
    if size > 1024 * 1024:
        raise SystemExit("entry.png is over 1 MiB")
    shutil.copyfile(SRC, dst)
    with open(dst, "rb") as f:
        copied = f.read(33)
    if copied != head or os.path.getsize(dst) != size:
        raise SystemExit("copied file does not match entry.png")
    print("wrote %s (%d bytes, 1024x1024 PNG)" % (dst, size))


if __name__ == "__main__":
    main()
