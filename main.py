"""Entry point for the 4 December 2026 news-image entry.

The picture itself is drawn ahead of time by picture.py and stored
in this repository as entry.png.  At grading time the sandbox has
no network and the repository is read-only, so this program does
the simplest reliable thing: it copies the committed image bytes
to the output location, byte for byte, every run.

The output directory is resolved in this order:
  1. the MAKEFUN_OUTPUT_DIR environment variable,
  2. the first command-line argument,
  3. /output.
Only the standard library is used.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET_NAME = "entry.png"


def resolve_output_dir(argv):
    """Pick the directory the grader wants the image written to."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if from_env:
        return from_env
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return "/output"


def write_image(out_dir):
    """Copy entry.png into out_dir, replacing any stale file there."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, TARGET_NAME)
    if os.path.exists(target):
        # A leftover file from an earlier run may be read-only; the
        # copy below must be able to replace it either way.
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
        os.remove(target)
    shutil.copyfile(SOURCE, target)
    return target


def main(argv):
    out_dir = resolve_output_dir(argv)
    target = write_image(out_dir)
    size = os.path.getsize(target)
    expected = os.path.getsize(SOURCE)
    if size != expected:
        # The grader runs this program twice and compares the two
        # outputs with each other and with the committed image; a
        # short copy must fail loudly here instead of passing a
        # truncated file on as the entry.
        raise SystemExit("copy mismatch: %d bytes written, %d expected" % (size, expected))
    print("wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
