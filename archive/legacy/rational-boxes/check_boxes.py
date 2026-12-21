"""Exact arithmetic examples for rational-height boxes."""

from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Use assertions")


def windows():
    count = 0
    for d in range(1, 11):
        for h in range(1, 41):
            for u in range(1, 51):
                # Radii h/d and integration interval [0,u/d].
                lhs = sum(
                    max(0, min(u, d * j + h) - max(0, d * j - h))
                    for j in range(-(h // d), (h + u) // d + 1)
                    if j
                )
                rhs = sum(
                    max(0, min(u, d * j + h) - max(-u, d * j - h))
                    for j in range(1, (h + u) // d + 1)
                )
                assert lhs == rhs and d * lhs <= 2 * h * u
                count += 1
    print(f"Symmetric windows {count}")


def rough_part(a, q):
    for d in range(2, q + 1):
        while a % d == 0:
            a //= d
    return a


def congruences():
    count = 0
    for q in (2, 3, 5, 7):
        for a in range(1, 41):
            r = rough_part(a, q)
            choices = [k for k in range(a) if gcd(k, r) == 1]
            phi = sum(gcd(k, r) == 1 for k in range(r))
            for j in range(a):
                if gcd(j, a) != 1:
                    continue
                for delta in range(a):
                    prob = F(sum(j * k % a == delta for k in choices), len(choices))
                    want = F(r, a * phi) if gcd(delta, r) == 1 else 0
                    assert prob == want
                    count += 1
    print(f"Mixed congruence probabilities {count}")


def boxes():
    count = 0
    for a_max in range(1, 21):
        for b in (16, 25, 36, 100):
            root = isqrt(b)
            for a in range(1, a_max + 1):
                # For the whole target box, zU covers a subinterval
                # of [0, 1/2], and ax is bounded by a/(4*a_max).
                for d in (-2, -1, 1, 2):
                    assert min(abs(F(d)), abs(d - F(1, 2))) > F(a, 4 * a_max)
                for q in (2, 3, 5, 7):
                    r = rough_part(a, q)
                    allowed = [
                        k for k in range(a) if gcd(k, r) == 1 and gcd(k, a // r) <= root
                    ]
                    for m in range(1, a // root + 1):
                        if m * root < a and gcd(m, a) == 1:
                            assert all((m * k) % a for k in allowed)
                    count += 1
    print(f"Target exclusions {count}")


if __name__ == "__main__":
    windows()
    congruences()
    boxes()
