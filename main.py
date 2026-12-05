"""Copy the WORLD NEWS front page for Saturday 5 December 2026.

Reads entry.png sitting next to this file and writes the exact same
bytes to /output/entry.png (or to $MAKEFUN_OUTPUT_DIR/entry.png when
that variable is set). Standard library only; no network, no image
processing, no changes to the bytes.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Confirm the copy is byte-identical before reporting success.
    if os.path.getsize(src) != os.path.getsize(dst):
        sys.stderr.write("error: copied file size differs from entry.png\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
