"""Balanced missing classes at powers of five."""

import argparse
import subprocess
import sys
import tempfile
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent
COUNTS = BASE.parent / "five-counts"

# Ordinary 16/11 tables already checked by five-counts and five-ring.
OLD_S = [
    "11235",
    "11352",
    "21135",
    "21153",
    "21351",
    "10522",
    "01522",
    "31251",
    "31125",
    "31152",
    "11253",
    "41115",
]
OLD_A = [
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
STRICT = [
    "02035",
    "21235",
    "22315",
    "23215",
    "31135",
    "31225",
    "31315",
    "32215",
    "33115",
    "41125",
    "41215",
    "42115",
    "51115",
]
ALTERNATING = [
    "11325",
    "00315",
    "11325",
    "01215",
    "12135",
    "01035",
    "12135",
    "01125",
    "12225",
    "01125",
    "12225",
    "01215",
    "12225",
    "11115",
    "13125",
    "03015",
    "13225",
    "02115",
    "13315",
    "02205",
    "21325",
    "10215",
    "22125",
    "11115",
    "22135",
    "11025",
    "23125",
    "12015",
    "32125",
    "21015",
]
PAIRED = {
    "0022": (16, 11),
    "0202": (16, 11),
}


def digits(word):
    return tuple(map(int, word))


def le(p, q):
    return all(x <= y for x, y in zip(p, q))


def strict(f, p, word):
    return le(p, word) and all(a == 0 or x < a for x, a in zip(f, word[:4]))


def old_bounds():
    for x, y in [(s, s) for s in OLD_S] + list(zip(OLD_A[::2], OLD_A[1::2])):
        for h in range(1, 5):
            yield (
                tuple(digits(x)[i * h % 5] for i in range(5)),
                tuple(digits(y)[i * h % 5] for i in range(5)),
            )


def coverage():
    ordinary = list(old_bounds())
    ordinary.append((digits("03025"), digits("03025")))
    ordinary.extend(
        (digits(x), digits(y)) for x, y in zip(ALTERNATING[::2], ALTERNATING[1::2])
    )
    strict_words = list(map(digits, STRICT))
    checked = floors = separate = 0
    for f in product(range(5), range(3), range(3), range(3)):
        if sum(f) > 4:
            continue
        floors += 1
        maximal = tuple(i + 1 for i in f) + (5,)
        if max(f) <= 2 and sum(f) == 4:
            # Two independent eight-term configurations in five-tiers.
            separate += 1
            continue
        if f == digits("0101"):
            assert strict(f, maximal, digits("12125"))
            continue
        if f == digits("0021"):
            assert strict(f, maximal, digits("11325"))
        for h in product(range(3), repeat=4):
            a, b = h.count(1), h.count(2)
            minimum = min(10 * b, 5 * (a + b), 2 * (a + 3 * b))
            if 10 * sum(f) + minimum >= 44:
                continue
            checked += 1
            p = tuple(x + (j > 0) for x, j in zip(f, h)) + (5,)
            q = tuple(x + (j > 1) for x, j in zip(f, h)) + (5,)
            if any(le(p, x) and le(q, y) for x, y in ordinary):
                continue
            if any(strict(f, p, w) for w in strict_words):
                continue
            if (
                sum(f) == 3
                and a >= 2
                and b == 1
                and q in (digits("00225"), digits("02025"))
            ):
                continue
            # Split the last two cases at density 16/25.
            assert f == digits("0021") and strict(f, p, digits("00325")), (f, h)
            # Above this density the total fractional omission is < 1.
            if minimum < 10:
                assert b == 1 and q == digits("00225"), (f, h)
    assert floors == 55 and separate == 19
    print(floors, "floor words,", separate, "separate,", checked, "offset cases", flush=True)


def ordinary_source():
    s = (COUNTS / "count5.cpp").read_text()
    test = "mode=='S' && fd[q]>0"
    local = "int u=L.u[fu[q]][s][y];"
    both = "(mode=='A'||mode=='O') && t==0 && H[q]>J[q]"
    for token in (test, local, both):
        assert s.count(token) == 1
    s = s.replace(test, test + " && q!=4")
    s = s.replace(
        local, local + "\n                    if(q!=4&&fu[q]==5)u=std::max(u,s+y-6);"
    )
    return s.replace(both, both + " || (mode=='A' && 0<q && q<4 && fd[q]==3)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", choices=("cover", "ordinary", *PAIRED))
    parser.add_argument("--cxx", default="g++")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    coverage()
    if args.only == "cover":
        return
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        flags = [args.cxx, "-O3", "-march=native", "-std=c++20"]

        def run(*cmd):
            subprocess.run(list(map(str, cmd)), cwd=work, check=True)

        if args.only in (None, "ordinary"):
            prog = work / "ordinary"
            (work / "ordinary.cpp").write_text(ordinary_source())
            run(*flags, "ordinary.cpp", "-o", prog)
            run(prog, 16, 11, 5, "s", 0, "03025")
            run(prog, 16, 11, 5, "S", 0, *STRICT)
            run(prog, 16, 11, 5, "A", 0, *ALTERNATING)
            run(prog, 1, 1, 5, "S", 0, "11325")
            run(prog, 10, 7, 5, "S", 0, "00325")
            run(prog, 13, 9, 5, "S", 0, "12125")
            if args.only:
                return
        sys.path.insert(0, str(BASE))
        from projections import write

        prog = work / "paired"
        run(*flags, "-I", COUNTS, BASE / "balanced.cpp", "-o", prog)
        for q, prices in PAIRED.items():
            if args.only in (None, q):
                first = "".join(str(i + 1) for i in digits(q)) + "5"
                write(work / (first + ".txt"), first, q + "5")
                run(prog, first, q + "5", *prices)


if __name__ == "__main__":
    main()
