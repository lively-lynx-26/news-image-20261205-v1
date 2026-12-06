#!/usr/bin/env python3
"""Copy the shipped 5 December 2026 front page to the output directory.

The program uses only the Python standard library and no network. It
writes entry.png byte-for-byte, so running it twice gives identical bytes.
The destination is MAKEFUN_OUTPUT_DIR when that names a writable
directory; otherwise the program falls back to an output/ directory
next to this file.
"""
import os
import shutil
import sys


def choose_out_dir():
    # Prefer the grader's directory; fall back only when it cannot be used.
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if wanted:
        try:
            os.makedirs(wanted, exist_ok=True)
            probe = os.path.join(wanted, ".write-probe")
            with open(probe, "wb") as handle:
                handle.write(b"ok")
            os.remove(probe)
            return wanted
        except OSError:
            pass
    base = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(base, "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "entry.png")
    target = os.path.join(choose_out_dir(), "entry.png")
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
