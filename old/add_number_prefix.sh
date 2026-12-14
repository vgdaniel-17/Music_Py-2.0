#!/bin/bash
# Prefix the mp3 files in a folder with numbers ("18 - ").
set -euo pipefail

usage() {
    echo "Usage: $0 [-d FOLDER] [-s START] [-n]"
    echo "  -d FOLDER  folder to process (default: current folder)"
    echo "  -s START   number to start from (default: 1)"
    echo "  -n         dry run, show the renames without performing them"
    exit 1
}

folder="."
start=1
dry_run=0

while getopts "d:s:nh" opt; do
    case "$opt" in
        d) folder="$OPTARG" ;;
        s) start="$OPTARG" ;;
        n) dry_run=1 ;;
        *) usage ;;
    esac
done

[[ -d "$folder" ]] || { echo "Not a folder: $folder" >&2; exit 1; }
[[ "$start" =~ ^[0-9]+$ ]] || { echo "START must be a number: $start" >&2; exit 1; }

shopt -s nullglob
files=("$folder"/*.mp3)

if (( ${#files[@]} == 0 )); then
    echo "No mp3 files in $folder" >&2
    exit 1
fi

i="$start"
for path in "${files[@]}"; do
    name="$(basename "$path")"
    new="$(printf '%02d - %s' "$i" "$name")"

    if [[ -e "$folder/$new" ]]; then
        echo "Already exists, skipping: $new" >&2
        continue
    fi

    if (( dry_run )); then
        echo "$name  ->  $new"
    else
        mv -- "$path" "$folder/$new"
    fi

    ((i++))
done

echo "Done."



