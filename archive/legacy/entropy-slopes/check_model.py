"""Finite generator and modular Fourier diagnostics, all in integers."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def generators():
    cases = tests = 0
    for n in range(3, 8):
        for w in combinations(range(9), n):
            differences = Counter(y - x for x, y in combinations(w, 2))
            basis = []
            sums = {0}
            for d in sorted(differences, key=differences.get, reverse=True):
                if d in sums or 2 * d in sums:
                    continue
                basis.append(d)
                old = sums
                sums = {a + b * d for a in old for b in range(-2, 3)}
            assert all(
                not any(c) or sum(t * u for t, u in zip(c, basis))
                for c in product(range(-2, 3), repeat=len(basis))
            )
            assert all(d in sums or 2 * d in sums for d in differences)

            def check_walk(start, now, used, path, basis, seen, w):
                nonlocal tests
                key = (start, now)
                assert seen.setdefault(key, path) == path
                tests += 1
                for target in w:
                    d = target - now
                    if abs(d) in basis and abs(d) not in used:
                        check_walk(
                            start, target, used | {abs(d)}, path | {d}, basis, seen, w
                        )

            seen = {}
            for start in w:
                check_walk(start, start, set(), set(), basis, seen, w)
            cases += 1
    print("generator cases", cases, "distinct-color walks", tests)


def fourier():
    ratios = [(a, b) for a, b in product(range(1, 7), repeat=2) if gcd(a, b) == 1]
    lifts = identities = 0
    w = [10**110 * i + (10**90 + 3) * j for i, j in product(range(4), repeat=2)]
    raw = Counter(x - y for x in w for y in w)
    for prime in (29, 43, 61):
        for mul in (1, 5, 13):
            # Source steps are independent at the tested heights.
            model = [i + mul * j for i, j in product(range(4), repeat=2)]
            diffs = Counter((x - y) % prime for x in model for y in model)
            for a, b in ratios:
                actual = sum(
                    raw[d] * raw[e] for d, e in product(raw, repeat=2) if b * d == a * e
                )
                # Averaging the Fourier expansion over all frequencies amounts
                # to retaining exponents congruent to zero modulo prime.
                modular = sum(
                    diffs[d] * diffs[e]
                    for d, e in product(diffs, repeat=2)
                    if (a * d - b * e) % prime == 0
                )
                nonzero = sum(
                    diffs[d]
                    * diffs[e]
                    * (prime - 1 if (a * d - b * e) % prime == 0 else -1)
                    for d, e in product(diffs, repeat=2)
                )
                assert modular >= actual
                assert prime * modular == nonzero + len(w) ** 4
                identities += 1
    print("modular Fourier identities", identities)

    prime = 1000003
    assert prime > 6**7
    paths = {1: (1, 1)}
    for length in range(3):
        for root, (u, v) in list(paths.items()):
            for a, b in ratios:
                target = root * b * pow(a, -1, prime) % prime
                den = gcd(u * b, v * a)
                label = (u * b // den, v * a // den)
                assert paths.setdefault(target, label) == label
    for root, (u, v) in paths.items():
        for a, b in ratios:
            target = root * b * pow(a, -1, prime) % prime
            if target in paths:
                c, d = paths[target]
                assert b * u * d == a * v * c
                lifts += 1
    print("ball labels", len(paths), "exact edge lifts", lifts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    generators()
    fourier()
