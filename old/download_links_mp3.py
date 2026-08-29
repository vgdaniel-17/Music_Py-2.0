"""Download every link in a text file as mp3, numbered sequentially."""

import argparse
import os
import sys

from yt_dlp import YoutubeDL

from dedupe_links import clean_links


def build_opts(out_folder, quality, start, ffmpeg=None):
    opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(out_folder, "%(autonumber)d - %(title)s.%(ext)s"),
        "autonumber_start": start,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": str(quality),
        }],
        "keepvideo": False,
        "concurrent_fragment_downloads": 1,
        "ignoreerrors": True,
        "quiet": False,
    }
    if ffmpeg:
        opts["ffmpeg_location"] = ffmpeg
    return opts


def download(links, out_folder, quality, start, ffmpeg=None):
    """Download the links. Returns 0 if all succeeded, non-zero otherwise."""
    os.makedirs(out_folder, exist_ok=True)
    with YoutubeDL(build_opts(out_folder, quality, start, ffmpeg)) as ydl:
        return ydl.download(links)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--links", default="links.txt", help="file containing the links")
    p.add_argument("--out", default="Music_YT", help="output folder")
    p.add_argument("--start", type=int, default=1,
                   help="number to start the numbering from")
    p.add_argument("--quality", default="320", help="mp3 bitrate (kbps)")
    p.add_argument("--ffmpeg", help="path to ffmpeg, if it is not on PATH")
    p.add_argument("--keep-duplicates", action="store_true",
                   help="do not deduplicate the links file before downloading")
    args = p.parse_args()

    try:
        links = clean_links(args.links, write=not args.keep_duplicates)
    except FileNotFoundError:
        print(f"File not found: {args.links}", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"Error reading links: {e}", file=sys.stderr)
        return 1

    if not links:
        print(f"{args.links} is empty.", file=sys.stderr)
        return 1

    print(f"{len(links)} links to download.")

    try:
        rc = download(links, args.out, args.quality, args.start, args.ffmpeg)
    except Exception as e:
        print(f"Download error: {e}", file=sys.stderr)
        return 1

    if rc:
        print("Done, but some links failed.", file=sys.stderr)
        return rc

    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
