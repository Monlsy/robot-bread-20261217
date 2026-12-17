#!/usr/bin/env python3
"""Write the robot-and-bread picture to the output directory.

The artwork ships beside this file as entry.png (1024x1024 PNG).
The grader reads /output/entry.png, so this program copies the
shipped bytes there unchanged: same input, same output, every run.
"""

import os
import sys

MAX_BYTES = 1024 * 1024  # the gate caps the picture at 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_picture():
    """Return the path of the picture shipped with this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_directory():
    """Return where the grader expects the picture to land."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def read_picture(path):
    """Read the shipped picture and sanity-check it before writing."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is over the 1 MiB cap")
    # Width and height sit in the IHDR chunk, bytes 16..24.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError("entry.png must be 1024x1024, got %dx%d" % (width, height))
    return data


def main():
    data = read_picture(source_picture())
    out_dir = output_directory()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    # Write fresh bytes (never copy file modes from the read-only repo)
    # and leave the result readable by the grader's user.
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    print("wrote %s (%d bytes)" % (target, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
