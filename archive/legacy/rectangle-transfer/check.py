"""Exact checks of the lifted tensor formulas and projected fractions."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, lcm, prod


@cache
def divisors(m):
    return tuple(i for i in range(1, m + 1) if m % i == 0)


@cache
def mobius(n):
    p = tuple(i for i in divisors(n) if len(divisors(i)) == 2)
    return (-1) ** len(p) if prod(p) == n else 0


def ramanujan(q, m):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, m)))


def verify_lifts():
    checks = 0
    for b, c in product(range(1, 24), repeat=2):
        g, L = gcd(b, c), lcm(b, c)
        B, C = b // g, c // g
        lifts = Counter((j % B, j % C) for j in range(L))
        assert len(lifts) == B * C and set(lifts.values()) == {g}
        for z, n in product(range(1, 15), range(1, 10)):
            g1 = gcd(z, g)
            assert (n * z % g == 0) == (n % (g // g1) == 0)
            if n % (g // g1) == 0:
                w = (z // g1) * (n // (g // g1))
                assert w * L == n * z * B * C
                for h in range(g):
                    assert (n * z * h * B * C) % L == 0
            else:
                length = g // gcd(g, n * z)
                assert len({n * z * h % g for h in range(g)}) == length > 1
            checks += 1
    return checks


def verify_rectangles():
    checks = mismatch = 0
    for B, C in product(range(2, 10), repeat=2):
        if gcd(B, C) > 1:
            continue
        weights = Counter()
        for z, h in product(range(1, 13), range(1, 6)):
            weights[z * h] += (-1) ** h * (z % 3 + 1)
        W = tuple(weights)
        # Expanding the four entries, coordinate averaging and x integration.
        total = 0
        for w, v in product(W, repeat=2):
            if (w - v) % B:
                continue
            for u in W:
                if (v - u) % C:
                    continue
                for s in W:
                    if (u - s) % B or (s - w) % C:
                        continue
                    delta = w - v + u - s
                    assert delta % (B * C) == 0
                    if delta:
                        mismatch += 1
                    else:
                        total += weights[w] * weights[v] * weights[u] * weights[s]
                    checks += 1
        # Directly enumerating the signed integer rectangles.
        direct = 0
        for w in W:
            for x in range(-w // B, 1 + (max(W) - w) // B):
                if w + B * x not in weights:
                    continue
                for y in range(-w // C, 1 + (max(W) - w) // C):
                    direct += (
                        weights[w]
                        * weights[w + B * x]
                        * weights[w + C * y]
                        * weights[w + B * x + C * y]
                    )
        assert direct == total >= 0
    assert mismatch > 0
    return checks, mismatch


def verify_projection():
    checks = 0
    for q0 in range(1, 59):
        for t in range(1, 59):
            d = gcd(t, q0)
            s = t // d
            values = Counter((q0 // d) * a % s for a in range(t) if gcd(a, t) == 1)
            assert all(gcd(r, s) == 1 for r in values)
            assert max(values.values()) <= d
            checks += 1
    for a, b in product(range(1, 38), repeat=2):
        l = lcm(a, b)
        dist = Counter(
            (r * (l // a) - t * (l // b)) % l
            for r in range(a)
            for t in range(b)
            if gcd(a, r) == gcd(b, t) == 1
        )
        assert max(dist.values()) <= gcd(a, b)
        for num in range(1, 12):
            close = sum(
                weight
                for x, weight in dist.items()
                if x and min(x, l - x) * 25 <= num * l
            )
            assert 25 * close <= 2 * a * b * num
            checks += 1
    return checks


def verify_matching():
    count = 0
    for M, z in product(range(1, 90), range(1, 36)):
        if gcd(z, M) > 1:
            continue
        for n in range(-30, 31):
            assert sum(ramanujan(q, z * n) for q in divisors(M)) == M * (n % M == 0)
            count += 1
    return count


if __name__ == "__main__":
    for fn in (verify_lifts, verify_rectangles, verify_projection, verify_matching):
        print(fn.__name__, fn())
