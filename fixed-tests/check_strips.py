"""Finite identities used in the strip and return estimates."""

from itertools import product
from math import gcd
from random import Random


def projection_checks():
    count = 0
    for v in range(1, 39):
        for s in range(1, 43):
            a, q = v // gcd(v, s), s // gcd(v, s)
            assert s * a == v * q
            means = {}
            for n in range(-a, 2 * a):
                vals = [(a * y + n) // q % v for y in range(s) if (a * y + n) % q == 0]
                assert len(vals) * q == s
                assert len(set(vals)) == v // a
                assert {gcd(z, a) for z in vals} == {gcd(n, a)}
                key = gcd(n, a)
                profile = sorted(gcd(z, v) for z in vals)
                assert means.setdefault(key, profile) == profile
                count += 1
    return count


def scale_checks():
    count = 0
    for v, s, d in product(range(1, 53), range(1, 53), range(1, 25)):
        q, a = s // gcd(v, s), v // gcd(v, s)
        t = s // gcd(s, d)
        r, b = t // gcd(t, v), v // gcd(t, v)
        assert q // gcd(q, d) == r
        assert a * gcd(s, d) == b * gcd(q, d)
        assert b % a == 0
        for n in range(v):
            assert gcd(n, b) <= d * gcd(n, a)
        count += 1
    return count


def cauchy_checks():
    rng = Random(19311)
    count = 0
    for p in (7, 11, 13):
        for k in (1, 2, 3, 4):
            for _ in range(12):
                slopes = rng.sample(range(p), k + 1)
                w, u, *other = slopes
                H, f, *remaining = [
                    [rng.choice((-1, 1)) for _ in range(p)] for _ in range(k + 1)
                ]
                # Rows have the form (1,s). Normalize W=1, so H can be
                # arbitrary and translating then restoring W costs zero.
                total = 0
                for x, y in product(range(p), repeat=2):
                    val = H[(x + w * y) % p] * f[(x + u * y) % p]
                    for s, row in zip(other, remaining, strict=True):
                        val *= row[(x + s * y) % p]
                    total += val
                # Use one full shift and k-1 shifts of length two.
                steps = [(u - s) * pow(w - s, -1, p) % p for s in other]
                box = 0
                for x, h in product(range(p), repeat=2):
                    for draws in product((-1, 0, 0, 1), repeat=k - 1):
                        args = [x, x + h]
                        for step, n in zip(steps, draws, strict=True):
                            args += [z + n * step for z in args]
                        term = 1
                        for z in args:
                            term *= f[z % p]
                        box += term
                assert total ** (2**k) * (p**2 * 4 ** (k - 1)) <= box * (p**2) ** (2**k)
                count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization")
    print("projected center classes", projection_checks())
    print("common denominator scalings", scale_checks())
    print("changing-step Cauchy bounds", cauchy_checks())


if __name__ == "__main__":
    main()
