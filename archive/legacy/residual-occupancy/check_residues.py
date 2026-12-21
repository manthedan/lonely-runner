"""Finite adèle volume for shifted residue masks on a common integer period."""

from fractions import Fraction as F
from math import lcm


def radius(h, n, D, seed):
    return (h * seed + 3 * (n % D) ** 2 + 4 * (n % D) + seed**2) % 5


def compare(labels, D, seed):
    # Integral-dilation observations on sublists have union obtained by
    # merging gates at a repeated output label, taking the widest radius.
    tests = [(q, h) for q in [1, 2, 3] for h in labels if (q * h + h + seed) % 4]
    period = {}
    for q, h in tests:
        for n in range(D * q * h):
            z = F(n, q * h)
            period[z] = max(period.get(z, 0), F(2 * radius(h, n, D, seed), q * h * D))
    denom = lcm(*(D * q * h for q, h in tests))
    volume = F(0)
    ncenters = 0
    for j in range(denom):
        c = F(j, denom)
        width = F(0)
        for q, h in tests:
            n = D * q * h * c
            if n.denominator == 1:
                width = max(width, F(2 * radius(h, int(n), D, seed), D * q * h))
        if width:
            ncenters += 1
            assert width == period[D * c]
        volume += width
    assert volume == sum(period.values())
    assert volume <= 8 * len(tests)
    return len(period), ncenters


def main():
    n = m = k = 0
    for labels in (
        (1, 2, 4),
        (2, 3, 6),
        (3, 4, 6),
        (5, 10),
        (1, 2, 3, 4, 6),
        (2, 3, 5, 6),
    ):
        for D in range(1, 7):
            for seed in range(1, 9):
                a, b = compare(labels, D, seed)
                n += 1
                m += a
                k += b
    print("periods", n, "centers", m, "positive cones", k)
    n = 0
    for p in (2, 3, 5):
        for a in (1, 2, 3):
            for D in (1, 2, 3, 4, 5):
                if D % p == 0:
                    continue
                for h in range(p**a, 12 * p**a, p**a):
                    for j in range(p**a):
                        for z in range(D):
                            assert radius(h, z, D, 7) == radius(
                                h, z + D * h * j // p**a, D, 7
                            )
                            n += 1
    print("unchanged shifted residue tests", n)


if __name__ == "__main__":
    main()
