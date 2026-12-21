"""Replay the tables and arithmetic, including the upper reflection inputs."""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(label, command):
    print(label, flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def replay(reflection):
    ordinary = reflection / "ordinary.txt"
    tagged = reflection / "tag-rates.txt"
    python = [sys.executable, "-IB"]
    for script in ["check_constants.py", "check_affine.py", "check_geometry.py"]:
        run(script, [*python, script])
    run("check_endpoint.py", [*python, "check_endpoint.py", ordinary])
    with tempfile.TemporaryDirectory() as tmp:
        for src, args in [
            ("check_reverse.cpp", []),
            ("check_gap.cpp", []),
            ("check_tables.cpp", [ordinary, tagged]),
        ]:
            dest = Path(tmp) / "verify"
            subprocess.run(
                [
                    "c++",
                    "-std=c++17",
                    "-O3",
                    "-Wall",
                    "-Wextra",
                    "-pedantic",
                    src,
                    "-o",
                    dest,
                ],
                cwd=ROOT,
                check=True,
            )
            run(src, [dest, *args])
    run("../reflection/check.py", [*python, reflection / "check.py"])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--reflection", type=Path, default=ROOT.parent / "reflection")
    args = parser.parse_args()
    replay(args.reflection.resolve())
