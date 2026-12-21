"""Finite checks for the divisibility argument and the mixed moment estimates."""

from fractions import Fraction
from itertools import permutations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("This check requires assertions enabled.")


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for first in range(n + 1):
        for rest in compositions(n - first, k - 1):
            yield (first, *rest)


def cells(table, mask):
    """Counts of joint values of the selected bits."""
    counts = {}
    for bits, n in enumerate(table):
        key = bits & mask
        counts[key] = counts.get(key, 0) + n
    return counts


def mutual(table, a, b):
    """Return exp(n I(A; B)), a rational for n equally weighted samples."""

    def power(mask):
        return prod(k**k for k in cells(table, mask).values())

    return Fraction(power(0) * power(a | b), power(a) * power(b))


def potential(table):
    return prod(mutual(table, a, b) for a, b in ((1, 2), (2, 4), (4, 1)))


def split_ratio(table):
    """Split by the first bit, verifying both formulas for the drop."""
    left = tuple(n if i % 2 == 0 else 0 for i, n in enumerate(table))
    right = tuple(n if i % 2 == 1 else 0 for i, n in enumerate(table))
    ratio = potential(table) / (potential(left) * potential(right))
    assert ratio == (mutual(table, 1, 2) * mutual(table, 1, 4)) ** 2 / mutual(
        table, 1, 6
    )
    return ratio


def entropy():
    tables = 0
    for n in range(1, 7):
        for table in compositions(n, 8):
            split_ratio(table)
            tables += 1

    # Here each bit means failure to divide and h=1/1024.
    violations = 0
    for k in range(1, 7):
        for counts in compositions(k, 7):
            table = (1024 - k, *counts)
            u = cells(table, 1)[1]
            if not 1 <= u <= 2 or table[1]:
                continue
            if cells(table, 2)[2] > 2 or cells(table, 4)[4] > 2:
                continue
            # log(3) > 1, so this implies a potential drop of at least u/1024.
            assert split_ratio(table) >= 3**u
            violations += 1
    print("Entropy splits", tables, "rare violations", violations)


def independence():
    # Bits now mean divisibility. Exclude exactly two successes.
    count = independent = nontrivial = 0
    for n in range(1, 21):
        for zero, a, b, c, all_three in compositions(n, 5):
            count += 1
            means = (a + all_three, b + all_three, c + all_three)
            if any(x * y != n * all_three for x, y in permutations(means, 2)):
                continue
            independent += 1
            if all_three:
                x, y, z = means
                assert x == y == z
                assert zero * n == (n - x) * (n - 2 * x)
                nontrivial += 0 < x < n
            assert all_three == n or 2 * all_three <= min(means)
    print(
        "Divisibility tables",
        count,
        "pairwise independent",
        independent,
        "with shared probability in (0,1)",
        nontrivial,
    )


def records():
    primes = (2, 3, 5, 7)
    exponents = (4, 3, 2, 2)
    losses = (1, 2, 0, 1)
    softener = prod(p**a for p, a in zip(primes, losses))
    stages = [
        tuple(p ** max(0, a - s * b) for p, a, b in zip(primes, exponents, losses))
        for s in range(7)
    ]
    orders = list(permutations(range(4)))
    harmonic = sum(Fraction(1, i) for i in range(1, 5))
    tests = 0
    for powers in product(*(range(a + 1) for a in exponents)):
        label = prod(p**a for p, a in zip(primes, powers))
        changes = 0
        for order in orders:
            previous = None
            for stage in stages:
                prefix = []
                divisor = 1
                for j in order:
                    divisor *= stage[j]
                    prefix.append(divisor)
                failures = [label % d != 0 for d in prefix]
                if previous is not None:
                    old, old_failures = previous
                    assert prefix == [d // gcd(d, softener) for d in old]
                    changes += failures != old_failures
                    assert all(
                        not new or was for new, was in zip(failures, old_failures)
                    )
                    tests += 1
                previous = (prefix, failures)
        # Prefix failures are a final segment, determined by the first failure.
        assert changes <= len(orders) * harmonic
    print("Prefix and record transitions", tests)


def crossing():
    sides = (2, 3)
    box = list(product(*(range(-s, s + 1) for s in sides)))
    powers = (2, 4, 8, 16, 3, 9, 27, 5, 25, 7)
    minimum = 2 * min(sides) + 1
    tests = heights = 0
    for h, a, b in product(range(-3, 4), repeat=3):
        if a == b == 0:
            continue
        g = gcd(h, a, b)
        rows = [h + a * i + b * j for i, j in box]
        for power in powers:
            hits = sum((v // g) % power == 0 for v in rows)
            assert hits * power * minimum <= len(box) * (minimum + power)
            tests += 1
        for v, w in product(rows, range(1, 33)):
            if v:
                height = max(abs(v), w) // gcd(v, w)
                assert height * g * gcd(w, v // g) >= abs(v)
                heights += 1
    print("Prime-power box tests", tests, "crossing heights", heights)


def subgrids():
    # All lengths are in units of 1/(Nxy).
    size = 9
    tests = 0
    for x, y in product(range(1, 21), repeat=2):
        g = gcd(x, y)
        for d in range(1, x + 1):
            if x % d:
                continue
            for e in range(1, y + 1):
                if y % e:
                    continue
                total = 0
                for i, j in product(range(0, x, d), range(0, y, e)):
                    delta = (i * y - j * x) % (x * y)
                    if not delta:
                        continue
                    distance = size * min(delta, x * y - delta)
                    overlap = max(0, min(2 * min(x, y), x + y - distance))
                    if overlap:
                        assert (g * delta) % (x * y) != 0
                    total += overlap
                assert total * size * d * e <= 4 * x * y
                tests += 1
    print("Distinct-center subgrid and projection tests", tests)


if __name__ == "__main__":
    entropy()
    independence()
    records()
    crossing()
    subgrids()
