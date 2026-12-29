#!/usr/bin/env bash
# Rebuild from the contributor's local source into a new directory.
set -euo pipefail

if [[ $# != 2 ]]; then
    echo "Usage: $0 SOURCE_720P50.mp4 NEW_OUTPUT_DIR" >&2
    exit 2
fi
src="$1"
out="$2"
here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
expected=ad50ba63ad78b9bb5a1a02dbd6d89ab3d06dc506281158e529da529961b93ed5
actual="$(sha256sum < "$src" | cut -d' ' -f1)"
if [[ "$actual" != "$expected" ]]; then
    echo "Source differs from the original 720p50 file. Verify the cuts and masks first." >&2
    exit 1
fi

tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra "$here/masks.cpp" -o "$tmp/mask"
mkdir -- "$out"

render() {
    local id="$1" first="$2" last="$3"
    local path="$out/ederson_0${id}_720p.mp4"
    ffmpeg -v error -nostdin -i "$src" -map 0:v:0 -an -sn -dn \
        -vf "trim=start_frame=$first:end_frame=$((last + 1)),setpts=PTS-STARTPTS" \
        -fps_mode passthrough -pix_fmt yuv420p -f rawvideo - |
        "$tmp/mask" "$id" |
        ffmpeg -v error -n -f rawvideo -video_size 1280x720 -framerate 50 \
            -pix_fmt yuv420p -i - -an -sn -dn -map_metadata -1 \
            -c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -color_range tv \
            -colorspace bt709 -color_trc bt709 -color_primaries bt709 \
            -movflags +faststart "$path"
    sha256sum "$path"
}
render 1 2110 2224
render 2 2601 2736
render 3 3083 3222
