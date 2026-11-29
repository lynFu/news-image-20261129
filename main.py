"""Entry point: draw the 29 November 2026 front page and write entry.png.

Runs with no network and no randomness, so two runs write identical bytes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw import build_image


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    image = build_image()
    image.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
