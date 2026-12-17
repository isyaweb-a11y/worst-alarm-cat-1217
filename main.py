#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

One caption-free picture: a tiny twin-bell alarm clock has climbed onto a
giant orange cat's belly and is giving it everything it has -- megaphone
in one hand, cymbal in the other, bells rattling, a spring and a screw
already flying off -- while the cat sleeps on in total bliss, one paw
lazily covering its ear.

The scene is rendered ahead of time and committed as scene.jpg next to
this file, so the entry needs nothing beyond the standard library at
run time. This program just places that picture where the harness
expects it: /output/entry.png (a whole JPEG, 1024x1024, under 1 MiB).
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCENE = os.path.join(HERE, "scene.jpg")


def output_path():
    # The harness reads /output/entry.png. When run locally outside the
    # sandbox that directory may not be writable, so probe it for real
    # instead of assuming, and fall back to ./output/entry.png.
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "wb"):
            pass
        os.remove(probe)
        return "/output/entry.png"
    except OSError:
        return os.path.join(os.getcwd(), "output", "entry.png")


def main():
    if not os.path.isfile(SCENE):
        print(f"missing scene asset: {SCENE}", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SCENE, dest)
    size = os.path.getsize(dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
