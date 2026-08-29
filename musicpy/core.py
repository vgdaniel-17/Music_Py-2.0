"""Downloading and converting to mp3 with yt-dlp."""

import os

from yt_dlp import YoutubeDL

DEFAULT_FOLDER = "Music_YT"


def build_opts(cfg):
    """Build the yt-dlp options dict from cfg.

    cfg keys: folder, quality (kbps), start (first track number).
    ffmpeg is expected on PATH, so ffmpeg_location is not set.
    """
    folder = cfg.get("folder") or DEFAULT_FOLDER
    quality = cfg.get("quality") or 320
    start = cfg.get("start") or 1

    # Number from the playlist position, not from the order the files land in.
    # playlist_index is missing for a single video, so fall back to autonumber.
    offset = start - 1
    if offset:
        index = f"%(playlist_index+{offset},autonumber)02d"
    else:
        index = "%(playlist_index,autonumber)02d"

    return {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(folder, f"{index} - %(title)s.%(ext)s"),
        "autonumber_start": start,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": str(quality),
        }],
        "keepvideo": False,
        "ignoreerrors": True,
        "quiet": True,
        "no_warnings": True,
    }


def download(cfg, links):
    """Download links as mp3. Returns 0 if everything worked, non-zero otherwise."""
    folder = cfg.get("folder") or DEFAULT_FOLDER
    os.makedirs(folder, exist_ok=True)

    with YoutubeDL(build_opts(cfg)) as ydl:
        return ydl.download(links)
