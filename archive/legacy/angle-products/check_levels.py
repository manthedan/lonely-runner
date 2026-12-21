"""Finite identities for direction depth, integer levels and arithmetic masks."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Run without -O")


def val(n, p):
    assert n
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def local():
    rows = [
        (x, y, z)
        for x in range(1, 6)
        for y in range(6)
        for z in (1, 2, 3, 4)
        if gcd(x, y, z) == 1
    ]
    total = full = 0
    for triple in combinations(rows, 3):
        dets = [
            triple[j][0] * triple[k][1] - triple[k][0] * triple[j][1]
            for j, k in ((1, 2), (2, 0), (0, 1))
        ]
        if not all(dets):
            continue
        content = gcd(*(d * z for d, (_, _, z) in zip(dets, triple)))
        for p in (2, 3, 5, 7):
            e = [val(z, p) for x, y, z in triple]
            t = [val(gcd(x, y), p) for x, y, z in triple]
            r = [a - b for a, b in zip(t, e)]
            opposite = [val(d, p) + t[i] - sum(t) for i, d in enumerate(dets)]
            assert min(opposite) >= 0 and opposite.count(min(opposite)) >= 2
            a, b, c = sorted(range(3), key=r.__getitem__)

            first = max(0, t[c] - max(t[a], t[b]))
            second = max(0, min(e[a], e[b]) - e[c])
            gap = opposite[c] - min(opposite)
            assert first + second == r[c] - r[b]
            charge = sum(t) - max(t) + min(e) + min(opposite)
            assert charge + min(gap, first + second) == val(content, p)
            full += int(gap > 0 and first > 0 and second > 0)
            total += 1
    assert full > 0
    print("local allocations", total, "two scalar gaps and direction gap", full)


@cache
def divisors(n):
    return tuple(k for k in range(1, n + 1) if n % k == 0)


@cache
def mobius(n):
    return 1 if n == 1 else -sum(mobius(d) for d in divisors(n) if d < n)


@cache
def ramanujan(n, u):
    return sum(d * mobius(n // d) for d in divisors(gcd(n, u)))


def levels():
    count = tables = 0
    for modulus in (4, 6, 8, 9, 10, 12, 15, 18, 24, 30):
        ds = divisors(modulus)
        orders = [
            (modulus,) * 3,
            ds[-3:],
            (1, ds[-2], modulus),
            (ds[-2], ds[-3], ds[-2]),
        ]
        for a in permutations((2, -3, 6)):
            for k in orders:
                hits = Counter()
                for x, y, z in product(range(modulus), repeat=3):
                    level = (a[0] * x + a[1] * y + a[2] * z) % modulus
                    marks = gcd(k[0], x), gcd(k[1], y), gcd(k[2], z)
                    hits[level, marks] += 1

                for marks in product(*(divisors(m) for m in k)):
                    table = {}
                    for h in ds:
                        w = 1
                        for ai, ki, mi in zip(a, k, marks):
                            order = h // gcd(ai, h)
                            if ki % order:
                                w = 0
                                break
                            w *= ramanujan(ki // mi, ki // order)
                        if w:
                            table[h] = w
                    for level in range(modulus):
                        value = sum(w * ramanujan(h, level) for h, w in table.items())
                        assert value * modulus**2 == prod(k) * hits[level, marks]
                        count += 1
                tables += 1
    print("primitive congruence tables", tables, "gcd classes and levels", count)


def lifted():
    # Two requests use unions of congruences on one cyclic shift. At p=2
    # every relevant test requires 8, at p=3 it requires 9, and at p=5
    # and p=7 single digits are enough.
    modulus = 8 * 9 * 5 * 7
    families = [
        (8, 9),
        (8, 5, 7),
        (9, 7),
        (5 * 7, 8 * 9),
        (8 * 5, 9 * 7),
        (8, 9, 5, 7),
    ]
    requests = []
    for family, slope, c in product(families, (1, 11, 13), range(17)):
        mask = sum(
            1 << j
            for j in range(modulus)
            if any((slope * j + c) % d == 0 for d in family)
        )
        requests.append(mask)

    bound = sum((modulus // d) ** 2 for d in (8, 9, 5, 7))
    maximum = 0
    for a, b in product(requests, repeat=2):
        gap = a.bit_count() * b.bit_count() - modulus * (a & b).bit_count()
        assert gap <= bound
        maximum = max(maximum, gap)
    assert maximum > 0
    print(
        "lifted pair tests",
        len(requests) ** 2,
        "maximum deficit",
        maximum,
        "/",
        modulus**2,
    )


if __name__ == "__main__":
    local()
    levels()
    lifted()
