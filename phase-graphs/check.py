"""Small exact checks for singular phase interactions. Run with python3 -IB check.py."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def add(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def mul(c, x, p):
    return tuple(c * a % p for a in x)


def check_rows():
    """Scalar graph mixtures. A cyclic character sum vanishes by equal counts."""
    shifts = events = pairs = 0
    for p in (3, 5, 7):
        space = list(product(range(p), repeat=2))
        lines = [(1, j) for j in range(p)] + [(0, 1)]
        weights = {1: 2, 2: 1}

        def along(w, v, p=p, weights=weights):
            return sum(weights.get(c, 0) for c in range(1, p) if mul(-c, w, p) == v)

        def dot(v, y, p=p):
            return sum(a * b for a, b in zip(v, y)) % p

        for t in lines:
            for y in space:
                support = {c * dot(t, y) % p for c in weights}
                assert (len(support) == 1) == (dot(t, y) == 0)
                events += len(support) == 1
            for w in space:
                if (w[0] * t[1] - w[1] * t[0]) % p == 0:
                    continue
                for u in range(p):
                    v = mul(u, w, p)
                    h = Counter()
                    for y, c in product(space, weights):
                        h[dot(t, y), (c * dot(w, y) + dot(v, y)) % p] += weights[c]
                    for i in range(p):
                        for j in range(p):
                            assert h[i, j] == sum(weights.values()) - along(w, v) + (
                                p * along(w, v) if j == 0 else 0
                            )
                    for sign in [-1, 1]:
                        a = add(w, mul(sign, t, p), p)
                        nz = []
                        for b in range(p):
                            coeff = along(a, add(v, mul(b, t, p), p))
                            assert coeff in (0, along(w, v))
                            shifts += 1
                            if coeff:
                                nz.append(b)
                        assert nz == ([sign * u % p] if along(w, v) else [])
                for c, k, b in product(weights, range(1, p), range(1, p)):
                    v = mul(-c, w, p)
                    row = add(w, mul(b, t, p), p)
                    for d in weights:
                        v2 = mul(-d * k, w, p)
                        if along(mul(k, row, p), add(v2, mul(-b * k * c, t, p), p)):
                            assert v2 == mul(k, v, p)
                        pairs += 1
    print(f"character calculations: {events} events, {shifts} shifts, {pairs} partners")


def check_boxes():
    simultaneous = primes = extensions = 0
    for modulus in [2, 3]:
        grid = list(product(range(modulus), repeat=2))
        full = list(product(range(25), repeat=2))
        fibers = {u: [x for x in full if mul(1, x, modulus) == u] for u in grid}
        pieces = {
            (i, j): {(x[0] - y[0], x[1] - y[1]) for x in fibers[i] for y in fibers[j]}
            for i, j in product(grid, repeat=2)
        }
        for mask in range(1, 2 ** len(grid)):
            allowed = {x for j, x in enumerate(grid) if mask >> j & 1}
            delta = set().union(*(pieces[i, j] for i, j in product(allowed, repeat=2)))
            for i, j in product(range(-6, 7), repeat=2):
                values = [(i, j), (i, 0), (0, j)]
                assert any(
                    all((n * x, n * y) in delta for x, y in values)
                    for n in range(1, modulus + 1)
                )
                simultaneous += 1
            if mask not in (1, (1 << len(grid)) - 1):
                continue
            for q in (5, 7):
                small = {mul(1, x, q): x for x in delta if max(map(abs, x)) <= 12}
                assert len(small) == q**2
                primes += 1

                def image(x):
                    return (2 * x[0] - x[1], 3 * x[0] + 4 * x[1], 5 * x[1])

                for b in [1, 2]:
                    for a in product(range(-30, 31), repeat=2):
                        v = small[mul(-pow(b, -1, q), a, q)]
                        u = tuple((x + b * y) // q for x, y in zip(a, v))
                        assert max(map(abs, u)) <= 12
                        assert all(
                            Fraction(z, b) + t == Fraction(q, b) * s
                            for z, t, s in zip(image(a), image(v), image(u))
                        )
                        extensions += 1
    print(
        f"integer boxes: {simultaneous} simultaneous differences, {primes} prime choices, {extensions} extensions"
    )


def check_energy():
    energy = differences = 0
    for n in (2, 3):
        grid = list(product(range(n), repeat=2))
        for mask in range(1, 2 ** len(grid)):
            f = [x for i, x in enumerate(grid) if mask >> i & 1]
            for p in (2, 3, 5):
                counts = Counter(mul(1, x, p) for x in f)
                nonzero = p * p * sum(v * v for v in counts.values()) - len(f) ** 2
                assert nonzero >= 0
                if 2 * len(counts) <= p * p:
                    assert nonzero >= len(f) ** 2
                    energy += 1
                else:
                    assert (
                        len({add(x, mul(-1, y, p), p) for x in counts for y in counts})
                        == p * p
                    )
                    differences += 1
    print(f"prime residues: {energy} energy bounds, {differences} full differences")


def check_moments():
    # Lagrange interpolation recovers g from g^k through g^(k+d-1).
    evaluations = 0
    for n in range(1, 8):
        for nodes in combinations([Fraction(i, 8) for i in range(1, 8)], n):
            for k in range(1, 6):
                for x in (*nodes, Fraction(0)):
                    estimate = sum(
                        u ** (1 - k) * prod((x - v) / (u - v) for v in nodes if v != u)
                        for u in nodes
                    )
                    assert x**k * estimate == x
                    evaluations += 1
    print(f"eventual moment inversion: {evaluations} evaluations")


def main():
    check_rows()
    check_boxes()
    check_energy()
    check_moments()


if __name__ == "__main__":
    main()
