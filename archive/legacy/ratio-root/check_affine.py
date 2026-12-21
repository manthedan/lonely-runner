"""Exact arithmetic in the affine example."""

import itertools
from fractions import Fraction as Q
from math import gcd


def cdf(x, a):
    """CDF of a U + (1-a)V for independent uniforms on [0,1]."""
    b = 1 - a
    return (
        max(0, x) ** 2 - max(0, x - a) ** 2 - max(0, x - b) ** 2 + max(0, x - 1) ** 2
    ) / (2 * a * b)


def main():
    tests = branches = 0
    for b in range(2, 41):
        for a in range(1, b):
            g = gcd(a, b)
            residues = sorted((a * k) % b for k in range(b))
            assert residues == sorted(list(range(0, b, g)) * g)
            assert (1 in residues) == (g == 1)
            branches += b
            for den in range(1, 11):
                d = Q((b + 3) * g, den * b)
                f = [cdf(1 - j * d / 2, Q(a, b)) for j in range(int(2 / d) + 2)]
                assert f[0] == 1 and f[-1] == 0
                assert all(z >= w for z, w in itertools.pairwise(f))
                assert d * sum(f[1:]) <= 1
                tests += 1
    delta = Q(1, 10**8)
    # For large N the coprime count is at least delta^3 N^3:
    # 8 (1 - sum_{j>=2} 1/j^2) >= 8(1 - 1/4 - 1/2).
    assert (240 * delta**2) ** 3 < 4 * delta**5
    for sign in [-1, 1]:
        h = Q(3, 4) + sign * 2 * delta
        assert abs(1 / h - Q(4, 3)) + delta < 10 * delta
    print("residue branches", branches)
    print("centered slices", tests)
    print("witness delta", delta)


if __name__ == "__main__":
    main()
