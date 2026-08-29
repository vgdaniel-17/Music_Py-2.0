# Music PY 2.0

Downloads YouTube/Facebook links as mp3, driven from a terminal menu. You pick
an output folder and a source (playlist URL, a file of links, or a single link),
and the tracks are saved numbered in playlist order.

## Requirements

- Python 3
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- ffmpeg on your PATH (used for the mp3 conversion)

```bash
pip install yt-dlp
```

## Running

```bash
python main.py
```

## Layout

```
musicpy/
  ui.py       terminal menu, no yt-dlp knowledge
  core.py     builds the yt-dlp options and runs the download
  links.py    read_links(path) -> list of unique links
tests/        pytest tests for read_links
old/          the pre-2.0 scripts, kept for reference
main.py       entry point
links.txt     links to download, one per line
```

## Numbering

Files are named `NN - Title.mp3` straight from the output template, using
`playlist_index`, so they keep the playlist's own order. The start number is
configurable from the menu, which is useful when you are adding to a folder that
already has tracks in it.

This replaces the pre-2.0 approach of renaming files after the download, which
sorted them alphabetically (losing the playlist order) and re-prefixed the
already-numbered files on a second run.

## Tests

```bash
pip install pytest
python -m pytest tests/
```

## Status

The `old/` scripts still work standalone and each supports `--help`. See
`old/download_playlist_mp3.py` for the playlist-to-mp3 flow that `core.py` is
based on.
