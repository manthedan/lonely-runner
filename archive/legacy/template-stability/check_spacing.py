"""Exact finite prime matchings illustrating the minimum in spacing §6."""

from bisect import bisect_left
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def prime_table(stop):
    sieve = bytearray([1]) * stop
    for p in range(2, isqrt(stop - 1) + 1):
        if sieve[p]:
            for j in range(p * p, stop, p):
                sieve[j] = 0
    return [p for p in range(2, stop) if sieve[p]]


def match(d, k, primes):
    y = d * k
    ceiling = d
    matched = 0
    # The main prime interval forces each of its primes individually.
    # Primes below sqrt(y) not forced by a power need a larger partner.
    for p in primes:
        if p * p > y:
            break
        power = p
        while power < d:
            power *= p
        if power < y:
            continue
        assert k < p and p * p < d
        j = bisect_left(primes, min(ceiling, 1 + (y - 1) // p)) - 1
        if j < 0 or primes[j] ** 2 <= y or p * primes[j] < d:
            return None
        b = primes[j]
        assert p < b < ceiling <= d
        assert b * b > y and d <= p * b < y
        ceiling = b
        matched += 1
    return matched


def main():
    primes = prime_table(90_001)
    matched = verified = 0
    unmatched = []
    for d in range(2, 10_001):
        for k in range(2, 10):
            result = match(d, k, primes)
            if result is None:
                unmatched.append((d, k))
            else:
                matched += result
                verified += 1

    assert unmatched == [(26, 2), (27, 2)]
    for d, k in unmatched:
        y = d * k
        factors = [p for p in primes if p * p <= y or d <= p < y]
        assert 5 in factors
        smaller = prod(factors) // 5
        assert all(gcd(smaller, f) > 1 for f in range(d, y))
        for p in factors:
            if p == 5:
                continue
            power = p
            while power < d:
                power *= p
            assert power < y
    print(f"Minimum products verified {verified}, prime pairs {matched}")
    print(f"Smaller minimum by a factor of five at {unmatched}")


if __name__ == "__main__":
    main()
