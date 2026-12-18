"""Exact tests for removing primes and distinguishing shared-center labels."""

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@cache
def prime_powers(value):
    out = {}
    p = 2
    while p <= value:
        while value % p == 0:
            out[p] = out.get(p, 0) + 1
            value //= p
        p += 1
    return out


@cache
def subsets(items):
    return tuple(
        frozenset(s) for k in range(len(items) + 1) for s in combinations(items, k)
    )


@cache
def distinguish(tests):
    primes = tuple(sorted(set().union(*tests)))
    for deleted in subsets(primes):
        if all(deleted.intersection(test) for test in tests):
            return deleted
    raise AssertionError("Each test must have a prime")


def deletion(x, numerator, smaller):
    tests = set()
    for v in smaller:
        modulus = x // gcd(x, v)
        if numerator % modulus == 0:
            tests.add(frozenset(prime_powers(modulus)))
    return distinguish(frozenset(tests))


def tree(rows, depth, omega):
    assert len(rows) <= (1 + omega) ** (depth + 1)
    if len(rows) < 2:
        return 1
    assert depth >= 1
    first = rows[0][0]
    children = {}
    for value, certificate in rows[1:]:
        p = next(p for p in certificate if value.get(p, 0) < first.get(p, 0))
        key = p, value.get(p, 0)
        children.setdefault(key, []).append((value, certificate - {p}))
    assert len(children) <= sum(first.values()) <= omega
    return 1 + sum(tree(child, depth - 1, omega) for child in children.values())


def check_centers():
    cases = certificates = nodes = 0
    for common in (60, 84, 90, 210):
        speeds = tuple(d for d in range(1, common + 1) if common % d == 0)
        for selected in subsets(speeds):
            if not selected:
                continue
            # Shared center 1/7, with actual speeds 7*x and numerator x.
            rows = []
            for x in speeds:
                if x not in selected:
                    continue
                smaller = [v for v in selected if v < x]
                exponents = prime_powers(common // x)
                certificate = deletion(7 * x, x, [7 * v for v in smaller])
                for previous, _ in rows:
                    assert any(
                        previous.get(p, 0) > exponents.get(p, 0) for p in certificate
                    )
                    certificates += 1
                rows.append((exponents, certificate))
            cases += 1
            depth = max(len(s) for _, s in rows)
            omega = max(sum(values.values()) for values, _ in rows)
            nodes += tree(rows, depth, omega)
    print(
        f"Shared-center families {cases}, certificates {certificates}, tree nodes {nodes}"
    )


def check_variance():
    cases = tests = 0
    for x in range(2, 241):
        for level in range(5):
            smaller = [v for v in range(1, x) if (v * 13 + x * 7 + level) % 11 <= level]
            costs = [len(deletion(x, n, smaller)) for n in range(x)]
            alpha = Fraction(costs.count(0), x)
            mean = Fraction(sum(costs), x)
            variance = Fraction(sum(c * c for c in costs), x) - mean**2
            assert (
                alpha * mean**2
                <= variance
                <= sum(Fraction(1, p) for p in prime_powers(x))
            )
            cases += 1
            tests += x
    print(f"Variance comparisons {cases}, numerators {tests}")


if __name__ == "__main__":
    check_centers()
    check_variance()
