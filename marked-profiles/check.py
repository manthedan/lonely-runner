"""Finite identities behind the two shifts and the signed rectangle sum."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def won(speeds, w, n):
    return all(x >= w or x * n % w for x in speeds)


def check_elections():
    singles = pairs = digits = 0
    labels = tuple(range(1, 10)) + (12, 18)
    for p, g in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)):
        m = 3 if p == 2 else 2
        period = p**g
        for size in range(1, len(labels) + 1):
            for speeds in combinations(labels, size):
                translated = []
                for w in speeds:
                    if w % period == 0:
                        for n in range(w):
                            if not won(speeds, w, n):
                                continue
                            good = {
                                s
                                for s in range(period)
                                if won(speeds, w, n + s * m * (w // period))
                            }
                            assert p * len(good) >= period * (p - 1)
                            singles += 1
                            translated.append(good)
                    else:
                        z = w
                        while z % p == 0:
                            z //= p
                        images = set()
                        for s in range(1, p):
                            for n in range(w):
                                if not won(speeds, w, n):
                                    continue
                                new = (p * n - s * m * z) % (p * w)
                                assert new not in images
                                images.add(new)
                                assert new % p and won(speeds, w, new)
                                digits += 1
                for x, y in combinations(translated, 2):
                    assert p * len(x & y) >= period * (p - 2)
                    pairs += 1
    return singles, pairs, digits


def check_progression():
    cases = 0
    for p, g, m, v0 in product((2, 3, 5, 7), (1, 2, 3), range(1, 6), range(-8, 9)):
        if gcd(p, m * v0) != 1:
            continue
        for new in range(-18, 19):
            shifts = [s for s in range(p**g) if (new + s * m * v0) % (p * m) == 0]
            assert len(shifts) == (p ** (g - 1) if new % m == 0 else 0)
            cases += 1
    return cases


def check_expansion():
    primes = (2, 3, 5, 7)
    bits = tuple(product((0, 1), repeat=len(primes)))
    tests = 0
    for a, b in product(bits, repeat=2):
        signed_sum = direct_sum = 0
        for k, u in enumerate(bits):
            mass = prod(1 if bit else p - 1 for p, bit in zip(primes, u))
            sign = (-1) ** (sum(a) + k + b[0])
            events = [x != y and z for x, y, z in zip(a, b, u)]
            signed_sum += (
                sign
                * mass
                * sum(v * prod(1 - x for x in events[:i]) for i, v in enumerate(events))
            )
            direct_sum += sign * mass * any(events)
            tests += 1
        assert signed_sum == direct_sum
    for i, p in enumerate(primes):
        total = 0
        for mask in product((0, 1), repeat=i):
            selected = [j for j in range(i) if mask[j]] + [i]
            weight = sum(
                prod(1 if bit else q - 1 for q, bit in zip(primes, u))
                for u in bits
                if all(u[j] for j in selected)
            )
            total += 2 ** len(selected) * Fraction(weight, prod(primes))
        assert total == Fraction(2, p) * prod(1 + Fraction(2, q) for q in primes[:i])
    return tests, len(primes)


if __name__ == "__main__":
    print("High singles, pairs and low digits", *check_elections())
    print("Progression numerators", check_progression())
    print("Signed products and coefficient sums", *check_expansion())
