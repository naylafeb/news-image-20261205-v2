#!/usr/bin/env python3
"""make.fun entrypoint: copy the built front page to the output directory.

The entry program is the pre-rendered 1024x1024 front page at
`entry.png` (built offline by src/build.py from the verified research
file). This program does no work beyond copying it byte-identical to
$MAKEFUN_OUTPUT_DIR/entry.png, so it is deterministic and needs no
network at runtime. Standard library only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(out, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
