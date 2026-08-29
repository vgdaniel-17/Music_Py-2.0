"""Strip numeric prefixes like "12 - " from the file names in a folder."""

import argparse
import os
import re
import sys

PREFIX = re.compile(r"^(\d+\s*-\s*)+")


def safe_name(folder, new_name):
    """Return a free name in folder, appending _1, _2, ... if needed."""
    base, ext = os.path.splitext(new_name)
    final = new_name
    counter = 1

    while os.path.exists(os.path.join(folder, final)):
        final = f"{base}_{counter}{ext}"
        counter += 1

    return final


def strip_prefixes(folder, dry_run=False):
    """Rename the files in folder, stripping the numeric prefix.

    Returns the list of (old_name, new_name) pairs.
    """
    renamed = []

    for name in sorted(os.listdir(folder)):
        new = PREFIX.sub("", name)
        if new == name or not new:
            continue

        new = safe_name(folder, new)
        renamed.append((name, new))

        if not dry_run:
            os.rename(os.path.join(folder, name), os.path.join(folder, new))

    return renamed


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", help="folder to process")
    p.add_argument("--dry-run", action="store_true",
                   help="show the renames without performing them")
    args = p.parse_args()

    if not os.path.isdir(args.folder):
        print(f"Not a folder: {args.folder}", file=sys.stderr)
        return 1

    try:
        renamed = strip_prefixes(args.folder, dry_run=args.dry_run)
    except OSError as e:
        print(f"Error while renaming: {e}", file=sys.stderr)
        return 1

    for old, new in renamed:
        print(f"{old}  ->  {new}")
    print(f"{len(renamed)} files{' would be' if args.dry_run else ''} renamed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
