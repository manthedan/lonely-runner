"""Finite arithmetic checks for independent retention at a common center."""

from collections import Counter
from fractions import Fraction
from math import gcd, lcm
from random import Random

PRIMES = (2, 3, 5)
T = 30


def make_list(random):
    containing = sorted(random.sample(range(1, 13), random.randint(4, 9)))
    tables = {}
    intervals = {}
    for v in containing:
        if random.randrange(6) == 0:
            continue
        extra = random.choice([u for u in range(2, v + 1) if v % u == 0] + [0, 0, 0])
        tables[v] = tuple(
            all(u >= v or n * u % v != 0 for u in containing)
            and (not extra or n % extra != 0)
            for n in range(v)
        )
        left, right = sorted(random.sample(range(-6, 7), 2))
        intervals[v] = (left, right)
    return tables, intervals


def retained(mask, n):
    return mask[n % len(mask)]


def relaxed(mask, n, p):
    v = len(mask)
    w = gcd(n, v)
    while w % p == 0:
        w //= p
    return retained(mask, w)


def check_shifts(tables, tally):
    for v, row in tables.items():
        for p in PRIMES:
            for n in range(v):
                assert retained(row, p * n) <= retained(row, n)
                assert retained(row, n) <= relaxed(row, n, p)
                if retained(row, n) != relaxed(row, n, p):
                    assert n % p == 0
                    tally["relaxation gains"] += 1
                m = 1
                while v % m == 0:
                    for u in range(m):
                        n1 = n + u * (v // m)
                        assert relaxed(row, n1, p) == relaxed(row, n, p)
                        assert relaxed(row, p * n1, p) == relaxed(row, n, p)
                        tally["relaxed shifts"] += 1
                    m *= p


def center_table(data, multiplier):
    tables, intervals = data
    output = {}
    for v, mask in tables.items():
        s = multiplier * v
        interval = tuple(Fraction(t, s) for t in intervals[v])
        for n in range(T * s):
            if retained(mask, n):
                center = Fraction(n, s)
                assert center not in output
                output[center] = (v, interval)
    return output


def overlap(first, second):
    return max(0, min(first[1], second[1]) - max(first[0], second[0]))


def common_table(first, second):
    return {
        c: (first[c][0], second[c][0], overlap(first[c][1], second[c][1]))
        for c in first.keys() & second.keys()
    }


def check_pushforward(first, second, tally):
    source = common_table(center_table(first, 1), center_table(second, 1))
    for p in PRIMES:
        push = Counter()
        for c, (v, w, length) in source.items():
            z = (p * c) % T
            left = retained(first[0][v], int(p * c * v))
            right = retained(second[0][w], int(p * c * w))
            if left and right:
                assert source[z] == (v, w, length)
                push[z] += 1
                tally["surviving pairs"] += 1
            else:
                tally["lost pairs"] += 1
        for c, (v, w, _) in source.items():
            bound = p if int(c * v) % p == 0 else 0
            assert push[c] <= bound
            if push[c] < bound:
                tally["strict preimage bounds"] += 1
            tally["preimage bounds"] += 1


def radial(first, second, j, k, tally):
    tables_a, intervals_a = first
    tables_b, intervals_b = second
    numerator = Fraction(0)
    denominator = lcm(*(j * v for v in tables_a), *(k * w for w in tables_b))
    steps = {}
    for v, row_a in tables_a.items():
        for w, row_b in tables_b.items():
            x, y = j * v, k * w
            g = gcd(x, y)
            assert denominator % g == 0
            steps[x, y] = sum(
                int(retained(row_a, x * c // g) and retained(row_b, y * c // g))
                for c in range(g)
            )
            left = tuple(Fraction(t, x) for t in intervals_a[v])
            right = tuple(Fraction(t, y) for t in intervals_b[w])
            numerator += steps[x, y] * overlap(left, right)
            tally["radial terms"] += 1
    for (x, y), count in steps.items():
        stride = lcm(denominator // x, denominator // y)
        assert count == sum(
            int(
                retained(tables_a[x // j], c * x // denominator)
                and retained(tables_b[y // k], c * y // denominator)
            )
            for c in range(0, denominator, stride)
        )
    return numerator


def main():
    random = Random(20261219)
    tally = Counter()
    for _ in range(40):
        first, second = make_list(random), make_list(random)
        check_shifts(first[0], tally)
        check_shifts(second[0], tally)
        check_pushforward(first, second, tally)
        for j, k in [(1, 1), (2, 3), (3, 2), (6, 4), (7, 5)]:
            actual = common_table(center_table(first, j), center_table(second, k))
            expected = radial(first, second, j, k, tally)
            assert sum(entry[2] for entry in actual.values()) == T * expected
            tally["radial products"] += 1
    assert all(
        tally[key] > 0
        for key in ["lost pairs", "strict preimage bounds", "relaxation gains"]
    )
    for key in sorted(tally):
        print(f"{key}: {tally[key]:,}")


if __name__ == "__main__":
    main()
