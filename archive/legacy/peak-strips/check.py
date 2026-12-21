"""Finite checks for the two shared-sample bounds and the interval obstruction."""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


def differences(labels, weights):
    out = Counter()
    for i, v in enumerate(labels):
        for j, w in enumerate(labels):
            out[v - w] += weights[i] * weights[j]
    return out


def powers():
    # Real signs at each row. A Fourier average is the coefficient at zero.
    labels = (1, 2, 6, 9, 11, 12, 21)
    L = 16
    full = differences(labels, [1] * len(labels))
    rows = {
        p: differences(labels, [(-1) ** (p * v + v // p) for v in labels])
        for p in range(1, L + 1)
    }
    strict = signed = total = multiple = 0
    mult = Counter()
    for p, q, m, n in product(range(1, L + 1), repeat=4):
        x = p * n
        y = q * m
        mult[x, y] += 1
        direct = pos = upper = 0
        for w, b in rows[q].items():
            if y * w % x:
                continue
            u = -y * w // x
            upper += full[u] * full[w]
            if q * w % n:
                continue
            assert u * p + q * w // n * m == 0
            direct += rows[p][u] * b
            pos += full[u] * full[w]
        assert 0 <= direct <= pos <= upper
        strict += pos < upper
        signed += direct < pos
        multiple += gcd(n, m) > 1
        total += 1
    divisor = Counter(p * q for p, q in product(range(1, L + 1), repeat=2))
    assert all(k == divisor[x] * divisor[y] for (x, y), k in mult.items())
    assert strict and signed
    print(
        "quadruples, common factors, strict divisibility, strict signs, products",
        total,
        multiple,
        strict,
        signed,
        len(mult),
    )


def grids():
    labels = (1, 2, 6, 9, 11, 12, 21)
    P = 22
    full = differences(labels, [1] * len(labels))
    K = {r: sum(b for w, b in full.items() if w % r == 0) for r in range(1, P + 1)}
    divisor = {j: sum(j % i == 0 for i in K) for j in range(1, 22)}
    assert sum(K.values()) == P * len(labels) + sum(
        b * divisor[abs(w)] for w, b in full.items() if w
    )
    for q, n in product(range(1, P + 1), repeat=2):
        s = gcd(q, n)
        r = n // s
        assert Counter((q * j) % n for j in range(n)) == {k * s: s for k in range(r)}
        assert sum(b for w, b in full.items() if (w * q) % n == 0) == K[r]
    groups = defaultdict(dict)
    mass = Counter()
    count = 0
    for p, q, m, n in product(range(1, P + 1), repeat=4):
        d = p // gcd(p, m)
        e = q // gcd(q, n)
        r = m // gcd(p, m)
        s = n // gcd(q, n)
        x = p * n
        y = q * m
        a = y // gcd(y, x)
        b = x // gcd(y, x)
        assert a * d * s == b * e * r
        assert a % (e // gcd(d, e)) == 0
        key = p, d, a, b, e
        assert groups[key].setdefault(s, m) == m
        mass[key] += K[s]
        count += 1
    assert all(value <= P // key[-1] * sum(K.values()) for key, value in mass.items())
    print(
        "grids, reduced choices, groups, multiroot groups",
        P * P,
        count,
        len(mass),
        sum(len(v) > 1 for v in groups.values()),
    )


def example():
    # Fraction spacing and support of all samples at both endpoints.
    P = 96
    N = P**3
    threshold = 5
    arcs = [
        (a, p) for p in range(P // 32, P + 1) for a in range(1, p + 1) if gcd(a, p) == 1
    ]
    assert len(arcs) > P**2 // 12
    rows = samples = discard = 0
    for a, p in arcs:
        if p < P // 2:
            continue
        rows += 1
        assert p <= P
        gone = 0
        for m in range(1, P + 1):
            if p // gcd(m, p) < threshold:
                gone += 1
                continue
            for sign in (-1, 1):
                top = 20 * N * P * a + sign * p
                den = 20 * N * P * p
                assert 20 * N * abs(p * top - a * den) <= den
                assert 20 * N * abs(m * top * p - m * a * den) <= p * den
                samples += 1
        assert gone <= sum(P * d // p for d in range(1, threshold) if p % d == 0)
        assert gone < P // 2
        discard += gone
    print(
        "arcs, upper half, tested endpoints, discarded",
        len(arcs),
        rows,
        samples,
        discard,
    )


if __name__ == "__main__":
    powers()
    grids()
    example()
