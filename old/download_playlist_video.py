"""Download a YouTube playlist as mp4 video, with the audio re-encoded to AAC."""

import argparse
import os
import sys

from yt_dlp import YoutubeDL


def build_opts(out_folder, audio_bitrate, ffmpeg=None):
    opts = {
        "format": "bestvideo+bestaudio/best",
        "postprocessors": [{
            "key": "FFmpegVideoConvertor",
            "preferedformat": "mp4",
        }],
        # copy the video stream as-is, re-encode only the audio for wide playback
        "postprocessor_args": [
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", audio_bitrate,
        ],
        "merge_output_format": "mp4",
        "outtmpl": os.path.join(out_folder, "%(playlist_title)s", "%(title)s.%(ext)s"),
        "ignoreerrors": True,
        "quiet": False,
        "no_warnings": True,
    }
    if ffmpeg:
        opts["ffmpeg_location"] = ffmpeg
    return opts


def download(url, out_folder, audio_bitrate, ffmpeg=None):
    """Download the playlist. Returns 0 if everything succeeded, non-zero otherwise."""
    os.makedirs(out_folder, exist_ok=True)
    with YoutubeDL(build_opts(out_folder, audio_bitrate, ffmpeg)) as ydl:
        return ydl.download([url])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--url", required=True, help="playlist URL")
    p.add_argument("--out", default=".",
                   help="where the playlist-named folder is created")
    p.add_argument("--audio-bitrate", default="192k", help="AAC audio bitrate")
    p.add_argument("--ffmpeg", help="path to ffmpeg, if it is not on PATH")
    args = p.parse_args()

    try:
        rc = download(args.url, args.out, args.audio_bitrate, args.ffmpeg)
    except Exception as e:
        print(f"Download error: {e}", file=sys.stderr)
        return 1

    if rc:
        print("Done, but some videos failed.", file=sys.stderr)
        return rc

    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
