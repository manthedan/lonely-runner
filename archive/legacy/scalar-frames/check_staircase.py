"""Finite probability checks for the two frame arguments, Python 3.10+."""

from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def rows(p, q, units):
    """A regularized local selection step, with every subset of active rows."""
    slopes = tuple(range(-(p // 2), -(p // 2) + min(p - 1, 5)))
    checks = 0
    for active in range(1 << len(slopes)):
        counts = [[0] * q for _ in slopes]
        for b in units:
            for a in range(0, q, p):
                # No choice has alpha=b, beta=a. Choosing row i has
                # beta=b and J_i=a. Each choice is one of p equal tickets.
                for j, r in enumerate(slopes):
                    counts[j][(b + r * a) % q] += p - active.bit_count()
                for i, s in enumerate(slopes):
                    if active >> i & 1:
                        for j, r in enumerate(slopes):
                            counts[j][(a + (r - s) * b) % q] += 1
        for j, row in enumerate(counts):
            if active >> j & 1:
                assert row == [len(units)] * q
            else:
                assert row == [q if x % p else 0 for x in range(q)]
            checks += 1
    return checks


def density(p, depth, q, units):
    """The local tail bound for a finite prime power, including n=0."""
    checks = 0
    for a in range(depth + 1):
        step = p**a
        for m in range(1, 2 * p + 2):
            for n in range(-p, p + 1):
                counts = [0] * q
                for alpha in units:
                    for beta in range(0, q, step):
                        counts[(m * alpha + n * beta) % q] += 1
                total = len(units) * (q // step)
                assert sum(counts) == total
                for j, multiplicity in enumerate(counts):
                    bound = gcd(q, j, n * step)
                    assert not multiplicity or m % bound == 0
                    assert (p - 1) * q * multiplicity <= p * bound * total
                checks += 1
    return checks


def conditional(p, q, units):
    """Every off-line law given a permitted central index is unit-invariant."""
    checks = 0
    for d in range(1, 13):
        cut = p * gcd(d, q) if p <= 12 else 1
        if cut > q:
            continue
        for alpha in range(0, q, cut):
            choices = units if alpha % p == 0 else range(q)
            for e in range(-4, 5):
                counts = [0] * q
                for beta in choices:
                    counts[(e * alpha + d * beta) % q] += 1
                assert sum(counts) == len(choices)
                for j in range(q):
                    assert counts[j] == counts[gcd(q, j) % q]
                if cut > 1:
                    assert all(
                        (n > 0) == (gcd(q, j) == gcd(q, d))
                        for j, n in enumerate(counts)
                    )
                checks += 1
    return checks


def main():
    a = b = c = 0
    for p, depth in ((2, 5), (3, 4), (5, 2), (7, 2), (13, 2)):
        q = p**depth
        units = [x for x in range(q) if x % p]
        a += rows(p, q, units)
        b += density(p, depth, q, units)
        c += conditional(p, q, units)
    print(f"{a} row laws, {b} local density bounds, {c} conditional laws")


if __name__ == "__main__":
    main()
