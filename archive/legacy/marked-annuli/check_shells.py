"""Exact finite projection and election checks for marked annuli."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def check_block(p, c):
    q = p**3
    keys = list(product(range(q), range(p)))

    def sub(x, y):
        return {k: x[k] - y[k] for k in keys}

    def mul(t, x):
        return {k: t * x[k] for k in keys}

    def dot(x, y):
        # Haar normalization on p^{-3} Z_p/Z_p and Z_p/pZ_p.
        return sum(x[k] * y[k] for k in keys) * F(1, p)

    def vertical(x):
        return {k: x[k] if k[1] == 0 else 0 for k in keys}

    def shell(j):
        return {(a, l): int(q // gcd(a, q) == p**j) for a, l in keys}

    # a represents a/p^3.  Translation by 1/p shifts l by c.
    def avg(x):
        return {
            (a, l): sum(x[((a + p**2 * t) % q, (l + c * t) % p)] for t in range(p))
            * F(1, p)
            for a, l in keys
        }

    def comp(x):
        return sub(x, avg(x))

    def other(x):
        if c:
            return mul(F(p, p - 1), comp(vertical(comp(x))))
        return comp(vertical(x))

    def none(x):
        return sub(comp(x), other(x))

    h0, h1, h2, h3 = [shell(j) for j in range(4)]
    x = {(a, l): (3 * a + 5 * l + 1) % 19 for a, l in keys}
    parts = (avg(x), other(x), none(x))
    for i, f in enumerate((avg, other, none)):
        assert f(parts[i]) == parts[i]
        for j in range(i):
            assert dot(parts[i], parts[j]) == 0
    if c:
        assert avg(vertical(avg(x))) == mul(F(1, p), avg(x))
        assert vertical(avg(vertical(x))) == mul(F(1, p), vertical(x))
    else:
        assert avg(vertical(x)) == vertical(avg(x))
    assert avg(h1) == mul(p - 1, avg(h0))
    assert avg(h2) == h2 and avg(h3) == h3
    for f in (none, other):
        assert f(h1) == mul(-1, f(h0))
    assert dot(avg(h0), avg(h0)) == F(1, p)
    assert dot(other(h0), other(h0)) == (F(1, p) if c else F(p - 1, p**2))
    err = sub(other(h0), vertical(h0))
    assert dot(err, err) <= F(2, p**2)
    return len(keys)


def verify_projections():
    return sum(check_block(p, c) for p in (2, 3, 5, 7) for c in (0, 1, p - 1))


def verify_elections():
    rng = Random(14407)
    count = multiple = 0
    for _ in range(35):
        W = sorted(set(rng.sample(range(1, 251), 95)) | {30, 42, 66, 210})
        for w in W:
            primes = [p for p in (2, 3, 5, 7, 11) if w % p == 0 and w % (p * p)]
            for bits in product((0, 1), repeat=len(primes)):
                if not any(bits):
                    continue
                a = prod(p for p, bit in zip(primes, bits) if bit)
                r = w // a
                smaller = [v for v in W if v < w]
                reduced = [v // a for v in smaller if v % a == 0]
                inv = pow(r, -1, a)
                for n in range(r):
                    top = (n + r * inv * (1 - n)) % w
                    assert top % a == 1 and (top - n) % r == 0
                    q = w // gcd(w, top)
                    t = r // gcd(r, n)
                    assert q == a * t
                    assert any(v % q == 0 for v in smaller) == any(
                        v % t == 0 for v in reduced
                    )
                    count += 1
                    multiple += sum(bits) > 1
    return count, multiple


if __name__ == "__main__":
    print(verify_projections(), "residue points in projection tests")
    print(*verify_elections(), "elections and those with multiple changed shells")
