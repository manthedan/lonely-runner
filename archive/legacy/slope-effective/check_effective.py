"""Arithmetic identities after removal of large common divisors."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions to run the checks.")


def primes(z):
    return [p for p in range(2, z + 1) if all(p % k for k in range(2, p))]


def valuations():
    rows = lifts = pairs = 0
    huge = 2**300 * 3**90 * 7**66
    for b in (1, 12, 18, 30, 72, 120, 180, 360):
        for v, w in product(range(1, 41), repeat=2):
            h, j, g = gcd(v, b), gcd(w, b), gcd(v, w)
            beta = gcd(v // h, w // j)
            d = h // gcd(h, j)
            e = j // gcd(h, j)
            assert (b // j) // gcd(b // h, b // j) == d
            assert g * d == beta * h
            assert (v // h) * d == (v // g) * beta
            assert (w // j) * e == (w // g) * beta
            assert gcd(huge * v, huge * w) == huge * g
            assert gcd(huge * v, huge * b) == huge * h
            pairs += 1
            counts = Counter(
                (m * w - n * v) % (v * w) for m in range(v) for n in range(w)
            )
            assert set(counts.values()) == {g}
            assert len(counts) * g == v * w
            lifts += v * w
        for v in range(1, 41):
            h = gcd(v, b)
            for x, y in product(range(-4, 5), repeat=2):
                phase = b * (3 * x - 5 * y)
                assert (phase % v == 0) == ((phase // h) % (v // h) == 0)
                assert (phase % v == 0) == ((3 * x - 5 * y) % (v // h) == 0)
                rows += 1
    print("label pairs, numerator lifts, horizontal memberships", pairs, lifts, rows)


def large_content():
    terms = energies = repeats = 0
    for n in range(12, 101, 4):
        pool = primes(n // 2)
        gamma = prod(pool)
        h = [pool[i % len(pool)] for i in range(n)]
        v = [gamma * (n**2 + i) + gamma // h[i] for i in range(n)]
        assert len(set(v)) == n
        for i, a in enumerate(v):
            assert a // gcd(a, gamma) == h[i] * (n**2 + i) + 1
            assert all((a % p == 0) == (p != h[i]) for p in pool)
            terms += 1
        freq = Counter(a + b for a in v for b in v)
        energy = sum(k * k for k in freq.values())
        assert energy <= 3 * n * n * max(Counter(h).values())
        energies += 1
        for inds in combinations(range(min(n, 15)), 4):
            divisor = gcd(*(v[i] for i in inds))
            for i in inds:
                remaining = prod({h[j] for j in inds} - {h[i]})
                assert v[i] % (remaining * divisor) == 0
                repeats += 1
    print(
        "example labels, energy bounds, surviving divisibilities",
        terms,
        energies,
        repeats,
    )


if __name__ == "__main__":
    valuations()
    large_content()
