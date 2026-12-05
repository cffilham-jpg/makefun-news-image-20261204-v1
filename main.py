"""Copy the pre-rendered daily signal board into the requested output folder."""

import os
import shutil


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    target = os.path.join(destination, "entry.png")
    if os.path.realpath(source) != os.path.realpath(target):
        shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
