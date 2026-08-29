"""Reading the links from a text file."""


def read_links(path):
    """Return the unique, non-empty lines of path, keeping their order.

    Read-only, the file is never rewritten. Returns [] if it does not exist.
    """
    try:
        with open(path, encoding="utf-8") as f:
            lines = [line.strip() for line in f]
    except FileNotFoundError:
        return []

    return list(dict.fromkeys(l for l in lines if l))
