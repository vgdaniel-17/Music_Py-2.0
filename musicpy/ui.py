import os

from musicpy.links import read_links


cfg = {"folder": None, "quality": 320, "start": 1}


def menu(title, options, zero="Back"):
    if title : print(f"\n{title}")
    for i, o in enumerate(options, 1):
        print(f"{i}. {o}")
    print(f"0. {zero}")
    while True:
        c = input("> ").strip()
        if c.isdigit() and int(c) <= len(options):
            return int(c)

        print("Invalid option")


def set_folder():
    p = input("Folder: ").strip()
    if not p: return
    os.makedirs(p, exist_ok=True)
    cfg["folder"] = p


def set_start():
    n = input("Start number: ").strip()
    if not n.isdigit(): return
    cfg["start"] = int(n)


def pick_source():
    c = menu("Source", ["Playlist URL", "Links file", "Single link"])
    if c == 0: return None

    if c == 2:
        p = input("File: ").strip()
        if not p: return None
        links = read_links(p)
        if not links:
            print("No links found")
            return None
        return links

    u = input("URL: ").strip()
    if not u: return None
    return [u]


def run_download():
    if not cfg["folder"]:
        print("Set a folder first")
        return

    links = pick_source()
    if not links: return

    # imported here so the menu still works without yt-dlp installed
    from musicpy import core

    print(f"Downloading {len(links)}...")
    if core.download(cfg, links):
        print("Done, some links failed")
    else:
        print("Done")


def main():
    print("\n === MUSIC PY ===")
    while True:
        print(f"\nFolder: {cfg['folder'] or '(not set)'}"
              f" | {cfg['quality']}kbps | start {cfg['start']}")
        c = menu("", ["Change folder", "Change start number", "Download"], zero="Exit")
        if c == 0: break
        if c == 1: set_folder()
        if c == 2: set_start()
        if c == 3: run_download()
