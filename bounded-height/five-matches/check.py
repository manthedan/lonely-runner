"""Replay the price inequalities and verify both upper-bound paths."""

import lzma
import shutil
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify_path(allowed, rows, bound):
    """Only first classes are used. Loss is affine in mass on the zero class."""
    universe = set(range(5))
    total = [0, 0]
    for k, (i, a, b) in enumerate(rows):
        a, b = set(a), set(b)
        assert a <= universe and b <= universe
        pairs = [(r, s) for r in a for s in b if (r or s) and (r+s) % 5 in allowed]
        u = {2*r % 5 for r, s in pairs}
        d = {(s-r) % 5 for r, s in pairs}
        if i < 4 or i >= 11:
            u = {2*r % 5 for r in a}
        if k+1 < len(rows):
            j, c, f = rows[k+1]
            if i < 7:
                assert j in (2*i, 2*i+1)
            else:
                assert j in (26-2*i, 27-2*i)
                u, d = d, u
            assert not set(c) & u and not set(f) & d
        else:
            assert i in (12, 13) and not d
        for t, support in enumerate(({0}, universe-{0})):
            total[t] += len(a & support)+len(b & support)-len(support)
    z, v = total
    assert z > 0 and v < 0 and F(-v, 4*z-v) == bound


def examples():
    all_digits = tuple(range(5))
    verify_path(all_digits, [(6, all_digits, (0,)), (12, (0,), (0,))], F(1, 3))
    verify_path((0, 1, 2, 3), [
        (1, (0, 2), all_digits), (2, (2, 3), (0,)),
        (4, (0, 2, 3), (0, 4)), (8, (0, 2, 3), (0, 4)),
        (10, (0, 4), (0,)), (6, all_digits, all_digits), (12, (), ()),
    ], F(3, 11))
    gain = ((F(18, 25)-F(17, 25))*(F(4, 15)-F(1, 5))
            + (F(4, 5)-F(18, 25))*(F(3, 11)-F(1, 5))
            + F(1, 5)*(F(1, 3)-F(1, 5)))
    assert gain == F(29, 825) and F(1, 25)-gain == F(4, 825)
    assert gain + (F(17, 25)-F(167, 275))*(F(4, 15)-F(1, 5)) == F(1, 25)
    print("Verified both sharpness paths and the averaging calculation", flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    examples()
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        src, exe, data = ROOT/"verify.cpp", folder/"verify", folder/"prices"
        subprocess.run(["c++", "-std=c++17", "-O3", str(src), "-o", str(exe)], check=True)
        with lzma.open(ROOT/"prices.xz", "rb") as raw, data.open("wb") as out:
            shutil.copyfileobj(raw, out)
        assert data.stat().st_size == 5*6**10
        subprocess.run([str(exe), str(data), str(ROOT/"flags.txt"),
                        str(ROOT/"charges.txt")], check=True)


if __name__ == "__main__":
    main()
