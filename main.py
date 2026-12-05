"""Write the newspaper headline from crypto's last day to /output/entry.txt.

The headline is one fixed text, an obituary for crypto: dead at 17,
with the family asking mourners to send more crypto instead of
flowers. The program only ever writes inside the output directory it
is given; it never removes that directory itself, because the grader
mounts it.
"""

import sys
import tempfile
from pathlib import Path

HEADLINE_PARTS = (
    "Crypto Dies Today, Aged 17; ",
    "Family Asks That in Lieu of Flowers, ",
    "Mourners Send More Crypto",
)


def headline_text():
    """Assemble the single headline from its parts."""
    return "".join(HEADLINE_PARTS)


def empty_directory(directory):
    """Delete everything inside directory; the directory itself stays."""
    for child in directory.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()


def write_entry(directory, text):
    """Write text to entry.txt inside directory atomically, mode 0644.

    The staging file lives inside the output directory itself, so the
    rename never crosses a filesystem boundary.
    """
    staging = tempfile.NamedTemporaryFile(
        dir=directory, prefix=".entry-", suffix=".tmp", delete=False
    )
    try:
        with staging as handle:
            handle.write(text.encode("utf-8"))
        staging_path = Path(staging.name)
        staging_path.chmod(0o644)
        staging_path.replace(directory / "entry.txt")
    except BaseException:
        try:
            Path(staging.name).unlink()
        except OSError:
            pass
        raise


def publish(output_dir):
    """Publish the headline as entry.txt inside output_dir."""
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    empty_directory(target)
    write_entry(target, headline_text())


def main(argv):
    """Entry point: write the headline to argv[1] or /output by default."""
    destination = argv[1] if len(argv) > 1 else "/output"
    publish(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
