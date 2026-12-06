"""Entry for "Today's News in One Image: Monday 7 December 2026".

Writes the finished front page to /output/entry.png.

The image is shipped in this repository as frontpage.png and is copied
byte for byte, so the two grading runs produce identical output with no
network access and no third-party packages: only the standard library.
"""

# The stories summed up on the front page, grouped by section.
# Every story names its source and is dated 7 December 2026 (UTC);
# the MH370 background (missing since March 2014) is labelled as such.
FRONT_PAGE_SECTIONS = {
    "lead": "Reko Diq mine siege in Pakistan",
    "main": (
        "killing of Hamas military chief Nafez Sabih; "
        "Zelenskyy's air-defence appeal; "
        "U.S. strike on an alleged drug boat in the Caribbean; "
        "Gambia election count; resumed MH370 search"
    ),
    "also_today": (
        "Schumer's retirement announcement; "
        "Fort Hood execution"
    ),
}

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "frontpage.png"
SOURCE = os.path.join(HERE, SOURCE_NAME)
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir():
    """Return the directory the entry is written to.

    The grader runs the entry with /output mounted; honour an
    OUTPUT_DIR override so the same code also works locally.
    """
    return os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def check_source():
    """Return True when the bundled front page exists, else report it."""
    if os.path.isfile(SOURCE):
        return True
    print("missing bundled image: " + SOURCE, file=sys.stderr)
    return False


def build_entry(output_dir):
    """Copy the finished front page into output_dir and return its path."""
    output_path = os.path.join(output_dir, OUTPUT_NAME)
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(SOURCE, output_path)
    return output_path


def main():
    if not check_source():
        return 1
    output_path = build_entry(resolve_output_dir())
    size = os.path.getsize(output_path)
    print("wrote " + output_path + " (" + str(size) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
