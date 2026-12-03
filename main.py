#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entrypoint (muhsaf).

Copies the bundled kitten photo (kitten.jpg, 1024x1024 JPEG) to the
grader output directory as entry.png. The competition gate accepts
PNG/JPEG at /output/entry.png (<= 1 MiB, <= 1024x1024); the photo is
an AI-generated ginger tabby, which the rules allow explicitly.

Pure Python 3.13 stdlib, deterministic, no network, no randomness.
Paths resolve from this file's location, never from the CWD, so the
program works when the grader runs it from /.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "kitten.jpg"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
