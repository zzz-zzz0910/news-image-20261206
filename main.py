#!/usr/bin/env python3
"""news-image-20261206 entry (Python 3.13, standard library only).

Sums up the world's news of Sunday 6 December 2026 in one image.
The image is the image.png beside this file: a front page with a
lead story on the South China Sea water-cannon incident, four more
stories (Bondi remembrance, Riyadh third night, Mathura security,
Japan rest-area bins) and a three-item ticker. Every story is dated
6 Dec and sourced; nothing is reused from 3/4/5 December.

The program copies image.png to the output directory as entry.png.
It takes no network and is fully deterministic: the same input bytes
always produce the same output bytes, so two runs write identical
files. The copy is verified byte-for-byte with sha256 before the
program reports success.

The grader's sandbox has no PIL and no DejaVu fonts, so this file
must never render anything: it only copies a pre-built image, using
the standard library (hashlib, os, shutil, sys).

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys


def sha256_file(path):
    """Return the hex sha256 digest of a file, read in 1 MiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("main.py: image.png missing next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("main.py: image.png is empty", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    assert os.path.getsize(src) == os.path.getsize(dst), "copy size differs"
    assert sha256_file(src) == sha256_file(dst), "copy is not byte-identical"
    print(
        "main.py: wrote %s (%d bytes, sha256 %s)"
        % (dst, os.path.getsize(dst), sha256_file(dst)),
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
