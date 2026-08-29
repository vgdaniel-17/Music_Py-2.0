"""Download a YouTube playlist as mp3 and prefix the files with numbers."""

import argparse
import os
import sys

from yt_dlp import YoutubeDL


def build_opts(out_folder, quality, ffmpeg=None):
    opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(out_folder, "%(title)s.%(ext)s"),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": str(quality),
        }],
        "keepvideo": False,
        "ignoreerrors": True,
        "quiet": False,
        "no_warnings": True,
    }
    if ffmpeg:
        opts["ffmpeg_location"] = ffmpeg
    return opts


def download(url, out_folder, quality, ffmpeg=None):
    """Download the playlist. Returns 0 if everything succeeded, non-zero otherwise."""
    os.makedirs(out_folder, exist_ok=True)
    with YoutubeDL(build_opts(out_folder, quality, ffmpeg)) as ydl:
        return ydl.download([url])


def number_files(folder, start):
    """Prefix unnumbered mp3 files with "NN - ", in alphabetical order."""
    files = sorted(
        f for f in os.listdir(folder)
        if f.lower().endswith(".mp3")
    )

    renamed = 0
    for i, name in enumerate(files, start=start):
        new_name = f"{i:02d} - {name}"
        new_path = os.path.join(folder, new_name)

        if os.path.exists(new_path):
            continue

        os.rename(os.path.join(folder, name), new_path)
        renamed += 1

    return renamed


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--url", required=True, help="playlist URL")
    p.add_argument("--out", default="Music_YT", help="output folder")
    p.add_argument("--start", type=int, default=1,
                   help="number to start the numbering from")
    p.add_argument("--quality", default="320", help="mp3 bitrate (kbps)")
    p.add_argument("--ffmpeg", help="path to ffmpeg, if it is not on PATH")
    p.add_argument("--no-number", action="store_true",
                   help="do not number the files after downloading")
    args = p.parse_args()

    try:
        rc = download(args.url, args.out, args.quality, args.ffmpeg)
    except Exception as e:
        print(f"Download error: {e}", file=sys.stderr)
        return 1

    if not args.no_number:
        n = number_files(args.out, args.start)
        print(f"{n} files numbered from {args.start}.")

    if rc:
        print("Done, but some tracks failed.", file=sys.stderr)
        return rc

    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
