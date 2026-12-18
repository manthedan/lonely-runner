"""Exact rational integration and lattice checks for the return moments."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, pairwise, product
from math import gcd, prod


def scalar(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def add_basis(basis, z):
    for p, x in basis.items():
        if z[p]:
            z = tuple(a * x[p] - z[p] * b for a, b in zip(z, x, strict=True))
    if any(z):
        basis[next(i for i, a in enumerate(z) if a)] = z
        return True
    return False


@cache
def frequency_set(v, T):
    k = len(v)
    u = int(T / (2 * k))
    rows = sorted(
        (a for a in product(range(-u, u + 1), repeat=k) if not scalar(v, a)),
        key=lambda a: max(map(abs, a)),
    )
    minima = []
    basis = {}
    for a in rows:
        if add_basis(basis, a):
            minima.append(max(map(abs, a)))
    assert len(rows) * prod(minima) <= 2**k * (2 * u) ** len(minima)
    return rows, minima


def partitions(V, T):
    points = {F(0), F(1)}
    for v in V:
        for j in range(v):
            for eps in (-1, 1):
                points.add(((j + eps / T) / v) % 1)
    points = sorted(points)
    for l, r in pairwise(points):
        t = (l + r) / 2
        hit = {v: round(v * t) for v in V if abs(v * t - round(v * t)) <= 1 / T}
        sizes = Counter(F(j, v) % 1 for v, j in hit.items())
        yield r - l, hit, sizes


def totient(n):
    return sum(gcd(n, i) == 1 for i in range(n))


def run(V, T):
    counts = Counter()
    for v in V:
        direct = Counter(sum(w <= v and j * w % v == 0 for w in V) for j in range(v))
        divisor = Counter()
        for d in range(1, v + 1):
            if v % d == 0:
                divisor[sum(w <= v and w % d == 0 for w in V)] += totient(d)
        assert direct == divisor
        counts["centers"] += v
    integrals = Counter()
    for area, hit, sizes in partitions(V, T):
        counts["intervals"] += 1
        for k in (2, 3, 4):
            integrals[k] += sum(n**k for n in sizes.values()) * area
            if len(sizes) < 2:
                continue
            for v in combinations_with_replacement(hit, k):
                m = tuple(hit[w] for w in v)
                if len({F(a, b) % 1 for a, b in zip(m, v, strict=True)}) == 1:
                    continue
                rows, minima = frequency_set(v, T)
                assert len(minima) <= k - 2
                assert all(scalar(a, m) == 0 for a in rows)
                counts["mixed"] += 1
                counts["relations"] += len(rows)
    for k in (2, 3, 4):
        rhs = 0
        for v in product(V, repeat=k):
            rhs += F(gcd(*v), max(v))
            counts["tuples"] += 1
        assert integrals[k] == 2 * rhs / T
    return counts


def main():
    counts = Counter()
    for V in [
        (1, 2, 3, 6, 8, 12),
        (3, 7, 11, 13, 19, 23),
        (2, 14, 21, 31, 41, 56),
        (1, 4, 5, 19, 58, 59, 60),
    ]:
        for T in (F(5, 2), F(11), F(17), F(35)):
            counts.update(run(V, T))
    for key in sorted(counts):
        print(key, counts[key])
    print("frequency sets", frequency_set.cache_info().currsize)


if __name__ == "__main__":
    main()
