"""Exact arithmetic checks for the independent-pair incidence proof."""

from collections import Counter
from itertools import combinations_with_replacement, product
from random import Random


def projective(n, p):
    for i in range(n):
        for r in product(range(p), repeat=n - i - 1):
            yield (0,) * i + (1,) + r


def lift_counts():
    tests = 0
    for p in (2, 3, 5, 7, 11):
        for n in (1, 2, 3):
            reduced = Counter()
            kills = Counter()
            transverse = n + 2
            for line in projective(transverse, p):
                a = line[2:]
                if not any(a):
                    continue
                k = pow(next(t for t in a if t), -1, p)
                reduced[tuple(k * t % p for t in a)] += 1
                # Any one nonzero component on the two-dimensional plane
                # gives annihilation probability exactly 1/p.
                for j in range(1, p):
                    kills[j] += (line[0] * j + line[1] + sum(a)) % p == 0
                tests += 1
            assert set(reduced) == set(projective(n, p))
            assert set(reduced.values()) == {p * p}
            assert all(kills[j] == p * len(reduced) for j in range(1, p))
    print(tests, "prime lines outside a plane")


def polarized():
    tests = 0
    # Over finite fields the four plane images of a homogeneous
    # polynomial given the axes have separate mixed support.
    for n in range(1, 8):
        labels = ((0, 2), (0, 3), (1, 2), (1, 3))
        support = list(combinations_with_replacement(range(4), n))
        for pair in labels:
            block = [t for t in support if set(t) == set(pair)]
            assert len(block) == n - 1
            assert not any(
                set(t) <= set(other) for t in block for other in labels if pair != other
            )
            tests += n
    print(tests, "support checks")
    # Test the noncommutative group law in scaled logarithms on a
    # two-step example, allowing all four planes simultaneously.
    rng = Random(180622)
    ring = 30
    directions = tuple(combinations_with_replacement(range(4), 2))

    def multiply(a, b):
        x, y, z = a
        u, v, w = b
        return (
            [(k + l) % ring for k, l in zip(x, u)],
            [(k + l) % ring for k, l in zip(y, v)],
            [
                (
                    r
                    + s
                    + x[i] * v[j]
                    - y[i] * u[j]
                    + (x[j] * v[i] - y[j] * u[i]) * (i != j)
                )
                % ring
                for r, s, (i, j) in zip(z, w, directions)
            ],
        )

    for _ in range(5000):
        a = tuple([rng.randrange(ring) for _ in range(n)] for n in (4, 4, 10))
        mixed = {t: rng.randrange(ring) for t in labels}
        b = [0] * 4, [0] * 4, [mixed.get(t, 0) for t in directions]
        q = multiply(a, b)
        assert a[:2] == q[:2] and q == multiply(b, a)
        for t, r, s in zip(directions, a[2], q[2]):
            assert (s - r) % ring == mixed.get(t, 0)
    print(5000, "Heisenberg plane extensions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    lift_counts()
    polarized()
