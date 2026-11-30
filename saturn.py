#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Run the Mednafen Saturn fork with an isolated profile."""

import argparse
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import time


def input_file(value):
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        raise argparse.ArgumentTypeError(f"file does not exist: {path}")
    return path


def positive_int(value):
    try:
        count = int(value)
    except ValueError:
        count = 0
    if not 0 < count <= (1 << 64) - 1:
        raise argparse.ArgumentTypeError("expected a positive frame count")
    return count


def executable(value):
    found = shutil.which(os.path.expanduser(str(value)))
    if not found:
        raise ValueError(f"executable not found: {value}")
    return str(Path(found).resolve())


def parse_args():
    ops = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    replay = commands.add_parser("replay", help="run a fixed number of frames")
    gdb = commands.add_parser("gdb", help="debug the master SH-2 with GDB")
    for command in (replay, gdb):
        command.add_argument("disc", type=input_file)
        command.add_argument("output", type=Path, help="new directory for this run")
        command.add_argument("--bios", type=input_file, required=True)
        command.add_argument("--mednafen", default=os.environ.get("MEDNAFEN_BIN", ops / ".local/build/src/mednafen"))
        command.add_argument("--input", type=input_file, help="frame-based gamepad script")
        command.add_argument("--from-state", type=input_file, help="start from a Mednafen save state")
    replay.add_argument("--frames", type=positive_int, required=True)
    replay.add_argument("--record", action="store_true", help="also write video and sound to saturn.mov")
    replay.add_argument("--save-state", action="store_true", help="also write final.mc")
    gdb.add_argument("--gdb", default=os.environ.get("GDB_BIN", "gdb-multiarch"))
    gdb.add_argument("--commands", type=input_file, help="GDB command file")
    gdb.add_argument("--batch", action="store_true", help="exit after processing GDB commands")
    return parser.parse_args()


def run(args):
    mednafen = executable(args.mednafen)
    gdb = executable(args.gdb) if args.mode == "gdb" else None
    output = args.output.expanduser().resolve()
    output.mkdir(parents=True)
    env = os.environ.copy()
    env["MEDNAFEN_HOME"] = str(output / "mednafen")
    env.pop("MEDNAFEN_ALLOWMULTI", None)

    media = ["-ss.bios_jp", str(args.bios), "-ss.bios_na_eu", str(args.bios),
             "-ss.correct_aspect", "0"]
    if args.input:
        media.extend(["-ss.input-script", str(args.input)])
    if args.from_state:
        media.extend(["-ss.load-state", str(args.from_state)])
    media.append(str(args.disc))

    if gdb:
        target = [mednafen, "-ss.gdb-stdio", *media]
        command = [gdb, "-nx", "-ex", "set pagination off", "-ex", "set architecture sh2",
                   "-ex", "set endian big", "-ex", "target remote | exec " + shlex.join(target)]
        if args.batch:
            command.append("-batch")
        if args.commands:
            command.extend(["-x", str(args.commands)])
        return subprocess.run(command, env=env, check=False).returncode

    command = [mednafen, "-ss.batch-frames", str(args.frames), "-ss.snapshot", str(output / "final.png")]
    if args.save_state:
        command.extend(["-ss.save-state", str(output / "final.mc")])
    recording = output / "saturn.partial.mov"
    if args.record:
        command.extend(["-qtrecord", str(recording),
                        "-qtrecord.w_double_threshold", "0", "-qtrecord.h_double_threshold", "0"])

    started = time.monotonic()
    log_path = output / "mednafen.log"
    with log_path.open("w") as log:
        result = subprocess.run(command + media, env=env, stdout=log, stderr=subprocess.STDOUT, check=False)
    if result.returncode:
        print(f"Mednafen exited with status {result.returncode}. See {log_path}", file=sys.stderr)
        return result.returncode

    if args.record:
        recording.rename(output / "saturn.mov")
    print(f"{args.frames} frames in {time.monotonic() - started:.2f} s. Output: {output}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(run(parse_args()))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
