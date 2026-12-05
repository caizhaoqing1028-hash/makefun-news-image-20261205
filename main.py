#!/usr/bin/env python3
# News image for 5 December 2026: place the bundled picture at the grader output.
# The picture ships in this repository; this program only places it, so two
# runs produce identical bytes. No network, no re-encoding, standard library.

from os import environ as _env
from os import makedirs as _mkdirs
from os.path import dirname as _dirname
from os.path import abspath as _abspath
from os.path import join as _join
from shutil import copyfile as _copy
from sys import stderr as _stderr

_HERE = _dirname(_abspath(__file__))
_PICTURE = _join(_HERE, "entry.png")
_DESTDIR = _env.get("MAKEFUN_OUTPUT_DIR", "/output")


def place_picture() -> int:
    try:
        with open(_PICTURE, "rb") as _fh:
            _fh.read(8)
    except OSError:
        print("news image: entry.png is missing", file=_stderr)
        return 1
    _mkdirs(_DESTDIR, exist_ok=True)
    _target = _join(_DESTDIR, "entry.png")
    _copy(_PICTURE, _target)
    print("news image: placed", _target)
    return 0


place_picture()

# Final entry: 5 December 2026 world news, six stories, 1024x1024 PNG.
