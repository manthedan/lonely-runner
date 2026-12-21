"""Finite diagnostics for the common shift, the product tilt and reused columns."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod


def subsets(pool):
    for k in range(len(pool) + 1):
        yield from combinations(pool, k)


def elect(labels, x, numerator):
    return all((z * numerator) % x for z in labels if z < x)


def check_shifts():
    cases = changes = lost = congruences = 0
    for primes in ((2,), (3,), (2, 3), (3, 5), (2, 3, 5)):
        n = prod(primes)
        m = 7
        for heights in product((0, 1, 5), repeat=len(primes)):
            b = prod(p**e for p, e in zip(primes, heights))
            tested = [b * i for i in (1, 7, 11, 13)]
            inner = tested + [b * n, 3 * b, 2 * b, 5 * b]
            labels = inner + [x // p for x in tested for p in primes if b % p == 0]
            for x, num in product(tested, range(-17, 18)):
                old = elect(inner, x, num)
                if old and not elect(labels, x, num):
                    assert gcd(num, n) > 1
                    lost += 1
                seen = set()
                for a in (m * i for i in range(n)):
                    target = n * num + x // b * a
                    assert elect(inner, x, target) == old
                    if old and not elect(labels, x, target):
                        assert gcd(a, n) > 1
                        changes += 1
                    assert (target - (x // b) * a) // n == num
                    assert (target % m == 0) == (num % m == 0)
                    cases += 1
                    word = []
                    for p, e in zip(primes, heights):
                        c = target * pow(x // (p**e), -1, p) % p
                        assert c == (a * pow(b // (p**e), -1, p)) % p
                        word.append(c)
                        congruences += 1
                    seen.add(tuple(word))
                assert len(seen) == n
    print(
        f"Representation tests {cases}, digit checks {congruences}, losses {lost}/{changes}"
    )


def check_tilt():
    laws = groups = choices = 0
    pool = (2, 3, 5, 7, 11, 13)
    for w in (1, 4, 37):
        factor = prod(Fraction(p, p + w) for p in pool)
        assert sum(factor * Fraction(w ** len(d), prod(d)) for d in subsets(pool)) == 1
        for active in subsets(pool):
            cap = prod(Fraction(p, p + w) for p in pool if p not in active)
            weight = 0
            for agree in subsets(active):
                initial = prod(Fraction(1 if p in agree else p - 1, p) for p in active)
                biased = prod(
                    Fraction(1 + w if p in agree else p - 1, p + w) for p in active
                )
                bins = {}
                for d in subsets(agree):
                    n = prod(d)
                    cost = factor * initial * w ** len(d)
                    prob = Fraction(w ** len(d), (1 + w) ** len(agree))
                    assert cost == cap * biased * prob
                    bins.setdefault((n.bit_length(), len(d)), set()).add(prob)
                    weight += cost
                    choices += 1
                groups += len(bins)
                assert all(len(q) == 1 for q in bins.values())
            assert cap == weight <= 1
            laws += 1
    print(f"Tilts {laws}, dyadic groups {groups}, choices {choices}")


def check_reuse():
    columns = overlaps = singles = groups = 0
    for pool in ((2, 3, 5, 7), (3, 5, 7, 11), (2, 5, 7, 11, 13)):
        modulus = prod(pool)
        shape = {}
        for d in subsets(pool):
            n = prod(d)
            shape.setdefault((n.bit_length(), len(d)), []).append(n)
        for (h, _), sizes in shape.items():
            if len(sizes) < 2:
                continue
            groups += 1
            m = 1 << (h - 1)
            for a in (1, 5, 7):
                for b in range(-5, 6):
                    matches = {
                        n: {
                            x
                            for x in range(modulus)
                            if gcd(a, n) == 1 and (a * x - b) % n == 0
                        }
                        for n in sizes
                    }
                    columns += len(sizes)
                    for n, other in combinations(sizes, 2):
                        both = len(matches[n] & matches[other])
                        assert both * lcm(n, other) <= modulus
                        assert m * min(pool) <= lcm(n, other)
                        overlaps += 1
                    for x in range(modulus):
                        kept = [
                            n
                            for n in sizes
                            if x in matches[n]
                            and all(x not in matches[d] for d in sizes if d != n)
                        ]
                        assert len(kept) <= 1
                        singles += len(kept)
    print(
        f"Shared-column groups {groups}, columns {columns}, comparisons {overlaps}, single matches {singles}"
    )


def check_moments():
    examples = signs = 0
    for lengths in product((1, 2, 3), repeat=5):
        total = sum(lengths)
        largest = max(lengths)
        v = sum(b * b for b in lengths)
        assert v <= total * largest
        for seed in range(6):
            weights = [
                sum((j * seed + i) % 3 - 1 for j in range(b))
                for i, b in enumerate(lengths)
            ]
            values = [
                sum(z * x for z, x in zip(s, weights))
                for s in product((-1, 1), repeat=len(lengths))
            ]
            assert sum(values) == 0
            # Coefficientwise check against exp(v*t^2/2) through degree eight.
            for k in range(1, 5):
                assert sum(x ** (2 * k) for x in values) <= len(values) * v**k * prod(
                    range(1, 2 * k, 2)
                )
            examples += 1
            signs += len(values)
    print(f"Grouped moments {examples}, sign choices {signs}")


if __name__ == "__main__":
    check_shifts()
    check_tilt()
    check_reuse()
    check_moments()
