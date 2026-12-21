"""Exact checks of the concentration weight and two-coordinate sieve."""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd, prod

PRIMES = (2, 3, 5, 7, 11, 13, 17)


def subsets(values):
    return (s for k in range(len(values) + 1) for s in combinations(sorted(values), k))


def concentration(values):
    """Logarithmic interval of length log 3."""
    arr = sorted(prod(s) for s in subsets(values))
    top = 0
    for start in arr:
        top = max(top, sum(start <= x <= 3 * start for x in arr))
    return Fraction(top, len(arr))


def augmentation():
    values = {}
    for domain in subsets(PRIMES):
        total = Fraction(0)
        for occupied in subsets(domain):
            if not all(
                len(set(occupied) & set(PRIMES[-i:])) >= i // 2 for i in (3, 5, 7)
            ):
                continue
            weight = Fraction(
                prod(2 if p in occupied else p - 1 for p in domain), prod(domain)
            )
            total += weight * concentration(occupied)
        values[domain] = total
    count = 0
    for domain, value in values.items():
        for p in PRIMES:
            bigger = tuple(sorted(set(domain) | {p}))
            assert values[bigger] >= value
            assert concentration(bigger) >= concentration(domain) / 2
            count += 1
    print(f"{count:,} missing-prime comparisons")


def local_rows():
    checks = [0, 0, 0]
    for a, b in ((0, 1), (1, 0), (6, 7), (35, -26), (72, 11), (154, 9), (2**40, 15)):
        assert gcd(a, b) == 1
        for p in PRIMES:
            # Exact number of residue pairs for divisibility by p and p^2.
            hits = [0, 0]
            for n in range(p**2):
                old = [0, 0]
                for m in range(p**2):
                    v = a * m + b * n
                    old[0] += v % p == 0
                    old[1] += v % (p * p) == 0
                if a % p:
                    assert old == [p, 1]
                    checks[0] += 1
                elif a % (p * p):
                    assert old == ([p**2, p] if n % p == 0 else [0, 0])
                    checks[1] += 1
                else:
                    assert old == [p**2 * (n % p == 0), p**2 * (n == 0)]
                    checks[2] += 1
                hits = [x + y for x, y in zip(hits, old)]
            assert hits == [p**3, p**2]
    print(f"{sum(checks):,} residue rows by coefficient valuation {tuple(checks)}")


def omitted():
    # Model with integer prime cutoffs and geometric product targets.
    count = 0
    failures = 0
    primes = PRIMES + (19, 23, 29, 31, 37, 41, 43, 47)
    for factors in subsets(primes):
        x = 2 * prod(factors)
        k = 0
        while k < 15:
            kept = [p for p in factors if p ** (4**k) <= x]
            if prod(kept) ** (8 * 2**k) <= x:
                break
            k += 1
        assert k < 15
        discarded = sorted(set(factors) - set(kept))
        chosen = prod(discarded[: len(discarded) // 4])
        assert chosen**4 <= x
        assert (chosen * prod(kept) ** 2) ** 2 <= x
        if k:
            failures += 1
            assert 32 * len(discarded) >= 2**k
        count += 1
    print(
        f"{count:,} short-coordinate cutoffs, {failures:,} after at least one reduction"
    )


def even_sieve():
    count = 0
    for n in range(55):
        for r in range(0, 24, 2):
            value = sum((-1) ** j * comb(n, j) for j in range(r + 1))
            assert 0 <= value - (n == 0) <= comb(n, r + 1)
            count += 1
    print(f"{count:,} even Bonferroni bounds")


if __name__ == "__main__":
    augmentation()
    local_rows()
    omitted()
    even_sieve()
