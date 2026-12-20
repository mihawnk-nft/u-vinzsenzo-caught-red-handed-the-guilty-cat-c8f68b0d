"""Caught Red-Handed: The Guilty Cat - make.fun entry.

Writes the bundled artwork to /output/entry.png.
Pure stdlib, no network, fully deterministic: the output bytes are
always identical to the bundled image (a 1024x1024 JPEG, which the
gate accepts as PNG or JPEG at most 1 MiB).
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art.jpg")
DST = "/output/entry.png"


def main():
    if not os.path.isfile(SRC):
        raise FileNotFoundError("bundled artwork not found: %s" % SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    if size > 1024 * 1024:
        raise ValueError("output exceeds 1 MiB: %d bytes" % size)
    print("wrote %s (%d bytes)" % (DST, size))


if __name__ == "__main__":
    main()
