"""Rational certificate for diagonal sampling on the grid of height four."""

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

HERE = Path(__file__).resolve().parent
H = F(1, 16)
A = 99999
B = 86126


def verify_prices():
    rows = [
        list(map(int, line.split()))
        for line in (HERE / "prices.txt").read_text().splitlines()
    ]
    rows.sort(key=lambda r: F(r[1], r[2]))
    events = defaultdict(F)
    ends = {H, F(1), F(4)}
    a = H
    for k, p, q, n, *w in rows:
        b = F(p, q)
        assert 1 <= p <= q <= 100 and a < b
        assert k * b <= 1 <= (k + 1) * a
        assert n * b <= 4 <= (n + 1) * a
        assert 1 <= k <= n == len(w) <= 63
        assert all(0 <= v <= 1000000 for v in w)
        for m, price in enumerate(w, 1):
            events[m * a] += F(price, m)
            events[m * b] -= F(price, m)
            ends.update((m * a, m * b))
        a = b
    assert a == 1 and min(ends) == H and max(ends) == 4
    value = F(0)
    low, high = [], []
    for x in sorted(ends):
        value += events[x]
        if x < 1:
            low.append(value)
        elif x < 4:
            high.append(value)
        else:
            assert value == 0
    assert min(low) >= A and max(high) <= B
    print(f"{len(ends) - 1} intervals, lower {A}, upper {B}")
    with TemporaryDirectory() as td:
        exe = Path(td) / "cover"
        run(
            [
                "c++",
                "-O3",
                "-std=c++20",
                "-Wall",
                "-Wextra",
                str(HERE / "cover.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        payload = (
            str(len(rows))
            + "\n"
            + "\n".join(" ".join(map(str, line)) for line in rows)
            + "\n"
        )
        result = run([str(exe)], input=payload, check=True, text=True, stdout=-1)
        assert result.stdout.startswith(f"{len(rows)} price lists verified in ")
        print(result.stdout.strip())


def verify_constants():
    def lower_bound(x, u):
        return (1 - x * x) * (u - 1) / (u + 1)

    # For u>1 put t=(u-1)/(u+1). Then log(u)>=2(t+t^3/3).
    assert 6 * (1 - H / 2) ** 2 > (1 + H / 2) * F(7, 3) ** 2
    assert lower_bound(H, 2 * (1 - H)) > F(10, 33)
    t = F(2, 5)
    assert (1 - (H / 2) ** 2) * (t + t**3 / 3) > F(2, 5)
    assert F(B, A) + F(11, 5) * H < 1
    print("Both low-range bounds and the strict final inequality passed")


if __name__ == "__main__":
    verify_prices()
    verify_constants()
