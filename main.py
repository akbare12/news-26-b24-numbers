#!/usr/bin/env python3
"""news-image-20261126 entrypoint (stdlib only).

Copies the pre-rendered entry.png (built by gen.py at build time) into
the grader output directory. No network, no third-party imports.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
ENTRY_NAME = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY_NAME)
    # copyfile (not copy) so no metadata/permissions leak into the output
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
