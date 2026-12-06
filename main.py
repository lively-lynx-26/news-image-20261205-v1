#!/usr/bin/env python3
"""news-image-20261205 entrypoint: copy the shipped front page to output.

Reads MAKEFUN_OUTPUT_DIR when it names a writable directory, otherwise
falls back to an `output` directory beside this file. Standard library
only, no network. The copy is byte-for-byte, so repeated runs agree.
"""
import os
import shutil
import sys


def pick_output_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if wanted:
        try:
            os.makedirs(wanted, exist_ok=True)
            probe = os.path.join(wanted, ".write-probe")
            with open(probe, "wb") as fh:
                fh.write(b"ok")
            os.remove(probe)
            return wanted
        except OSError:
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(here, "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = pick_output_dir()
    target = os.path.join(out_dir, "entry.png")
    if os.path.abspath(source) == os.path.abspath(target):
        print("already at " + target)
        return 0
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise SystemExit("copy size mismatch")
    print("wrote " + target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
