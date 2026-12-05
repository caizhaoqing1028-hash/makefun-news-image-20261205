"""News image entry: copy the bundled entry.png to the output directory.

Pure standard library. The image is a fixed asset shipped in this
repository; the program only copies it, so two runs write identical bytes.
shutil.copyfile is used (rather than re-encoding the image) so the output
is byte-for-byte the shipped asset.
Run by the grader as: python3 main.py (input: none; output: /output/entry.png,
or $MAKEFUN_OUTPUT_DIR/entry.png when that is set).
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    if not SOURCE.is_file():
        print(f"news image: {SOURCE} is missing", file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    dest = OUTPUT_DIR / "entry.png"
    shutil.copyfile(SOURCE, dest)
    print(f"news image: wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Entry: 5 December 2026 world news in one image (1024x1024 PNG, 6 stories).
