"""Reuse the exact arithmetic in raw-common for the remaining comparisons."""

from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
from sys import argv

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1]
module = run_path(str(root / "raw-common/check.py"))
x, y, z, u = (module[j] for j in ("X", "Y", "Z", "V"))
ell = Q(2, 5) * x
g = 1 - ell
r = 2 * ell * y
a = 1 - ell * y + ell * (1 - y) * z
t = ell * (1 - y) * (1 - z) * u
w = 1 + ell - r - t
d = -y + (1 - y) * (z + (1 - z) * u) + 2 * ell * y * y
rest = g * (-2 * a + 2 * a * a + 2 * a * t - t * t) - 2 * a * a * t - w**3
p = (a * a + 3 * a * t / 2) ** 2 + d * (
    rest - ell * (2 * a * a + 9 * a * t / 4 + a * t * t / 4)
)
q = ell * (6 * a * a - 16 * ell * d + 10 * a * t - a * t * t / 3) + rest
module["certify"]("large indicator", [p, q], True)
for lo, hi in [(940, 1000), (1000, 1050)]:
    for low in [True, False]:
        module["profiles"](Q(3, 20), Q(lo, 1000), Q(hi, 1000), low)
