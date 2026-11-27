#!/usr/bin/env python3
"""Copy the bundled poster to /output/entry.png.

Standard library only. The poster itself is a fixed file shipped in this
repository (entry.png), so the program is deterministic: every run writes
the same bytes. It never deletes anything and never touches the network.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SRC):
        print(f"missing bundled poster: {SRC}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    if _sha256(SRC) != _sha256(DST):
        print("copy verification failed: output differs from entry.png",
              file=sys.stderr)
        return 1
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
