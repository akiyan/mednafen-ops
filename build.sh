#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail

ops=$(cd -- "$(dirname -- "$0")" && pwd)
source_dir=$(realpath -- "${1:?Usage: build.sh MEDNAFEN_SOURCE [BUILD_DIR]}")
build_dir=$(realpath -m -- "${2:-$ops/.local/build}")
mkdir -p -- "$build_dir"
cd -- "$build_dir"

flac=--without-libflac
if pkg-config --exists 'flac >= 1.3.0'; then
    flac=--with-libflac
fi

"$source_dir/configure" "$flac" --enable-ss --enable-debugger \
    --disable-apple2 --disable-gb --disable-gba --disable-lynx --disable-md \
    --disable-nes --disable-ngp --disable-pce --disable-pce-fast --disable-pcfx \
    --disable-psx --disable-sasplay --disable-sms --disable-snes \
    --disable-snes-faust --disable-ssfplay --disable-vb --disable-wswan
make -j"${JOBS:-4}"
