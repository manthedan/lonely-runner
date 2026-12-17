"""Replay the ten missing-class profile cases above density 7/10."""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=BASE.parent)
    parser.add_argument("--cxx", default="g++")
    parser.add_argument("--only", choices=("coverage", "ordinary", "paired", "tables"))
    parser.add_argument("--case", choices=("15113", "11513", "11153"))
    args = parser.parse_args()
    counts = args.root.resolve() / "five-counts"
    paired = args.root.resolve() / "five-paired"
    sys.path[:0] = [str(BASE), str(paired)]
    from coverage import ALTERNATING, PAIRED, cover

    cover()
    if args.only == "coverage":
        return

    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        flags = [args.cxx, "-O3", "-march=native", "-std=c++20"]

        def run(*cmd):
            subprocess.run(list(map(str, cmd)), cwd=base, check=True)

        if args.only in (None, "ordinary") and not args.case:
            run(*flags, counts / "count5.cpp", "-o", base / "ordinary")
            words = [s for pair in ALTERNATING for s in pair]
            run(base / "ordinary", 3, 2, 5, "a", 0, *words)
        if args.only == "ordinary":
            return
        from digits import scalar
        from half import write_direct, write_fold

        scalar()
        write_fold(base / "fold.txt")
        for p, q in PAIRED:
            write_direct(base / (p + q + ".txt"), p, q)
        print("Projection tables reconstructed.", flush=True)
        if args.only == "tables":
            return
        markers = (paired / "markers.hpp").read_text()
        old = "return i ? 5 : 7;"
        assert markers.count(old) == 1
        (base / "markers.hpp").write_text(markers.replace(old, "return i ? 2 : 3;"))
        src = (paired / "paired.cpp").read_text().split("int main(")
        assert len(src) == 2
        program = (
            src[0]
            + """
int main(int argc, char **argv) {
    assert(argc == 3);
    static const Decode dec(3, 2);
    string p = argv[1], q = argv[2];
    const Prices prices(dec, p, q);
    run(prices, p+q, "fold");
}
"""
        )
        (base / "check.cpp").write_text(program)
        prog = base / "check"
        run(*flags, "-I", counts, "-I", paired, "check.cpp", "-o", prog)
        for p, q in PAIRED:
            if args.case in (None, p):
                run(prog, p, q)
        print("All requested inequalities verified.")


if __name__ == "__main__":
    main()
