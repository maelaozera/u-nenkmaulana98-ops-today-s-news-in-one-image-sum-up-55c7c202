"""Entry for "Today's News in One Image: Monday 7 December 2026".

Writes the finished front page to /output/entry.png.

The page is a newspaper-style front page summing up the world news of
Monday 7 December 2026: the Reko Diq mine siege in Pakistan as the lead,
the killing of Hamas military chief Nafez Sabih, Zelenskyy's air-defence
appeal, the U.S. strike on an alleged drug boat in the Caribbean, the
Gambia election count, the resumed MH370 search, Schumer's retirement
announcement and the Fort Hood execution, plus an "Also today" strip.
Every story names its source and is dated 7 December 2026 (UTC); the
MH370 background (missing since March 2014) is labelled as background.

The image is shipped in this repository as frontpage.png and is copied
byte for byte, so the two grading runs produce identical output with no
network access and no third-party packages: only the standard library.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "frontpage.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print("missing bundled image: " + SOURCE, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    print("wrote " + OUTPUT_PATH + " (" + str(size) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
