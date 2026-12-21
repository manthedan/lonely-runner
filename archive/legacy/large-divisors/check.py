"""Finite checks for projection by primes larger than the hit count."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, prod

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def powers():
    checked = upper = active = 0
    for n in range(8, 26):
        for alpha in range(3, (n + 1) // 2):
            for d in range(2, alpha):
                for a in range((d + 1) // 2, d):
                    if alpha + 2 * d - a >= n or 3 * alpha - d - 2 * a > n:
                        continue
                    assert 2 * (d - a) + 2 * (alpha - d) < n
                    assert 2 * (2 * (d - a) + alpha - d - n) < alpha - n - 3 * a
                    assert 3 * (alpha - d) <= n - 2 * (d - a)
                    for mu in range(n + 1, 2 * n - alpha + a):
                        for sigma in range(n - alpha + 1):
                            k = max(1, (mu - n - sigma) // a + 1)
                            assert k * a > mu - n - sigma
                            assert k * (d - a) < n - alpha + d - sigma
                            checked += 1
                            upper += int(sigma == n - alpha)
                            active += int(k > 1)
    print("exponents, extreme multiplicities, k > 1", checked, upper, active)


def centered(x, m):
    """Integer closest to x/m, ties upwards."""
    return (2 * x + m) // (2 * m)


def classes():
    cells = repeated = pairs = triples = 0
    y = 239
    mod = 193
    for i in range(mod):
        for L in (4, 7, 11):
            hits = defaultdict(list)
            for v in range(y // 2 + 1, y + 1):
                n = centered(v * i, mod)
                if L * abs(v * i - n * mod) <= mod:
                    k = gcd(v, n)
                    hits[v // k, n // k].append((v, n))
            groups = defaultdict(lambda: defaultdict(set))
            for (w, n), values in hits.items():
                cells += 1
                repeated += len(values) > 1
                j = 1 << (len(values).bit_length() - 1)
                assert w * j <= y and L * j * abs(w * i - n * mod) <= mod
                for v, N in values:
                    for p in PRIMES:
                        if v % p:
                            a = -N * pow(v, -1, p) % p
                            assert w % p and (n + a * w) % p == 0
                            groups[j][p, a].add((w, n))
            for j, group in groups.items():
                rich = {c: A for c, A in group.items() if len(A) >= 2}
                memberships = defaultdict(list)
                for c, A in rich.items():
                    for row in A:
                        memberships[row].append(c)
                for k in (2, 3):
                    multi = defaultdict(set)
                    for row, entries in memberships.items():
                        for keys in combinations(entries, k):
                            multi[keys].add(row)
                    for keys, rows in multi.items():
                        if len(rows) < 2:
                            continue
                        assert len({p for p, _ in keys}) == k
                        det = prod(p for p, _ in keys)
                        for (x, b), (z, c) in combinations(rows, 2):
                            assert x * c - z * b and (x * c - z * b) % det == 0
                        assert (len(rows) - 1) * L * j * j * det <= 4 * y
                        pairs += k == 2
                        triples += k == 3
    assert triples > 0
    print(
        "centers, repeated, double and triple intersections",
        cells,
        repeated,
        pairs,
        triples,
    )


def branches():
    mod = 211
    pmax = 19
    sources = ties = branches = distinct = 0
    images = defaultdict(set)
    for i in range(mod):
        hits = [(x, centered(i * x, mod)) for x in range(101, 201)]
        hits = [(x, n) for x, n in hits if 53 * abs(i * x - mod * n) <= mod]
        if len(hits) < 2:
            continue
        count = defaultdict(int)
        for x, n in hits:
            count[Fraction(n, x)] += 1
        off = len(hits) - max(count.values())
        if not off:
            continue
        sources += 1
        ties += len(hits) > len(count)
        projected = 0
        for p in PRIMES:
            j, u = divmod(i * p, mod)
            fresh = []
            for x, n in hits:
                a = p * n - j * x
                assert 53 * abs(u * x - mod * a) <= pmax * mod
                assert a == centered(u * x, mod)
                fresh.append((x, a))
            assert len({Fraction(a, x) for x, a in fresh}) == len(count)
            for x, a in fresh:
                if x % p == 0:
                    continue
                branches += 1
                assert j == (-a * pow(x, -1, p)) % p and i * p == u + j * mod
                for z, c in fresh:
                    if x * c != z * a:
                        assert (x * c - z * a) % p == 0
                        images[u, x, a, z, c].add((p, j))
                        projected += 1
        # At most three distinct primes from the list divide any first label.
        assert projected >= 5 * len(hits) * off
        distinct += projected
    for (_, x, a, z, c), rows in images.items():
        assert len(rows) <= sum((x * c - z * a) % p == 0 for p in PRIMES)
    print(
        "sources, tied, branches at first hits, ordered pairs",
        sources,
        ties,
        branches,
        distinct,
    )


def fractions():
    coincident = good = missed = 0
    mod = 389
    for i in range(mod):
        by_approx = defaultdict(list)
        for p in PRIMES:
            j, u = divmod(i * p, mod)
            for q in range(2, 28):
                a = centered(q * u, mod)
                f = Fraction(j * q + a, p * q) % 1
                assert ((p * f) % 1) == Fraction(a, q) % 1
                by_approx[f].append((p, q))
        for f, rows in by_approx.items():
            primes = {p for p, _ in rows}
            if len(primes) < 2:
                continue
            coincident += 1
            valid = [q for p, q in rows if f.denominator % p]
            assert all(q % f.denominator == 0 for q in valid)
            if valid:
                good += 1
            else:
                missed += 1
                assert f.denominator % prod(primes) == 0
    print(
        "common fractions, retained denominator, all primes divide",
        coincident,
        good,
        missed,
    )


if __name__ == "__main__":
    powers()
    classes()
    branches()
    fractions()
