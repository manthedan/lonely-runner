"""Check the omission cover and rebuild the finite path certificates."""

import argparse
import subprocess
import tempfile
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent
COUNTS = BASE.parent / "five-counts"

PUBLISHED = ["11235", "11352", "21135", "21153", "21351"]
STATIONARY = ["10522", "01522", "31251", "31125", "31152", "11253", "41115"]
ALTERNATING = [
    "21225",
    "10115",
    "21522",
    "10511",
    "12225",
    "01115",
    "11325",
    "00215",
    "11523",
    "00512",
    "11532",
    "00521",
    "21252",
    "10151",
]
PAIRS = {2: ("11451", "00350"), 3: ("11145", "00035"), 4: ("11154", "00053")}


def rotations(x):
    for h in range(1, 5):
        yield tuple(x[h * i % 5] for i in range(5))


def cover():
    ordinary = [(x, x) for x in PUBLISHED + STATIONARY]
    ordinary += list(zip(ALTERNATING[::2], ALTERNATING[1::2]))
    limits = []
    for p, q in ordinary:
        for x, y in zip(rotations(tuple(map(int, p))), rotations(tuple(map(int, q)))):
            limits.append(x + y)
    special = {tuple(map(int, q)) for p, q in PAIRS.values()}
    total = cuts = 0
    for f in product(range(6), repeat=5):
        if f[0] == 5 or f.count(5) != 1 or sum(f) >= 9:
            continue
        for h in product(range(3), repeat=5):
            if h[f.index(5)]:
                continue
            a, b = h.count(1), h.count(2)
            if 2 * sum(f) + b + min(a // 2, b) >= 17:
                continue
            x = tuple(i + (j > 0) for i, j in zip(f, h))
            y = tuple(i + (j > 1) for i, j in zip(f, h))
            total += 1
            if any(all(i <= j for i, j in zip(x + y, bound)) for bound in limits):
                continue
            assert any(r in special for r in rotations(f)), (f, h)
            cuts += 1
    print(
        "Covered",
        total,
        "omission patterns including",
        cuts,
        "special cases",
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", choices=("cover", "ordinary", "2", "3", "4"))
    parser.add_argument("--cxx", default="g++")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    cover()
    if args.only == "cover":
        return
    with tempfile.TemporaryDirectory() as path:
        work = Path(path)

        def run(*cmd):
            subprocess.run(list(map(str, cmd)), cwd=work, check=True)

        compiler = [args.cxx, "-std=c++20", "-O3", "-march=native"]
        if args.only in (None, "ordinary"):
            prog = work / "ordinary"
            run(*compiler, COUNTS / "count5.cpp", "-o", prog)
            run(prog, 16, 11, 5, "s", 0, *STATIONARY)
            run(prog, 16, 11, 5, "A", 0, *ALTERNATING)
            if args.only:
                return
        import sys

        sys.path.insert(0, str(BASE))
        from projections import tables

        tables(work, PAIRS.values())
        prog = work / "ring"
        run(*compiler, "-I", COUNTS, BASE / "ring.cpp", "-o", prog)
        for e in PAIRS:
            if args.only in (None, str(e)):
                run(prog, e)
    print("All requested calculations verified.")


if __name__ == "__main__":
    main()
