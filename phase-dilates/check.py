"""Finite integer checks for the phase test and dyadic growth."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def plus(x, y):
    return {a + b for a in x for b in y}


def dyadic():
    trials = sides = collapsed = 0
    for cardinal in range(2, 6):
        for tail in combinations(range(1, 9), cardinal - 1):
            z = {0, *tail}
            k_num = len(plus(z, z))
            d = {a - b for a in z for b in z}
            twice = plus(d, d)
            scaled = {2 * a for a in d}
            ss = d
            for j in range(4):
                last = len(plus(d, ss))
                ss = plus(d, {2 * a for a in ss})
                current = len(plus(d, ss))
                assert current * len(d) <= len(plus(twice, scaled)) * last
                assert len(plus(twice, scaled)) * cardinal**7 <= k_num**8
                trials += 1
    for r in range(1, 4):
        for steps in combinations(range(1, 7), r):
            for widths in product((1, 2), repeat=r):
                p = {
                    sum(x * v for x, v in zip(c, steps))
                    for c in product(*(range(-a, a + 1) for a in widths))
                }
                ss = p
                box = {0}
                for m in range(1, 16):
                    if m >= 2 and m & (m - 1) == 0:
                        ss = plus(p, {2 * v for v in ss})
                    box = plus(box, p)
                    assert box <= ss
                    assert len(box) <= prod(2 * m * a + 1 for a in widths)
                    if len(p) == prod(2 * a + 1 for a in widths):
                        collapsed += len(box) < prod(2 * m * a + 1 for a in widths)
                    sides += 1
    return trials, sides, collapsed


def conv(x, y, q):
    ab = Counter()
    for a, na in x.items():
        for b, nb in y.items():
            ab[(a + b) % q] += na * nb
    return ab


def mobius(n):
    result = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            result = -result
            n //= p
            if n % p == 0:
                return 0
        p += 1
    return -result if n > 1 else result


def exact_energy():
    # Average over complete orbits of frequencies under multiplication by units.
    trials = diagonal = 0
    for q in (5, 6, 8, 9, 10, 12, 15, 18, 20, 24):
        divisors = [d for d in range(1, q + 1) if q % d == 0]
        # Sum e(i*x/q) over the frequencies of each exact character order.
        fourier = {
            d: [
                sum(b * mobius(d // b) for b in divisors if gcd(d, x) % b == 0)
                for x in range(q)
            ]
            for d in divisors
        }
        for points in ((0, 1), (0, 1, 1, 3), (0, 2, 4), (1, 1, 1, 2, 2, 5)):
            mu = Counter(points)
            p = Counter({0: 1})
            for k in range(1, 6):
                p = conv(p, mu, q)
                opposite = Counter({(-a) % q: w for a, w in p.items()})
                law = conv(p, opposite, q)
                for size in (1, 2):
                    for orders in combinations(divisors, size):
                        freq = Counter(
                            {i: 1 for i in range(q) if q // gcd(i, q) in orders}
                        )
                        rev = Counter({(-a) % q: w for a, w in freq.items()})
                        counts = conv(freq, rev, q)
                        transform = [
                            sum(fourier[d][i] for d in orders) for i in range(q)
                        ]
                        # Compute the two sides by grouping pairs in opposite orders.
                        left = sum(
                            counts[q // d % q]
                            * sum(law[i] * fourier[d][i] for i in law)
                            for d in divisors
                        )
                        right = sum(law[i] * transform[i] ** 2 for i in law)
                        assert left == right >= len(freq) ** 2 * law[0]
                        assert right * len(p) >= len(freq) ** 2 * len(points) ** (2 * k)
                        trials += 1
                        diagonal += right == len(freq) ** 2 * law[0]
    return trials, diagonal


def boxes():
    trials = tests = collisions = 0
    for d in (3, 4, 5):
        for r in range(3):
            m = 4 * (r + 1) * d
            for steps in product((1, 3, 6), repeat=r + 1):
                widths = (1,) + (2,) * r
                values = Counter({0: 1})
                small = {0}
                for v, a in zip(steps, widths):
                    nxt = Counter()
                    for k, weight in values.items():
                        for i in range(-m * a, m * a + 1):
                            nxt[k + i * v] += weight
                    values = nxt
                    small = plus(small, {i * v for i in range(-a, a + 1)})
                total = sum(values.values())
                assert total == prod(2 * m * a + 1 for a in widths)
                collisions += len(values) < total
                for z in small:
                    loss = sum(
                        max(0, weight - values[t - z]) for t, weight in values.items()
                    )
                    assert 4 * d * loss <= total
                    tests += 1
                trials += 1
    return trials, tests, collisions


if __name__ == "__main__":
    print("Growth and box sums", *dyadic())
    print("Fourier identity and equality at the diagonal bound", *exact_energy())
    print("Shift tests", *boxes())
