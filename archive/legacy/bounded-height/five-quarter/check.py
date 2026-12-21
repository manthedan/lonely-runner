"""The remaining one-quarter cases on powers of five."""

import argparse
import subprocess
import tempfile
from itertools import product
from pathlib import Path

BASE = Path(__file__).resolve().parent
COUNTS = BASE.parent / "five-counts"

STRICT = [
    "11155",
    "15115",
    "51115",
    "11245",
    "12145",
    "14125",
    "14215",
    "21145",
    "24115",
    "41125",
    "41215",
    "42115",
    "11335",
    "13135",
    "13315",
    "21235",
    "21325",
    "22135",
    "22315",
    "23125",
    "23215",
    "31135",
    "31225",
    "31315",
    "32125",
    "32215",
    "33115",
]
LOOSE = [
    "02135",
    "03125",
    "02225",
    "11145",
    "12315",
    "14115",
    "12125",
    "11235",
    "13215",
]
ALTERNATING = ["12235", "01125", "13225", "02115"]


def coverage():
    def digits(s):
        assert len(s) == 5 and s[-1] == "5"
        return tuple(map(int, s[:4]))

    def le(a, b):
        return all(i <= j for i, j in zip(a, b))

    strict = [digits(p) for p in STRICT]
    loose = [digits(p) for p in LOOSE]
    alternating = [
        (digits(p), digits(q)) for p, q in zip(ALTERNATING[::2], ALTERNATING[1::2])
    ]
    total = special = 0
    for f in product(range(5), repeat=4):
        if sum(f) > 4:
            continue
        total += 1
        if f[2] >= 3 or f in [digits(w) for w in ("01115", "01215", "11115")]:
            special += 1
            continue
        bound = tuple(i + 1 for i in f)
        if any(le(bound, p) for p in strict):
            continue
        assert sum(f) == 4
        for h in product(range(3), repeat=4):
            if h.count(2) >= 2 or (h.count(2) and h.count(1) >= 2):
                continue
            a = tuple(i + (j >= 1) for i, j in zip(f, h))
            b = tuple(i + (j >= 2) for i, j in zip(f, h))
            if any(le(a, p) for p in loose):
                continue
            assert any(le(a, p) and le(b, q) for p, q in alternating), (f, h)
    print(
        total,
        "floor words,",
        special,
        "reserved for the progression argument",
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cxx", default="g++")
    parser.add_argument(
        "--only", choices=["coverage", "strict", "loose", "alternating"]
    )
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Use assertions.")
    coverage()
    if args.only == "coverage":
        return
    code = (COUNTS / "count5.cpp").read_text()
    test = "mode=='S' && fd[q]>0"
    local = "int u=L.u[fu[q]][s][y];"
    assert code.count(test) == code.count(local) == 1
    code = code.replace(test, test + " && q!=4")
    code = code.replace(
        local, local + "\n                    if(q!=4&&fu[q]==5)u=std::max(u,s+y-6);"
    )
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "check.cpp"
        program = Path(tmp) / "check"
        source.write_text(code)
        subprocess.run(
            [args.cxx, "-std=c++20", "-O3", "-march=native", source, "-o", program],
            check=True,
        )
        for name, mode, words in [
            ("loose", "s", LOOSE),
            ("alternating", "A", ALTERNATING),
            ("strict", "S", STRICT),
        ]:
            if args.only in (None, name):
                subprocess.run([program, "4", "3", "5", mode, "0", *words], check=True)


if __name__ == "__main__":
    main()
