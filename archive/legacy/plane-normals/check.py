"""Finite checks for the primitive-normal and nonzero-level arguments."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def den(row):
    return lcm(*(x.denominator for x in row))


def times(d, x):
    return tuple(d * y for y in x)


def nu(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def primitive(coords):
    d = den(coords)
    integers = tuple(int(x * d) for x in coords)
    g = gcd(*integers)
    return tuple(x // g for x in integers)


def minors(rows):
    return tuple(det(rows[i - 2], rows[i - 1]) for i in range(3))


def transforms():
    trials = valuations = loss = 0
    rows = sorted(
        {(F(x, d), F(y, d)) for x, y, d in product((-2, 1), (-1, 0, 2), (2, 3, 6))}
    )
    for s, t, u, r in ((2, 3, 1, 5), (3, 4, 2, 1), (1, 2, 1, 3)):
        # Basis columns (s,0)/r and (u,t)/r.
        B = F(s * t, r * r)
        data = {}
        for x, y in rows:
            raw = (r * (x - u * y / t) / s, r * y / t)
            d = den(raw)
            w = tuple(int(d * c) for c in raw)
            assert gcd(d, *w) == 1
            data[x, y] = d, w
        for triple in product(rows, repeat=3):
            raw = minors(triple)
            if 0 in raw:
                continue
            trials += 1
            d, w = zip(*(data[x] for x in triple), strict=True)
            coeff = tuple(d[i] * m for i, m in enumerate(minors(w)))
            assert times(prod(d) / B, raw) == coeff
            assert primitive(coeff) == primitive(raw)
            G = gcd(*coeff)
            loss += G > 1
            for p in (2, 3, 5):
                c = [nu(gcd(*x), p) for x in w]
                e = [nu(x, p) for x in d]
                reduced = [
                    tuple(z // (p**k) for z in x) for x, k in zip(w, c, strict=True)
                ]
                prefixes = [nu(n, p) for n in minors(reduced)]
                assert min(
                    e[i] + c[i - 2] + c[i - 1] + prefixes[i] for i in range(3)
                ) == nu(G, p)
                valuations += 1
    print("Transforms", trials, valuations, loss)


def optimization():
    times_checked = lines = candidates = 0
    for p in (2, 3, 5):
        for offset in range(-1, 2):
            for shear in range(3):
                inputs = [
                    [(s * p + v * shear, v) for s, v in product((1, 2), (-1, 1))],
                    [(v * p + s * shear, s) for v, s in product((-1, 1), (2, 3))],
                    [(s * shear + p * v, s) for v, s in product((1, -1), (1, 3))],
                ]
                base = p ** (1 + offset)

                def cost(shape, p=p, inputs=inputs, base=base):
                    h, k, s = shape
                    m = nu(det(h, k), p) - 2 * nu(s, p)
                    data = []
                    for group in inputs:
                        for x in group:
                            d = det(h, k) * base
                            a = s * det(x, k)
                            b = s * det(h, x)
                            e = nu(d // gcd(d, a, b), p)
                            a, b = a * (p**e) // d, b * (p**e) // d
                            c = nu(gcd(a, b), p)
                            data.append((e, c, a, b))
                    return 10 * sum(e for e, _, _, _ in data) - 36 * m, data

                shape = ((1, 0), (0, 1), 1)
                while True:
                    h, k, s = shape
                    choices = [
                        (h, k, p * s),
                        (times(p, h), times(p, k), s),
                        (times(p, h), k, s),
                    ]
                    for t in range(p):
                        choices.append(
                            ((h[0] + t * k[0], h[1] + t * k[1]), times(p, k), s)
                        )
                    score, data = cost(shape)
                    r = min(choices, key=lambda x: cost(x)[0])
                    candidates += len(choices)
                    if cost(r)[0] >= score:
                        break
                    shape = r
                assert 10 * sum(e > 0 for e, c, a, b in data) <= 72
                assert 10 * sum(c > 0 for e, c, a, b in data) <= 48
                for l in [(0, 1)] + [(1, t) for t in range(p)]:
                    assert (
                        10 * sum(det(l, (a, b)) % p == 0 for e, c, a, b in data) <= 84
                    )
                    lines += 1
                times_checked += 1
    print("Local", times_checked, lines, candidates)


def spreads():
    tested = tight = 0
    for e_minus_c in product(range(-2, 3), repeat=3):
        e = [max(d, 0) for d in e_minus_c]
        c = [max(-d, 0) for d in e_minus_c]
        for t in product(range(3), repeat=3):
            least = [max(t[i - 1], t[i - 2]) for i in range(3)]
            for b in product(*(range(k, 3) for k in least)):
                g = min(e[i] + c[i - 1] + c[i - 2] + t[i] for i in range(3))
                score = sum(e) + 2 * sum(c) + sum(b)
                assert (
                    9 * (score - 3 * g)
                    >= score - 3 * (min(e) + 2 * min(c) + min(t))
                    >= 0
                )
                tested += 1
                tight += score == 3 * g
    print("Spreads", tested, tight)


def axis():
    tested = shared = 0
    for a, b, u, v, t in product(
        (-4, -2, 1, 3, 5), (-3, -2, 1, 2), range(-5, 6), range(-5, 6), range(1, 10)
    ):
        A, B = a // gcd(a, b), b // gcd(a, b)
        W = B * u - A * v
        if not W:
            continue
        g = gcd(t, W)
        n = primitive(minors(((a, u), (b, v), (0, t))))
        T = abs(a * b * t * W) // (gcd(a, b) * g) ** 2
        assert max(map(abs, n)) == max(max(abs(A), abs(B)) * t, abs(W)) // g
        for i in range(3):
            h = gcd(n[i - 1], n[i - 2])
            assert T % h == 0
            shared += h > 1
        tested += 1
    print("Axis", tested, shared)


def levels():
    samples = fibers = exceptions = 0
    for p, k in ((2, 3), (3, 2), (5, 1), (7, 1)):
        m = p**k
        base = Counter(tuple(gcd(x, m) for x in n) for n in product(range(m), repeat=3))
        for a in product(range(4), repeat=3):
            units = sum(x % p != 0 for x in a)
            if not units:
                continue
            law = [Counter() for _ in range(m)]
            for n in product(range(m), repeat=3):
                level = sum(x * y for x, y in zip(n, a, strict=True)) % m
                law[level][tuple(gcd(x, m) for x in n)] += 1
                samples += 1
            for j, conditional in enumerate(law):
                assert conditional == law[gcd(m, j) % m]
                assert conditional.total() == m**2
                err = sum(abs(m * conditional[x] - count) for x, count in base.items())
                bound = F(1, p * p) + F(j % p == 0, p)
                if units == 1:
                    bound *= p
                    exceptions += 1
                assert err <= 24 * m**3 * bound
                fibers += 1
            assert sum(law, Counter()) == base
    print("Levels", samples, fibers, exceptions)


if __name__ == "__main__":
    transforms()
    optimization()
    spreads()
    axis()
    levels()
