"""Exact checks for the pair bounds and prime lifts in prime-windows.md and bridge.md."""

from collections import Counter
from itertools import combinations, pairwise
from math import gcd, lcm


def pairs(count):
    return count * (count - 1)


def third(count):
    return pairs(count) if count >= 3 else 0


def capped(count):
    return min(13, 2 * max(0, count - 2))


def check(n, speeds, primes, stats):
    """Integrate via all exact breakpoints for dilated times and changed widths."""
    assert len(speeds) <= n
    assert 2 * max(primes) < n
    left_scale, right_scale = min(primes), max(primes)
    tests = {(1, 1)}
    for p in primes:
        tests.update(((p, 1), (1, p)))
    unit = n * lcm(*speeds) * lcm(*(u * v for u, v in tests))
    endpoints = {0, unit}
    for v in speeds:
        for q, m in tests:
            period = unit // (m * v)
            radius = period // (q * n)
            assert q * n * radius == period
            for center in range(0, unit, period):
                endpoints.add((center - radius) % unit)
                endpoints.add((center + radius) % unit)

    def winners(raw):
        # Test for a slower speed with the same center independently of its hits.
        return {v: a for v, a in raw.items() if all(a * u % v for u in speeds if u < v)}

    integral = Counter()
    raw_pairs = Counter()
    displacement = Counter()
    for start, stop in pairwise(sorted(endpoints)):
        width = stop - start
        stats["cells"] += 1
        numerator = start + stop

        def raw_hits(q, m, numerator=numerator):
            result = {}
            for v in speeds:
                value = m * v * numerator
                a = (value + unit) // (2 * unit)
                if n * q * abs(value - a * (2 * unit)) <= 2 * unit:
                    result[v] = a
            return result

        raw = {q: raw_hits(q, 1) for q, m in tests if m == 1}
        active = {q: winners(hits) for q, hits in raw.items()}
        original = active[1]
        stats["overlaps"] += len(raw[1]) - len(original)
        for q, hits in raw.items():
            raw_count = 0
            for x, y in combinations(sorted(hits), 2):
                g = gcd(x, y)
                d = abs(x * hits[y] - y * hits[x]) // g
                if d:
                    assert q * n * d <= 2 * (y // g)
                    raw_pairs[q, x, y] += width
                    displacement[q, x, y, d] += width
                    raw_count += 2
            assert raw_count >= pairs(len(active[q]))
        pair_core = len(active[left_scale]) == len(active[right_scale]) == 2
        stats["pair cells"] += int(pair_core)
        external = set()
        for p in primes:
            eligible = 0
            for x, y in combinations(original, 2):
                if x * y % p:
                    d = abs(x * original[y] - y * original[x]) // gcd(x, y)
                    eligible += 2 * (d % p == 0)
            classes = Counter(
                (-a * pow(v, -1, p)) % p for v, a in original.items() if v % p
            )
            assert eligible == sum(pairs(i) for i in classes.values())
            integral["target pairs", p] += width * eligible
            integral["target cap", p] += width * eligible * capped(len(original))
            integral["target triples", p] += width * sum(
                third(i) for i in classes.values()
            )

            narrow = {v: a for v, a in active[p].items() if v % p}
            dilated = winners(raw_hits(1, p))
            new = {v for v, a in dilated.items() if a % p}
            assert not new & external
            external |= new
            assert {v: p * a for v, a in narrow.items()} == {
                v: a for v, a in dilated.items() if v % p and not a % p
            }
            assert not new & active[right_scale].keys()
            if pair_core and all(v % p for v in active[left_scale]):
                assert dilated.keys() == new | active[left_scale].keys()
                assert capped(len(dilated)) == min(13, 2 * len(new))
                stats["pair plus new"] += bool(new)
            size = len(narrow)
            integral["source pairs", p] += width * p * pairs(size)
            integral["source cap", p] += width * p * pairs(size) * capped(len(dilated))
            integral["source triples", p] += width * p * third(size)

    for p in primes:
        for moment in ("pairs", "cap", "triples"):
            value = integral["target " + moment, p]
            assert value == integral["source " + moment, p]
            stats["integrals"] += 1
            stats["nonzero " + moment] += bool(value)
    for q, m in tests:
        if m != 1:
            continue
        scale = q * n
        for x, y in combinations(sorted(speeds), 2):
            h = y // gcd(x, y)
            length = raw_pairs[q, x, y]
            assert 4 * unit * (h - scale) <= length * scale**2 * h <= 4 * unit * h
            stats["pair bounds"] += 1
    for (q, x, y, d), length in displacement.items():
        assert d and q * n * (y // gcd(x, y)) * length <= 4 * unit
        stats["displacements"] += 1


if __name__ == "__main__":
    stats = Counter()
    check(
        17, (2, 3, 4, 6, 7, 9, 11, 15, 16, 29, 31, 39, 61, 91, 121), (2, 3, 5, 7), stats
    )
    check(
        19,
        (7, 11, 13, 14, 21, 28, 35, 43, 53, 64, 71, 96, 97, 125, 151),
        (3, 5, 7),
        stats,
    )
    check(
        21, (5, 13, 25, 41, 65, 81, 113, 129, 137, 145, 153, 161, 169), (2, 3, 5), stats
    )
    for field in ("overlaps", "pair plus new", "nonzero triples", "nonzero cap"):
        assert stats[field] > 0
    for name in sorted(stats):
        print(name, stats[name])
