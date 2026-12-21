"""Exact finite tests of the auxiliary-product transfer. Python 3.10+."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def density():
    blocks = ((2, 3), (5, 7), (11, 13))
    primes = sum(blocks, ())
    mod = prod(primes)
    sums = [sum(F(1, q) for q in block) for block in blocks]
    choices = list(product(*blocks))
    assert sum(F(1, prod(t)) for t in choices) == prod(sums)
    values = []
    for n in range(mod):
        hits = {q: n % q == (7 + q // 2) % q for q in primes}
        val = prod(sum(hits[q] for q in b) for b in blocks)
        assert val == sum(all(hits[q] for q in t) for t in choices)
        values.append(val)
    assert F(sum(values), mod) == prod(sums)
    assert F(sum(v * v for v in values), mod) <= prod(s * (1 + s) for s in sums)
    masks = 0
    for v in range(1, 80):
        divisors = [j for j in range(2, 13) if v % j == 0 and mod % j == 0]
        step = gcd(v, mod)
        data = [all(n % j for j in divisors) for n in range(step)]
        for t in choices:
            d = prod(t)
            g = gcd(d, step)
            assert sum(data[n * d % step] for n in range(step)) == g * sum(data[::g])
            assert g * sum(data[::g]) <= sum(data)
            masks += 1
    print("Density", mod, sum(values), masks)


def winner(v, n, election):
    return not any((n * w) % v == 0 for w in election if w < v)


def transfer():
    r = Random(314159)
    shifts = masks = losses = extra = 0
    for p, d in ((2, 15), (3, 10), (5, 6), (7, 6), (11, 10)):
        primes = [q for q in (2, 3, 5, 7, 11) if p * d % q == 0]
        for _ in range(3000):
            m = 13
            t0 = r.randint(-100, 100) * m
            theta = F(r.randrange(-100, 100), 137)
            scale = F(p, d)
            target = scale * (theta - t0) + t0
            v = 1 + p * d * r.randrange(6)
            u = r.randrange(1, 120)
            if u % p == 0:
                continue
            y = r.randrange(1, 100)
            k = r.randrange(-500, 500)
            n = u * t0 + d * r.randrange(-40, 40)
            ell = v * t0 + m * d * r.randrange(-20, 20)
            nn = (n - u * t0) // d * p + u * t0
            ll = (ell - v * t0) // d * p + v * t0
            kk = k + (d - p) * y * t0
            assert ll % m == (v * nn - u * ll) % p == 0
            assert d * nn % u == p * n % u
            assert u * target - nn == scale * (u * theta - n)
            assert v * target - ll == scale * (v * theta - ell)
            assert d * y * target - kk == p * y * theta - k
            shifts += 1
            b = prod(q ** r.randrange(3) for q in primes)
            x = u * b
            old = {x, p * y * b}
            for j in range(1, 10):
                old.add(max(1, x // j))
                old.add(b * j)
            new = {w // b for w in old if w % b == 0}
            red = {w // p for w in new if w % p == 0}
            assert winner(u, n, new) == winner(u, d * nn, new)
            assert winner(y, k, red) == winner(y, kk, red)
            masks += 2
            if winner(u, n, new) and not winner(x, n, old):
                assert n % p == 0 or any(
                    (ell % q == 0 if u % q else n % (q * q) == 0)
                    for q in primes
                    if q != p
                )
                losses += 1
            if winner(y, k, red) and not winner(p * b * y, k, old):
                assert gcd(p * d, k) > 1
                extra += 1
    print("Transfer", shifts, masks, losses, extra)


def products():
    blocks = ((2, 3), (5, 7), (11, 13), (17, 19))
    choices = list(product(*blocks))
    total = fresh = 0
    for bits in product((0, 1), repeat=8):
        high = {q for q, bit in zip(sum(blocks, ()), bits) if bit}
        for source in choices:
            allowed = high.union(source)
            for target in choices:
                d, dd = prod(source), prod(target)
                base = 2**2 * 3 * 5**2 * 13
                # A source having exactly the chosen high bits.
                w = base * prod(high)
                a, b = d * w, dd * base
                g = gcd(a, b)
                # Numerator of the second hit at the common center 1/g.
                if gcd(b // g, dd) == 1:
                    assert set(target) <= allowed
                    fresh += int(source != target)
                total += 1
            direct = sum(F(1, prod(t)) for t in choices if set(t[:-1]) <= allowed)
            separate = prod(
                sum(F(1, q) for q in block if j == 3 or q in allowed)
                for j, block in enumerate(blocks)
            )
            assert direct == separate
    print("Products", total, fresh)


if __name__ == "__main__":
    density()
    transfer()
    products()
