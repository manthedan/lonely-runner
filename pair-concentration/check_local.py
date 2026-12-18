"""Small exact checks of slope counts, ratio coefficients and divisor moments."""

from collections import Counter
from itertools import combinations, product
from math import gcd


def ratio(a, b):
    g = gcd(a, b)
    return a // g, b // g


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    slope_count = ratio_count = sets = 0
    for n in range(2, 10):
        for w in combinations(range(-4, 5), n):
            sets += 1
            r = Counter(y - x for x, y in combinations(w, 2))
            slopes = Counter()
            for d, e in product(r, repeat=2):
                slopes[ratio(d, e)] += r[d] * r[e]
            for j, ((a, b), v) in enumerate(slopes.most_common(), 1):
                lines = Counter(b * y - a * x for x in w for y in w)
                assert sum(k * (k - 1) // 2 for k in lines.values()) == v
                assert j * v**2 <= 1000 * n**6
                slope_count += 1

            for height in (2, 3, 5):
                # Count all orthogonality matches by their reduced multiplier pair.
                mult = Counter()
                for d in r:
                    for a in range(1, height + 1):
                        mult[d * a] += r[d]
                lhs = sum(v * v for v in mult.values())
                rhs = sum(
                    r[d] * r[e] * (height // max(ratio(d, e)))
                    for d, e in product(r, repeat=2)
                )
                assert lhs == rhs
                ratio_count += len(r) ** 2
    print("slope tests", sets, "sets", slope_count, "slopes", ratio_count, "pairs")

    from math import comb, prod

    total = moment_count = 0
    for g, m in ((7, 2), (8, 2), (5, 3), (3, 4)):
        products = Counter(prod(xs) for xs in product(range(1, g + 1), repeat=2 * m))
        for value, count in products.items():
            v = value
            k2 = k4 = 1
            for p in range(2, g + 1):
                power = 0
                while v % p == 0:
                    v //= p
                    power += 1
                k2 *= comb(power + 2 * m - 1, power)
                k4 *= comb(power + 4 * m * m - 1, power)
            assert v == 1 and count <= k2 and k2 * k2 <= k4
            total += count
            moment_count += 1
    print("moment tests", total, "tuples", moment_count, "products")


if __name__ == "__main__":
    run()
