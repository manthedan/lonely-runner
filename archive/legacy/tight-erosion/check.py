"""Finite checks for the hidden-coordinate pair and volume calculation."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, gcd

if not __debug__:
    raise RuntimeError("Use assertions")


def body(weights, p):
    # Over F_2 and F_3, the absolute Fourier square is rational.
    active = []
    mass = sum(weights.values())
    for a, b in weights:
        values = [0] * p
        for (x, y), weight in weights.items():
            values[(a * x + b * y) % p] += weight
        total = sum(v * v for v in values)
        square = (p * total - mass * mass) // (p - 1)
        if 4 * square > mass * mass:
            active.append((a, b))
    return {
        (x, y) for x, y in weights if all((a * x + b * y) % p == 0 for a, b in active)
    }


def local():
    sizes = Counter()
    for p in (2, 3):
        grid = list(product(range(p), repeat=2))
        for kind in range(4):

            def weight(x, y, p=p, kind=kind):
                preferred = (True, x == y, (x, y) == (0, 1), (x + y) % p == 1)[kind]
                return 1 + (20 + x + 2 * y) * preferred

            weights = {u: weight(*u) for u in grid}
            module = body(weights, p)
            assert len(module) == (p * p, p, 1, p)[kind]
            for a, b, c, d in product(range(p), repeat=4):
                if (a * d - b * c) % p == 0:
                    continue

                def linear(u, a=a, b=b, c=c, d=d, p=p):
                    x, y = u
                    return ((a * x + b * y) % p, (c * x + d * y) % p)

                target = {linear(u) for u in module}
                for i, j in grid:
                    moved = {}
                    for u, mass in weights.items():
                        x, y = linear(u)
                        moved[(x + i) % p, (y + j) % p] = mass
                    assert body(moved, p) == target
                    sizes[p, len(module)] += 1
    print("local shapes", sum(sizes.values()), sorted(sizes.items()))


def volume():
    tests = exact = 0
    for i, j in product(range(1, 5), range(1, 4)):
        order = 2**i * 3**j
        weights = [(u * u + 3 * u + 5) % 13 + 1 for u in range(order)]
        total = sum(weights)
        norm = Fraction(order * sum(x * x for x in weights), total * total)
        for d in range(1, order + 1):
            if order % d:
                continue
            # The reference subgroup consists of multiples of d.
            uniform_volume = Fraction(1, d)
            last = Fraction()
            for n in range(1, 10):
                index = gcd(order, d * factorial(n))
                relative_volume = Fraction(d, index)
                fibers = [sum(weights[u::index]) for u in range(index)]
                pair_prob = Fraction(sum(w * w for w in fibers), total * total)
                current = pair_prob / relative_volume
                assert last <= current <= uniform_volume * norm
                last = current
                if index == order:
                    exact += 1
                    assert current == uniform_volume * norm
                tests += 1
            assert last == uniform_volume * norm
    print("volume, exact", tests, exact)


def translates():
    cases = memberships = 0
    for order in range(2, 17):
        size = 8 * order
        for step, shift in product(range(order), range(3)):
            for jump in range(1, 4):
                modulus = gcd(order, jump * step)
                window = {z for z in range(order) if (z - shift) % modulus == 0}
                length = size // (2 * jump)
                big_end = 5 + (length - 1) * jump
                small_count = big_count = 0
                for origin in range(order):
                    times = {
                        t
                        for t in range(big_end)
                        if (origin + step * t) % order in window
                    }
                    big_count += len(times)
                    first = times.intersection(range(5))
                    if first:
                        small_count += 1
                        x = min(first)
                        copies = {x + i * jump for i in range(length)}
                        assert len(copies) == length and copies <= times
                        memberships += length
                assert big_count == big_end * len(window)
                assert small_count * length <= big_count
                cases += 1
    print("translation bounds, repeated memberships", cases, memberships)


if __name__ == "__main__":
    local()
    volume()
    translates()
