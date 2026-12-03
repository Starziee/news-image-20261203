#!/usr/bin/env python3
"""Entry for make.fun news-image-20261203.

Copies the front-page image this repository holds (entry.png, rendered at
build time with real fonts) to /output/entry.png. Standard library only;
no network, no randomness: both runs write the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    dst = "/output/entry.png"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, dst)
    want = os.path.getsize(src)
    got = os.path.getsize(dst)
    if got != want:
        raise SystemExit(f"copy incomplete: {got} of {want} bytes")
    print(f"wrote {dst} ({got} bytes)")


if __name__ == "__main__":
    main()
