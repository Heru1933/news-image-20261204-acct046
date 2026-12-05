#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 entry.

The finished front page is already drawn and stored in this repository as
``entry.png`` (1024x1024, under 1 MiB). This program does one thing: it
copies that file to the harness output path ``/output/entry.png`` and
verifies the copy before reporting success.

It uses only the Python standard library, needs no network, and reads
nothing outside this repository.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DESTINATION = "/output/entry.png"
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_source(path):
    """Read entry.png and check it is a PNG of at most 1 MiB."""
    with open(path, "rb") as handle:
        data = handle.read()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png: bad PNG magic, refusing to copy")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png: %d bytes, over the 1 MiB limit" % len(data))
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit("entry.png: %dx%d, over the 1024x1024 limit"
                         % (width, height))
    return data


def main():
    data = read_source(SOURCE)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as handle:
        handle.write(data)
    with open(DESTINATION, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        raise SystemExit("copy verification failed: /output/entry.png "
                         "does not match entry.png")
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (DESTINATION, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
