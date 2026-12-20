#!/usr/bin/env python3
"""Output the guilty-cat artwork as /output/entry.png (JPEG, 1024x1024)."""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.jpg")

    with open(src, "rb") as f:
        data = f.read()
    assert data[:3] == b"\xff\xd8\xff", "cat.jpg is not a JPEG"
    assert len(data) <= 1048576, "cat.jpg exceeds 1 MiB"

    try:
        os.makedirs("/output", exist_ok=True)
        dst = "/output/entry.png"
        shutil.copyfile(src, dst)
    except OSError:
        dst = os.path.join(os.getcwd(), "entry.png")
        shutil.copyfile(src, dst)

    os.chmod(dst, 0o644)
    print(dst)


if __name__ == "__main__":
    main()
