"""Check the additional four sums and the obstruction at one half."""

import argparse
import runpy
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify_obstruction():
    all_points = set(range(7))
    zero = {0}
    p = {1, 2, 4}
    n = {3, 5, 6}
    cases = ((10, all_points, zero), (7, zero | p, zero | n), (12, zero, zero | n))
    excess = units = 0
    for i, (cell, a, b) in enumerate(cases):
        excess += (0 in a) + (0 in b) - 1
        units += len(a - zero) + len(b - zero) - 6
        pairs = [
            (x, y) for x, y in product(a, b) if (x or y) and (x + y) % 7 in zero | p
        ]
        d = {(y - x) % 7 for x, y in pairs}
        u = {2 * x % 7 for x, _ in pairs}
        if i == 2:
            assert cell >= 12 and not d
        else:
            j, a1, b1 = cases[i + 1]
            assert 7 <= cell < 11 and j in (26 - 2 * cell, 27 - 2 * cell)
            assert a1 == all_points - d and b1 == all_points - u
    assert (excess, units) == (3, -3)
    print("Obstruction rows", len(cases), "loss coefficients", excess, units)


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("papers", nargs="?", type=Path, default=ROOT.parent)
    papers = parser.parse_args().papers
    helper = runpy.run_path(
        str(papers / "bounded-height" / "seven-powers" / "check.py")
    )
    certificates = [
        ("foura", 2, (1, 2, 3, 4), 65, 47),
        ("fourb", 3, (2, 3, 4, 5), 4, 3),
        ("fourc", 3, (1, 2, 3, 5), 728686509681, 500000000000),
        ("fourd", 3, (1, 3, 4, 5), 1420873889111, 1000000000000),
    ]
    assert {row[2] for row in certificates} == {
        s for s in combinations(range(1, 6), 4) if 3 in s
    }
    helper["check_arcs"]()
    for name, e, offsets, a, b in certificates:
        assert Fraction(a, a + 6 * b) >= Fraction(2, 11)
        folder = ROOT if name == "fourd" else papers / "seven-quarter"
        helper["replay"](
            7, e, {t - e for t in offsets}, (a,) + (b,) * 6, folder / (name + ".gz")
        )
    verify_obstruction()


if __name__ == "__main__":
    main()
