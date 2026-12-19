"""Exact indexing and advance of the shifted ordinary-center detectors."""

from fractions import Fraction as F
from math import ceil, floor


def verify_entries():
    n_entries = deleted = 0
    # D=3, L=4, speed ratio up to 7, d up to 10.
    N = 1024
    D, L, D1 = 3, 4, 8
    for v in (1, 29, 101):
        for x in (F(1, 3), F(19, 10), F(7)):
            B = v / x
            for d in range(1, 11):
                for n in range(-29, 30):
                    k = ceil(F(n, d))
                    j = d * k - n
                    assert 0 <= j < d
                    assert n == d * k - j
                    u = F(n, d * v)
                    r = -n % (d * d)
                    assert r == (-d * k + j) % (d * d)
                    for s in (F(-12), F(-8), F(-1, 2), F(2)):
                        T = u + s / (N * B)
                        ordinary = N * B * (T - F(k, v))
                        assert s == ordinary + N * j / (d * x)
                        for d0 in range(1, d + 1):
                            if d % d0:
                                continue
                            low_denominator = (d0 * v * u).denominator == 1
                            assert low_denominator == (r % (d // d0) == 0)
                            n_entries += 1
                            if low_denominator and abs(s) <= D1:
                                deleted += 1
                                continue
                            assert ordinary < -D - L
    print(f"{n_entries} detector identities with {deleted} excluded entries")


def common_reporting():
    cases = 0
    g = F(1, 6)
    rho = F(1, 23)
    for k in range(-500, 501):
        S = F(k, 251)
        target = g * floor(S / g)
        if S <= target + rho:
            continue
        for z in range(1, 10):
            q = S - rho * z / 10
            assert S - rho < q < S
            assert g * floor(q / g) == target and 0 < S - target < g
            cases += 1
    print(f"{cases} reports rounded to their common earlier offset")


if __name__ == "__main__":
    verify_entries()
    common_reporting()
