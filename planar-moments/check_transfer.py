"""Exact scalar probabilities and torus sections on small signed examples."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod
from random import Random


def dot(v, w):
    return sum(i * j for i, j in zip(v, w, strict=True))


def areas(a, N):
    """Density for a cube slice by differentiating its truncated-simplex volume."""
    w = tuple(map(abs, a))
    upper = sum(w)
    levels = (upper - 1) // N
    answer = {}
    for level in range(-levels, levels + 1):
        value = sum(
            (-1) ** sum(bits) * max(0, upper - N * level - 2 * dot(bits, w)) ** 2
            for bits in product(range(2), repeat=3)
        )
        answer[level] = Q(value, 2 * prod(w) * N**2)
        assert value > 0
    assert all(answer[i + 1] <= answer[i] == answer[-i] for i in range(levels))
    assert sum(answer.values()) - answer[0] <= Q(8, N**3)
    return answer


def scalar(v, a, M, N):
    """Count lengths over [0,M] in units of the common endpoint denominator."""
    assert N >= 5 and all(v)
    D = N * lcm(*v)
    speed = max(map(abs, v))
    steps = [D // (N * abs(w)) for w in v]
    histogram = Counter()
    for j in range(M * speed + 1):
        # Other numerators are within 2/N of the values at the fastest center.
        m = [(2 * j * w + speed) // (2 * speed) for w in v]
        lo, hi = 0, M * D
        for w, n, r in zip(v, m, steps, strict=True):
            center = D * n // w
            lo = max(lo, center - r)
            hi = min(hi, center + r)
        if hi > lo:
            histogram[dot(a, m), tuple(n % M for n in m)] += hi - lo
    return {k: Q(t, M * D) for k, t in histogram.items()}


def compare(x, y, A, B, M, N):
    v = [A * x[i] + B * y[i] for i in range(3)]
    d = [x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3)]
    if not all(v) or not all(d):
        return None
    g = gcd(*v)
    D = gcd(*d)
    assert not D % g
    a = [t // D for t in d]
    exact = scalar(v, a, M, N)
    cap = Q(2 * g, M * N * max(map(abs, v)))
    tested = nonzero = observed = 0
    for level, value in areas(a, N).items():
        legal = 0
        for t in product(range(M), repeat=3):
            if (dot(a, t) - level) % M:
                continue
            prob = exact.pop((level, t), 0)
            # The line width has interval superlevel sets and height at most
            # 2 in the fastest error coordinate. Each superlevel count differs
            # from the corresponding normalized length by at most one.
            assert abs(prob - value / M**2) <= cap
            legal += 1
            tested += 1
            nonzero += level != 0
            observed += level != 0 and prob > 0
        assert legal == M**2
    assert not exact
    return tested, nonzero, observed


def main():
    rng = Random(918273)
    triples = axis = 0
    total = [0, 0, 0]
    for j in range(400):
        choices = [i for i in range(-4, 5) if i]
        x, y = rng.choices(choices, k=3), rng.choices(choices, k=3)
        if j % 2:
            x[-1] = 0
        A, B = rng.choice([(3, 5), (29, 30), (47, 61), (103, 104)])
        result = compare(x, y, A, B, rng.randint(1, 4), rng.randint(5, 9))
        if result is not None:
            triples += 1
            axis += x[-1] == 0
            for i, c in enumerate(result):
                total[i] += c
    print(f"{triples} signed triples, {axis} axis cases")
    print(f"{total[0]} sections with residues, {total[1]} on nonzero levels")
    print(f"{total[2]} nonzero-level sections with positive scalar measure")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
