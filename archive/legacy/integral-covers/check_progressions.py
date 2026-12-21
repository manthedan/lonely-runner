"""Exact residue classes for rational polynomial maps and a split prime example."""

from itertools import combinations, product
from math import comb, gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def factor(n):
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            yield p, e
        p += 1
    if n > 1:
        yield n, 1


def substitute(poly, r, step):
    # Coefficients are in order of increasing degree.
    return tuple(
        step**i * sum(comb(j, i) * r ** (j - i) * poly[j] for j in range(i, len(poly)))
        for i in range(len(poly))
    )


def evaluate(poly, x):
    value = 0
    for a in reversed(poly):
        value = value * x + a
    return value


def local(polys, p, exponent):
    # Divide out the largest common p-power up to the modulus.
    while exponent and all(a % p == 0 for poly in polys for a in poly):
        polys = tuple(tuple(a // p for a in poly) for poly in polys)
        exponent -= 1
    if exponent == 0:
        return [(0, 1)]
    active = [
        max(i for i, a in enumerate(poly) if a % p)
        for poly in polys
        if any(a % p for a in poly)
    ]
    out = []
    for c in range(p):
        if all(evaluate(poly, c) % p == 0 for poly in polys):
            child = tuple(substitute(poly, c, p) for poly in polys)
            out.extend((c + p * r, p * step) for r, step in local(child, p, exponent))
    assert len(out) <= min(active)
    return out


def check(polys, d):
    k = max(len(poly) - 1 for poly in polys)
    factors = list(factor(d))
    classes = [(0, 1)]
    for p, e in factors:
        merged = []
        for (r, m), (s, n) in product(classes, local(polys, p, e)):
            t = (s - r) * pow(m, -1, n) % n
            merged.append((r + m * t, m * n))
        classes = merged
    assert len(classes) <= k ** len(factors)
    residues = set()
    for r, step in classes:
        assert d % step == 0 and 0 <= r < step
        for poly in polys:
            assert all(a % d == 0 for a in substitute(poly, r, step))
        for x in range(r, d, step):
            assert x not in residues
            residues.add(x)
    expected = {
        x for x in range(d) if all(evaluate(poly, x) % d == 0 for poly in polys)
    }
    assert residues == expected
    return len(classes), len(residues)


def progression_checks():
    moduli = (1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 25, 27, 32, 36, 49, 60, 64, 72)
    families = [(poly,) for poly in product(range(-2, 3), repeat=4)]
    families.extend(product(product(range(-1, 2), repeat=3), repeat=2))
    families.extend(
        [
            ((0, -1, 0, 0, 1), (0, -1, 0, 0, 0, 0, 1)),
            ((0, 0, 0, 0, 1),),
            ((0, -24, 50, -35, 10, -1),),
            ((0, 0, -36, 0, 36), (0, 18, -18)),
        ]
    )
    pairs = [(polys, d) for polys in families for d in moduli]
    pairs.extend((polys, d) for polys in families[-4:] for d in (144, 784, 1728))
    results = [check(polys, d) for polys, d in pairs]
    print(
        f"{len(results)} systems, {sum(n for n, _ in results)} progressions,"
        f" {sum(r for _, r in results)} admissible residues"
    )


def unit_checks():
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    ground = set(primes)
    total = 0
    for j in range(1, 5):
        points = set()
        for left, right in product(
            combinations(primes[:4], j), combinations(primes[4:], j)
        ):
            a, b = prod(left), prod(right)
            assert gcd(a, b) == 1
            support = {p for p, _ in factor(a * b)}
            assert support <= ground and prod(support) == a * b
            assert max(a, b) <= primes[-1] ** j
            points.add((a, b))
        assert len(points) == comb(4, j) ** 2
        total += len(points)
    print(f"{total} distinct split-prime ratios")


if __name__ == "__main__":
    progression_checks()
    unit_checks()
