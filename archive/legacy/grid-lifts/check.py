"""Exact modular identities for common phase lifts."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import floor, gcd, lcm


def units(d):
    return [x for x in range(d) if gcd(x, d) == 1]


def affine():
    count = 0
    for d in range(2, 19):
        group = units(d)
        for r, freq in product(group, repeat=2):
            for lam, mu in product(group, range(d)):
                perm = [(lam * j + mu) % d for j in range(d)]
                assert sorted(perm) == list(range(d))
                # Translation phase of e_l after the permutation.
                assert all(
                    (freq * perm[j] - freq * lam * j - freq * mu) % d == 0
                    for j in range(d)
                )
            for r2, freq2 in product(group, repeat=2):
                # Sum matrix coefficients against their conjugates.
                # The geometric sum over mu is d if freq=freq2 and zero otherwise.
                value = d * sum(
                    freq == freq2 and freq * lam % d == r and freq2 * lam % d == r2
                    for lam in group
                )
                assert value == d * (freq == freq2 and r == r2)
                count += 1
    return count


def rank():
    count = 0
    for d in range(1, 13):
        for a, b, q in product(range(-2, 3), range(-2, 3), range(1, 7)):
            if gcd(a, b, q) > 1:
                continue
            plane = {
                (m, n, t)
                for m, n, t in product(range(d), repeat=3)
                if (m * a - n * b - t * q) % d == 0
            }
            assert len(plane) == d**2

            for lam, mu in product(units(d), range(d)):
                line = {(lam * n % d, n, mu * n % d) for n in range(d)}
                assert len(plane & line) == gcd(lam * a - b - mu * q, d)
                assert len(plane & line) <= d
                count += 1
    return count


def paths():
    count = 0
    d = 11
    for a, b, c, e in permutations([2, 3, 5, 7]):
        for q in range(1, 16):
            for r in units(q):
                start = Fraction(r, q)
                seen = set()
                for s, t in product(range(b), range(e)):
                    x = start
                    loss = gain = 1
                    m = n = 1
                    shift = 0
                    perm = list(range(d))
                    for p, w, offset in [(a, b, s), (c, e, t)]:
                        old_den = x.denominator
                        digit = floor(p * x)
                        x = p * x - digit
                        if old_den != x.denominator:
                            assert old_den == p * x.denominator
                            loss *= p
                        old_den = x.denominator
                        x = (x + offset) / w
                        if old_den != x.denominator:
                            assert x.denominator == w * old_den
                            gain *= w
                        perm = [
                            (p * j + digit - offset) * pow(w, -1, d) % d for j in perm
                        ]
                        shift = p * shift + n * (digit - offset)
                        m *= p
                        n *= w

                    assert m * start - n * x == shift
                    assert shift not in seen
                    seen.add(shift)
                    assert perm == [
                        (m * j + shift) * pow(n, -1, d) % d for j in range(d)
                    ]
                    common = lcm(start.denominator, x.denominator)
                    assert common == start.denominator * gain
                    assert common == x.denominator * loss
                    count += 1
    return count


def projection():
    count = 0
    for d, q in product(range(1, 31), repeat=2):
        g = gcd(q, d)
        images = Counter(Fraction(a * d, q) % 1 for a in units(q))
        assert max(images.values()) <= g
        for x in images:
            assert x.denominator == q // g
            count += 1
    return count


if __name__ == "__main__":
    for test in affine, rank, paths, projection:
        print(test.__name__, test())
