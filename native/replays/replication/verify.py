"""Replay the exact examples, proof certificates and dependency checks."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
NATIVE = ROOT.parents[1]
if NATIVE.name != "native":
    NATIVE = ROOT.parent.joinpath("native")  # reproduce_all.py's isolated tree


def jobs():
    for pattern in ("chair/*/verify.py", "r[1-4]/*/verify.py",
                    "references/previous/verify.py", "routes*/check.py"):
        for program in ROOT.glob(pattern):
            yield program, program.with_name("results.txt")
    for name, output in (("chair/switch/menu.py", "menu.txt"),
                         ("chair/beyond/bounds.py", "bounds.txt"),
                         ("chair/consecutive/bounds_full.py", "bounds.txt"),
                         ("example42.py", "example42.txt")):
        program = ROOT.joinpath(name)
        yield program, program.with_name(output)


def replay(job):
    program, expected = job
    name = program.relative_to(ROOT).as_posix()
    args = [str(NATIVE)] if name == "r1/product/verify.py" else []
    output = subprocess.check_output(
        [sys.executable, "-OB", "-S", program.name, *args],
        cwd=program.parent, env=dict(os.environ, PYTHONPATH=str(NATIVE)))
    if output != expected.read_bytes():
        raise ValueError(f"{name} disagrees with {expected.relative_to(ROOT)}")
    return name


if __name__ == "__main__":
    tasks = sorted(jobs())
    if len(tasks) != 30 or not NATIVE.joinpath("oracle.py").is_file():
        raise RuntimeError("Expected 30 replay jobs and native/oracle.py")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for program in pool.map(replay, tasks):
            print("PASS", program, flush=True)
