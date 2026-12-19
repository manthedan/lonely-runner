"""Finite checks for translated divisibility panels and subgroup avoidance."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod


def subsets(items):
    for n in range(len(items) + 1):
        yield from combinations(items, n)


def spectrum():
    """Compare (6) and its centered expansion with a uniform linear form."""
    checks = repeated = 0
    for q, r in ((2, 5), (3, 3)):
        forms = list(product(range(q), repeat=r))
        eps = {
            v: [
                q * (sum(a * b for a, b in zip(u, v, strict=True)) % q == 0) - 1
                for u in forms
            ]
            for v in forms
        }
        for n in range(1, r):
            outside = [v for v in forms if any(v[n:])]
            for index in subsets(range(n)):
                raw = [prod(q * (u[i] == 0) for i in index) for u in forms]
                centered = [prod(q * (u[i] == 0) - 1 for i in index) for u in forms]
                for z, w in product(outside, repeat=2):
                    supports = [
                        tuple(i for i in range(n) if (w[i] - a * z[i]) % q)
                        for a in range(1, q)
                        if all((w[i] - a * z[i]) % q == 0 for i in range(n, r))
                    ]
                    assert len(supports) <= 1
                    values = [a * b for a, b in zip(eps[z], eps[w], strict=True)]
                    left = sum(x * y for x, y in zip(values, raw, strict=True))
                    right = sum(x * y for x, y in zip(values, centered, strict=True))
                    scale = len(forms) * (q - 1)
                    assert left == scale * any(set(s) <= set(index) for s in supports)
                    assert right == scale * (index in supports)
                    checks += 1
                    repeated += supports == [()] and z != w
    assert repeated
    return checks, repeated


def mixtures():
    """Factorial moments for two laws with common one-observation means."""
    types = [t for t in subsets(range(3)) if t]
    laws = []
    for j in range(2):
        rates = {t: Q(j + len(t), 12) for t in types if len(t) > 1}
        for i in range(3):
            rates[i,] = 2 - sum(m for t, m in rates.items() if i in t)
        assert min(rates.values()) > 0
        laws.append(rates)

    def moment(sequence):
        return sum(prod(law[t] for t in sequence) for law in laws) * Q(1, 2)

    recurrences = tilts = 0
    for size in range(5):
        for seq in product(types, repeat=size):
            for i in range(3):
                assert sum(moment((*seq, t)) for t in types if i in t) == 2 * moment(
                    seq
                )
                recurrences += 1
    for z in product((Q(-1), Q(-1, 3), Q(1, 2)), repeat=len(types)):
        for law in laws:
            base = sum(law[t] * u for t, u in zip(types, z, strict=True))
            for value in (1, 7):
                shifted = sum(
                    law[t] * (u + value * len(t)) for t, u in zip(types, z, strict=True)
                )
                assert shifted == base + value * 6
                tilts += 1
    return recurrences, tilts


def flags():
    """Check the vector replacement and the positive association step."""
    comparisons = associations = 0
    for p in (2, 3, 5, 7, 11):
        for n in range(1, min(p, 8) + 1):
            error = Q(0)
            for bits in product((0, 1), repeat=n):
                mass = Q((p - 1) ** (n - sum(bits)), p**n)
                true = Q((p - n, 1)[sum(bits)], p) if sum(bits) < 2 else Q(0)
                error += abs(mass - true)
            assert error / 2 <= Q(n * (n - 1), p**2)
            comparisons += 1
    primes = (2, 2, 3, 3)
    choices = [
        s
        for s in subsets(range(4))
        if s and all(a // 2 != b // 2 for a, b in combinations(s, 2))
    ]
    states = []
    for bits in product((0, 1), repeat=4):
        prob = prod(
            Q(1 if bit else p - 1, p) for p, bit in zip(primes, bits, strict=True)
        )
        events = {c for c in choices if all(bits[i] for i in c)}
        states.append((prob, events))
    for selected in subsets(choices):
        avoid = sum(prob for prob, events in states if events.isdisjoint(selected))
        assert avoid >= prod(1 - Q(1, prod(primes[i] for i in c)) for c in selected)
        associations += 1
    return comparisons, associations


def projected():
    """Integrate over x and sum all pairs of distinct projected centers."""
    lifts = pairs = wide = 0
    for g in (4, 6, 10, 12, 21, 36):
        for n in (3, 7, 13):
            rows = {}
            for v in range(1, 21):
                a, d = v // gcd(g, v), g // gcd(g, v)
                radius = Q(g, n * v)
                centers = []
                for m in range(-d // n - 1, a + d // n + 2):
                    z = Q(m, a)
                    left, right = max(0, z - radius), min(1, z + radius)
                    if left >= right:
                        continue
                    actual = [j for j in range(g) if (v * (z + j) / g).denominator == 1]
                    via_offset = [
                        j
                        for j in range(g)
                        if (j * z.denominator + z.numerator) % d == 0
                    ]
                    assert actual == via_offset and len(actual) * d == g
                    centers.append((z, left, right, Q(len(actual), g)))
                    lifts += 1
                    wide += radius > 1
                assert sum((r - l) * m for _, l, r, m in centers) == Q(2, n)
                rows[v] = centers
            for row1, row2 in product(rows.values(), repeat=2):
                total = sum(
                    a * b * max(0, min(s, t) - max(i, j))
                    for z, i, s, a in row1
                    for w, j, t, b in row2
                    if z != w
                )
                assert total <= Q(4, n * n)
                pairs += 1
    assert wide
    return lifts, pairs, wide


if __name__ == "__main__":
    print("Spectral tests and distinct parallel pairs", spectrum())
    print("Moment recurrences and tilts", mixtures())
    print("Flag replacements and avoidance bounds", flags())
    print("Projected centers, pairs and radii above one", projected())
