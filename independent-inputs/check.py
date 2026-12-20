"""Exact checks of finite calculations in Independent Inputs."""

from fractions import Fraction as Q
from itertools import (
    combinations,
    combinations_with_replacement,
    pairwise,
    permutations,
    product,
)
from math import prod


def cancellations():
    tested = lost = conditions = 0
    primes = (2, 3, 5, 7, 11)
    for p in primes:
        for a, b in product(range(1, p), repeat=2):
            n = 0
            for u, v in product(range(1, p), repeat=2):
                n += (a * u + b * v) % p == 0
                tested += 1
            assert n == p - 1
            lost += n
    for k in range(1, len(primes) + 1):
        for active in combinations(primes, k):
            den = sum(p + 1 for p in active)
            size = prod(active)
            terms = [
                sum(p * (p + 1) for p in active if n % p == 0) for n in range(size)
            ]
            assert sum(terms) == size * den
            assert sum((s - den) ** 2 for s in terms) == size * sum(
                (p + 1) ** 2 * (p - 1) for p in active
            )
            conditions += size
    return tested, lost, conditions


def local():
    primes = (2, 3, 5, 7)
    checked = accepted = foreign = 0
    for p, q, l in permutations(primes, 3):
        r = Q(q, p)

        def test(x, a, b):
            return x.numerator % a == 0 and x.denominator % b != 0

        for x in range(-3 * p, 4 * p):
            for y in range(-2 * p, 3 * p):
                for extra in (0, 1):
                    u = Q(x, l) if extra else Q(x)
                    v = Q(y) - u
                    keep = test(u, p, q) and test(v, p, q)
                    assert keep == (test(r * u, q, p) and test(r * v, q, p))
                    checked += 1
                    if keep:
                        accepted += 1
                        foreign += u.denominator != 1
                        assert (u + v).denominator == 1
                        assert (r * (u + v)).denominator == 1
                        assert (u + v).numerator % p == 0
                        assert (r * (u + v)).numerator % q == 0
    assert foreign
    return checked, accepted, foreign


def trace_product(a, b):
    return sum(x * y for row_a, row_b in zip(a, b) for x, y in zip(row_a, row_b))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def gram(y):
    return tuple(tuple(sum(x * z for x, z in zip(a, b)) for b in y) for a in y)


def permute(m, order):
    return tuple(tuple(m[i][j] for j in order) for i in order)


def trace_one(m):
    return tuple(tuple(Q(a, trace(m)) for a in row) for row in m)


def restrict(m, mask):
    return tuple(
        tuple(int(i in mask and j in mask) * entry for j, entry in enumerate(row))
        for i, row in enumerate(m)
    )


def projected():
    checked = weighted = dropped = 0
    for values in product(range(-1, 2), repeat=6):
        y = tuple(zip(values[::2], values[1::2]))
        source = gram(y)
        if not trace(source):
            continue
        for bits in product(range(2), repeat=3):
            keep = {i for i, z in enumerate(bits) if z}
            cut = restrict(source, keep)
            checked += 1
            if not trace(cut):
                dropped += 1
                continue
            for order in ((2, 0, 1), (2, 1, 0)):
                target_y = tuple(
                    tuple(3 * z if i in keep else z + 1 for z in y[i][::-1])
                    for i in order
                )
                target = gram(target_y)
                retained = {i for i, j in enumerate(order) if j in keep}
                cut2 = restrict(target, retained)
                before = permute(cut, order)
                assert trace(cut2) == 9 * trace(cut)
                assert trace_one(before) == trace_one(cut2)
                assert trace_product(before, before) == trace_product(cut, cut)
                weighted += 1
    return checked, dropped, weighted


def coupled():
    # A finite digit analogue of (14)–(15), using all prefix lengths.
    terms = steps = 0
    for m in range(2, 6):
        states = tuple(product(range(2), repeat=m))
        matrices = {}
        for bits in states:
            for z in (-1, 1):
                a = sum((i + 1) * b for i, b in enumerate(bits))
                matrices[bits, z] = trace_one(gram(((z, a), (1, z - a))))
        mean = tuple(
            tuple(
                sum(v[i][j] for v in matrices.values()) / len(matrices)
                for j in range(2)
            )
            for i in range(2)
        )
        previous = 2
        for cut in range(m + 1):
            sample = 0
            for u in states:
                for prefix in product(range(2), repeat=cut):
                    v = prefix + u[cut:]
                    for z, w in product((-1, 1), repeat=2):
                        s, t = matrices[u, z], matrices[v, w]
                        value = trace_product(s, t)
                        assert value == trace_product(
                            permute(s, (1, 0)), permute(t, (1, 0))
                        )
                        sample += value
                        terms += 1
            sample /= 4 * len(states) * 2**cut
            assert sample <= previous
            previous = sample
            steps += 1
        assert sample == trace_product(mean, mean)
    return terms, steps


def covering():
    n = 19
    u = Q(8, 7)

    def f(x):
        return x * x / (x - 1)

    def fs(xs):
        return sum((n - j) * f(x) for j, x in enumerate(xs, 1))

    for k in range(n + 1):
        assert k * (k - 1) // 2 >= 2 * k - 3
    extremal = {k: tuple(u * min(k, j) for j in range(1, n)) for k in range(1, n)}
    values = {k: fs(v) for k, v in extremal.items()}
    assert max(values.values()) == max(values[1], values[n - 1])
    assert values[1] == Q(10944, 7)
    upper = (n - 1) * f(u) + sum((n - j) * (u * j + 1 + Q(7, 9)) for j in range(2, n))
    assert values[n - 1] <= upper == Q(12032, 7) < 1750
    mixtures = 0
    for ks in combinations_with_replacement(range(1, n), 3):
        v = tuple(sum(row) / 3 for row in zip(*(extremal[k] for k in ks)))
        assert fs(v) <= sum(values[k] for k in ks) / 3
        inc = [a - b for a, b in zip(v, (0,) + v)] + [0]
        assert inc[0] == u
        assert all(a >= b for a, b in pairwise(inc))
        assert [3 * (a - b) / u for a, b in pairwise(inc)] == [
            ks.count(k) for k in range(1, n)
        ]
        mixtures += 1
    return n + 1, len(values), mixtures


if __name__ == "__main__":
    for test in (cancellations, local, projected, coupled, covering):
        print(test.__name__, *test())
