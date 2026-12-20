"""Exact checks for product-residuals."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def subsets(x):
    for n in range(len(x) + 1):
        yield from combinations(x, n)


def colors():
    primes = (2, 3, 5, 7)
    coloring = [prod(y) for y in subsets(primes)]
    cases = successful = 0
    for d in (10, 14, 15, 21):
        for v in range(1, 37):
            wc = 2 ** sum(v % p == 0 for p in primes)
            for w in range(1, 32):
                wc2 = 2 ** sum(w % p == 0 for p in primes)
                count = sum(
                    a % d == 0 and b % d == 0 and gcd(a, v) == gcd(b, w) == 1
                    for a, b in product(coloring, repeat=2)
                )
                assert 16 * count * wc * wc2 == len(coloring) ** 2 * (
                    gcd(d, v * w) == 1
                )
                cases += 1
                successful += bool(count)
    return cases, successful


def step(start, state, m, n, jj):
    """Keep the endpoint as an unreduced fraction t/p."""
    u, v, w, t, p = state
    j, rem = divmod(m * t, p)
    r = gcd(m, v)
    up, vp = u * (m // r), v // r
    wp = w * (m // r) + vp * j
    assert gcd(up, vp, wp) == 1
    f = gcd(n, up, wp - vp * jj)
    assert gcd(f, vp) == 1
    u1, v1, w1 = up // f, vp * (n // f), (wp - vp * jj) // f
    assert gcd(u1, v1, w1) == 1
    t1, p1 = rem + jj * p, n * p
    assert u1 * start * p1 == 15 * (v1 * t1 + p1 * w1)

    assert v1 % (n // f) == 0
    reverse, image = divmod(n * t1, p1)
    assert reverse == jj
    assert v1 * f // n == vp and u1 * f == up
    assert w1 * f + reverse * vp == wp
    assert up % (m // r) == 0
    assert (j - wp * pow(vp, -1, m // r)) % (m // r) == 0
    assert (image + j * p1) * p == p1 * m * t
    return (u1, v1, w1, t1, p1), r, f


def paths():
    edges = [(m, n, j) for m in range(1, 6) for n in range(1, 6) for j in range(n)]
    cases = first = second = both = 0
    for x in range(15):
        for edge in edges:
            state, _, _ = step(x, (1, 1, 0, x, 15), *edge)
            for other in edges:
                _, r, f = step(x, state, *other)
                cases += 1
                first += r > 1
                second += f > 1
                both += r > 1 and f > 1
    return cases, first, second, both


def signed():
    tests = 0
    for primes in ((2, 3), (2, 3, 5), (3, 5, 7)):
        d = prod(primes)
        divisions = [(prod(x), (-1) ** len(x)) for x in subsets(primes)]
        for v in range(1, 8):
            if gcd(v, d) > 1:
                continue
            for n, j in product(range(d), repeat=2):
                value = sum(
                    sign * (d // b)
                    for b, sign in divisions
                    if (n + j * v) % (d // b) == 0
                )
                assert value == prod(p * ((n + j * v) % p == 0) - 1 for p in primes)
                tests += 1
    return tests


def grouped(values):
    return prod(n**n for n in Counter(values).values())


def entropy():
    projections = subsets_tested = chain_pairs = 0
    positions = (0, 1, 2)
    h = 42
    for cutoff in range(1, 8):
        records = [
            (x, ps)
            for x in range(h)
            for ps in product((2, 3), (5, 7), (11, 13))
            if (prod(ps) * x + sum(ps)) % 7 < cutoff
        ]
        n = len(records)
        for s in subsets(positions):
            subsets_tested += 1
            q_s = [prod(ps[i] for i in s) for x, ps in records]
            x_s = [(q * x) % h for q, (x, _) in zip(q_s, records, strict=True)]
            info = [(x, q) for q, (x, _) in zip(q_s, records, strict=True)]
            count = Counter(info)
            m = {}
            for y, z in zip(x_s, info, strict=True):
                m[y] = max(m.get(y, 0), count[z])
            assert (
                n**n * grouped(info) ** 2
                <= grouped(x_s) * sum(v * v for v in m.values()) ** n
            )
            for t in subsets(s):
                chain_pairs += 1
                cols = tuple(i for i in s if i not in t)
                left = []
                right = []
                for (x, ps), y in zip(records, x_s, strict=True):
                    b = prod(ps[i] for i in cols)
                    z = prod(ps[i] for i in t) * x % h
                    jj, rem = divmod(b * z, h)
                    assert rem == y and (y + jj * h) // b == z
                    left.append((z, b))
                    right.append((y, b, jj))
                    projections += 1
                assert grouped(left) == grouped(right)
    return subsets_tested, chain_pairs, projections


if __name__ == "__main__":
    print("Colors", colors())
    print("Paths", paths())
    print("Signs", signed())
    print("Projection and entropy", entropy())
