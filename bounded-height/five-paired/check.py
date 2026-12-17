"""Rebuild the omission-word cover, projection tables and path inequalities."""
import argparse
import subprocess
import tempfile
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent
PREVIOUS = BASE.parent / "five-counts"

PUBLISHED = ["11235", "11352", "21135", "21153", "21351"]
STATIONARY = ["00325", "00523", "00532", "11145", "11253", "11451", "11522", "31125", "31152", "31251", "41115"]
ALTERNATING = ["11325", "00215", "11523", "00512", "11532", "00521", "12225", "01115", "21252", "10151", "21522", "10511", "21225", "10115"]
PREFIXES = ("001", "010", "100")
PLAIN = [(p+"54", p+"53") for p in PREFIXES] + [("11154", "00053")]
TILTED = [(p+"54", "00054") for p in PREFIXES]


def rotations(a, b):
    for h in range(1, 5):
        yield tuple(a[h*i % 5] for i in range(5)), tuple(b[h*i % 5] for i in range(5))


def cover():
    regular = [(x, x) for x in PUBLISHED+STATIONARY]
    regular += list(zip(ALTERNATING[::2], ALTERNATING[1::2]))
    regular += PLAIN
    bounds = []
    for x, y in regular:
        bounds.extend(rotations(tuple(map(int, x)), tuple(map(int, y))))
    tilt = [(tuple(map(int, x)), tuple(map(int, y))) for x, y in TILTED]
    total = 0
    for f in product(range(6), repeat=5):
        if f[0] == 5 or f.count(5) != 1 or sum(f) >= 9:
            continue
        for h in product(range(3), repeat=5):
            if h[f.index(5)]:
                continue
            a, b = h.count(1), h.count(2)
            if 2*sum(f)+b+min(a//2, b) >= 18:
                continue
            x = tuple(i+(j > 0) for i, j in zip(f, h))
            y = tuple(i+(j > 1) for i, j in zip(f, h))
            total += 1
            if any(all(i <= j for i, j in zip(x+y, u+v)) for u, v in bounds):
                continue
            pair = next((u, v) for u, v in rotations(x, y) if u[3] == v[3] == 5 and u[4] == v[4] == 4)
            assert pair in tilt or pair[0] == pair[1] == (0, 0, 0, 5, 4), pair
    print("Covered", total, "omission patterns", flush=True)


def tables(work):
    import sys
    sys.path.insert(0, str(BASE))
    from digits import scalar, write_direct, write_fold
    scalar()
    for x, y in PLAIN+TILTED:
        write_direct(work/(x+y+".txt"), x, y)
    for i, name in enumerate(("zero", "middle", "upper1", "upper2", "tilt")):
        if i in (1, 2, 3):
            write_direct(work/(name+".txt"), "00054", "00054", i)
        write_fold(work/(name+"fold.txt"), i)
    write_direct(work/"low.txt", "11154", "00054", 0)
    print("Reconstructed projection tables", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", choices=("cover", "ordinary", "plain", "high", "low"))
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
            prog = work/"ordinary"
            run(*compiler, PREVIOUS/"count5.cpp", "-o", prog)
            run(prog, 7, 5, 5, "s", 0, *STATIONARY)
            run(prog, 7, 5, 5, "a", 0, *ALTERNATING)
            if args.only:
                return
        tables(work)
        prog = work/"paired"
        run(*compiler, "-I", PREVIOUS, BASE/"paired.cpp", "-o", prog)
        for name in ("high", "low", "plain"):
            if args.only in (None, name):
                run(prog, name)
    print("All requested calculations verified.")


if __name__ == "__main__":
    main()
