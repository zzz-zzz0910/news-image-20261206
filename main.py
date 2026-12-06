"""Entry program for make.fun news-image-20261206 (v2).

Sums up Sunday 6 December 2026's world news in one image. The image is
pre-built and shipped in this repository as image.png; this program only
copies it to the grader's output path using the standard library, so it
runs with no network and no third-party packages.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_size(path):
    """Read width/height from a PNG header with the standard library."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("image.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    width, height = png_size(SOURCE)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("image is %dx%d, over the 1024x1024 limit"
                         % (width, height))
    if os.path.getsize(SOURCE) > MAX_BYTES:
        raise ValueError("image is over the 1 MiB limit")
    shutil.copyfile(SOURCE, target)
    digest = hashlib.sha256()
    with open(target, "rb") as fh:
        digest.update(fh.read())
    # Confirm the copy is byte-identical to the source image.
    source_digest = hashlib.sha256()
    with open(SOURCE, "rb") as fh:
        source_digest.update(fh.read())
    if digest.hexdigest() != source_digest.hexdigest():
        raise ValueError("copied entry.png does not match image.png")
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), digest.hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
