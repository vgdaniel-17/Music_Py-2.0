"""Remove duplicate lines from a links file, preserving order."""

import argparse
import sys


def clean_links(file_name, write=True):
    """Return the unique, non-empty lines in file_name.

    If write=True, rewrite the file with the result.
    Raises FileNotFoundError or OSError if the file cannot be read.
    """
    seen = set()
    unique = []

    with open(file_name, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line in seen:
                continue
            seen.add(line)
            unique.append(line)

    if write:
        with open(file_name, "w", encoding="utf-8") as f:
            for link in unique:
                f.write(link + "\n")

    return unique


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", nargs="?", default="links.txt",
                   help="file to clean (default: links.txt)")
    p.add_argument("--dry-run", action="store_true",
                   help="show the result without writing the file")
    args = p.parse_args()

    try:
        links = clean_links(args.file, write=not args.dry_run)
    except FileNotFoundError:
        print(f"File not found: {args.file}", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        for link in links:
            print(link)
    print(f"{len(links)} unique links.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
