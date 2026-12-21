"""Exact small checks of the two step kernels and the exchange counts."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def patterns(primes, nu, size):
    for positive in combinations(primes, size):
        unused = sorted(set(primes) - set(positive))
        for negative in combinations(unused, (nu - 1) * size):
            yield tuple(nu - 1 + (p in positive) - (p in negative) for p in primes)


def kernels(s, t, p):
    a = min(s, t)
    d = abs(s - t)
    normalized = (
        1
        + d * Fraction(p - 1, p)
        + Fraction(p - 1, p) * sum(Fraction(1, p ** (a - i)) for i in range(a))
    )
    assert normalized <= Fraction(p + 1, p) * 2**d
    if d <= 1:
        assert normalized >= (2 - Fraction(1, p)) ** d
    return p**a, p**a * normalized


def local():
    tests = 0
    for p in (2, 3, 5, 7, 11, 13, 17):
        for s, t in product(range(3), repeat=2):
            ordinary, incidence = kernels(s, t, p)
            assert ordinary == gcd(p**s, p**t)
            assert incidence == Fraction(
                sum(gcd(q, p**s) * gcd(q, p**t) for q in range(p * p)), p * p
            )
            tests += 1
    print(f"Local prime exponents {tests}")


def row_envelope(n, nu, size):
    one = [comb(size, i) * comb(n - size, i) for i in range(size + 1)]
    if nu == 1:
        return one
    return [
        sum(one[i] * one[b - i] for i in range(size + 1) if 0 <= b - i <= size)
        for b in range(2 * size + 1)
    ]


def check_exchanges():
    comparisons = selections = 0
    for nu in (1, 2):
        for size in (1, 2, 3):
            for n in range(nu * size, nu * size + 6):
                rows = list(patterns(range(n), nu, size))
                assert len(rows) == prod(comb(n - a * size, size) for a in range(nu))
                s = rows[0]
                upper = row_envelope(n, nu, size)
                counts = [0] * len(upper)
                fresh = [0] * (size + 1)
                for t in rows:
                    d = [abs(i - j) for i, j in zip(s, t, strict=True)]
                    assert sum(d) % 2 == 0
                    counts[sum(d) // 2] += 1
                    if max(d) <= 1:
                        removed = [
                            sum(i == sign and i != j for i, j in zip(s, t, strict=True))
                            for sign in ((1,) if nu == 1 else (2, 0))
                        ]
                        if len(set(removed)) == 1:
                            b = removed[0]
                            assert sum(d) == 2 * nu * b
                            fresh[b] += 1
                    comparisons += 1
                assert all(a <= b for a, b in zip(counts, upper, strict=True))
                for b in range(size + 1):
                    available = n - nu * size
                    expected = comb(size, b) ** nu * prod(
                        comb(max(available - a * b, 0), b) for a in range(nu)
                    )
                    lower = (comb(size, b) * comb(max(available - nu * b, 0), b)) ** nu
                    assert fresh[b] == expected >= lower
                    selections += 1
    print(f"Exchange comparisons {comparisons}, fresh counts {selections}")


def check_products():
    tests = residues = 0
    for nu, sizes in product((1, 2), ((4,), (2, 2), (3,))):
        primes = (2, 3, 5, 7)[: sum(sizes)]
        groups = []
        start = 0
        for n in sizes:
            groups.append(list(patterns(primes[start : start + n], nu, 1)))
            start += n
        rows = [sum(row, ()) for row in product(*groups)]
        numbers = [prod(p**a for p, a in zip(primes, row, strict=True)) for row in rows]
        period = prod(primes) ** nu
        assert len(set(numbers)) == len(numbers)
        assert all(period % s == 0 for s in numbers)
        values = [[gcd(q, s) for q in range(period)] for s in numbers]
        for i, j in product(range(len(rows)), repeat=2):
            factors = [
                kernels(a, b, p)
                for p, a, b in zip(primes, rows[i], rows[j], strict=True)
            ]
            assert prod(v[0] for v in factors) == gcd(numbers[i], numbers[j])
            assert period * prod(v[1] for v in factors) == sum(
                a * b for a, b in zip(values[i], values[j], strict=True)
            )
            tests += 1
            residues += period
    print(f"Global step pairs {tests}, denominator residues {residues}")


if __name__ == "__main__":
    local()
    check_exchanges()
    check_products()
