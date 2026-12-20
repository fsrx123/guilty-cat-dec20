#!/usr/bin/env python3
"""Output the guilty-cat artwork as /output/entry.png (JPEG, 1024x1024)."""

import os
import shutil


def jpeg_dimensions(data):
    """Return (width, height) parsed from the JPEG SOF marker, pure Python."""
    assert data[:2] == b"\xff\xd8", "missing JPEG SOI marker"
    pos = 2
    while pos + 4 <= len(data):
        assert data[pos] == 0xFF, "expected JPEG marker at %d" % pos
        marker = data[pos + 1]
        # Standalone markers carry no length payload.
        if marker == 0x01 or 0xD0 <= marker <= 0xD9:
            pos += 2
            continue
        seg_len = (data[pos + 2] << 8) | data[pos + 3]
        # SOF0-SOF15, excluding DHT (C4), JPG (C8) and DAC (CC).
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
            return width, height
        pos += 2 + seg_len
    raise AssertionError("no JPEG SOF marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.jpg")

    with open(src, "rb") as f:
        data = f.read()
    assert data[:3] == b"\xff\xd8\xff", "cat.jpg is not a JPEG"
    assert len(data) <= 1048576, "cat.jpg exceeds 1 MiB"
    width, height = jpeg_dimensions(data)
    assert (width, height) == (1024, 1024), (
        "cat.jpg is %dx%d, expected 1024x1024" % (width, height)
    )

    try:
        os.makedirs("/output", exist_ok=True)
        dst = "/output/entry.png"
        shutil.copyfile(src, dst)
    except OSError:
        dst = os.path.join(os.getcwd(), "entry.png")
        shutil.copyfile(src, dst)

    os.chmod(dst, 0o644)
    print("%s (%d bytes, %dx%d)" % (dst, os.path.getsize(dst), width, height))


if __name__ == "__main__":
    main()
