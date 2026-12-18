"""Replay the seven-slope descent and all local certificates, using integers."""

import runpy
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CERTS = (
    ("certificate", 3, -3, 2, 1, Fraction(1, 4)),
    ("units", 3, -2, 175493986, 87958363, Fraction(87746993, 351622082)),
    ("mixed", 4, -2, 220755846369, 125000000000, Fraction(73585282123, 323585282123)),
)


def cover():
    checked = 0
    for u in product(range(5), repeat=7):
        s = sum(u)
        if 9 <= s < 14 - max(u):
            c = [1] + [0] * 6
            for i, count in enumerate(u):
                for _ in range(count):
                    c = [1] + [(c[k] + i * c[k - 1]) % 7 for k in range(1, 7)]
            assert any(c[s - 6 :])
            checked += 1
    print("Seven-direction base cases checked", checked)


def check(path):
    helper = runpy.run_path(str(path / "check.py"))
    helper["check_arcs"]()
    for name, e, lo, a, b, mass in CERTS:
        assert Fraction(a, a + 6 * b) == mass
        print("Mass", mass)
        helper["replay"](7, e, range(lo, 4), (a,) + (b,) * 6, ROOT / (name + ".gz"))
    assert CERTS[1][-1] > Fraction(24954, 100000)
    assert CERTS[1][-1] > CERTS[2][-1] > Fraction(2274, 10000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    cover()
    check(
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else ROOT.parent / "bounded-height" / "seven-powers"
    )
