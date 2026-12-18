"""Check the four unit sums and the corresponding weights."""

import runpy
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CERTS = (
    ("foura", 2, (1, 2, 3, 4), 65, 47),
    ("fourb", 3, (2, 3, 4, 5), 4, 3),
    ("fourc", 3, (1, 2, 3, 5), 728686509681, 500000000000),
)


def check(path):
    units = range(1, 7)
    all_sets = {
        tuple(sorted((k * i) % 7 for i in L)) for k in units for _, _, L, _, _ in CERTS
    }
    assert all_sets == set(combinations(units, 4))
    c = [1] + [0] * 6
    for i in CERTS[2][2]:
        for _ in range(3):
            c = [1] + [(c[k] + i * c[k - 1]) % 7 for k in range(1, 7)]
    assert c[6] == 3
    print("Four-class sets verified", len(all_sets))
    helper = runpy.run_path(str(path / "check.py"))
    helper["check_arcs"]()
    for name, e, L, a, b in CERTS:
        assert 11 * a >= 2 * (a + 6 * b)
        helper["replay"](
            7, e, {i - e for i in L}, (a,) + (b,) * 6, ROOT / (name + ".gz")
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    check(
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else ROOT.parent / "bounded-height" / "seven-powers"
    )
