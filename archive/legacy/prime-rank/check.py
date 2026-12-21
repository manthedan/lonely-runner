"""Exact finite checks of Fourier selection identities. Use Python 3.10+."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Use assertions")

SPACE = range(8)


def bit(row, x):
    return (row & x).bit_count() % 2


def sign(row, x):
    return 1 - 2 * bit(row, x)


def observation(rows, x):
    return tuple(bit(row, x) for row in rows)


def law(rows, weights):
    # Every x has the same mass. The two label weights sum to eight.
    result = Counter()
    for x in SPACE:
        z = observation(rows, x)
        result[z, 0] += weights[x]
        result[z, 1] += 8 - weights[x]
    return result


def moments(rows, weights):
    # Joint Fourier moments of the observation and the binary label.
    joint = law(rows, weights)
    return tuple(
        sum(
            (-1) ** sum(a * b for a, b in zip(z, mode)) * value
            for (z, l), value in joint.items()
            if l == label
        )
        for label in range(2)
        for mode in product(range(2), repeat=len(rows))
    )


def residuals(rows, weights):
    joint = law(rows, weights)
    size = 8 // len({observation(rows, x) for x in SPACE})
    scores = [weights[x] * size - joint[observation(rows, x), 0] for x in SPACE]
    result = [sum(sign(a, x) * scores[x] for x in SPACE) for a in SPACE]
    assert sum(y * y for y in result) == 8 * sum(x * x for x in scores)
    for a in SPACE:
        if result[a]:
            bigger = rows + (a,)
            assert len({observation(bigger, x) for x in SPACE}) == 16 // size
    return result


def square(values):
    return sum(x * x for x in values)


def checks():
    primary = secondary = equal_primary = equal_secondary = 0
    for b, u, v, w in product(SPACE, range(1, 8), (2, 3, 5), range(1, 8)):
        if w == b:
            continue
        weights = [
            [4 + 2 * sign(u, x) + sign(v, x) + s * sign(w, x) for x in SPACE]
            for s in (0, 1, -1)
        ]
        assert all(0 <= min(row) <= max(row) <= 8 for row in weights)
        assert all(sum(row) == 32 for row in weights)
        assert law((b,), weights[0]) == law((b,), weights[1])
        assert law((b,), weights[0]) == law((b,), weights[2])
        data = [residuals((b,), row) for row in weights]
        maxima = [max(k * k for k in row) for row in data]
        assert 2 * maxima[0] <= maxima[1] + maxima[2]
        for a in SPACE:
            primary += 1
            s, t, h = [r[a] for r in data]
            assert 2 * s == t + h
            if 2 * maxima[0] == maxima[1] + maxima[2] and s * s == maxima[0]:
                assert s == t == h and maxima[1] == maxima[2]
                equal_primary += 1
            m, n, r = [moments((b, a), row) for row in weights]
            secondary += 1
            assert 2 * square(m) <= square(n) + square(r)
            if 2 * square(m) == square(n) + square(r):
                assert m == n == r
                assert law((b, a), weights[1]) == law((b, a), weights[2])
                equal_secondary += 1
    print(
        "primary, ties, secondary, ties",
        primary,
        equal_primary,
        secondary,
        equal_secondary,
    )


def rank_checks():
    seen = {}
    affine = 0
    for rows in product(SPACE, repeat=3):
        image = {
            sum(val << j for j, val in enumerate(observation(rows, x))) for x in SPACE
        }
        masses = tuple(
            abs(sum(sign(u, x) for x in image)) * (8 // len(image)) for u in SPACE
        )
        assert seen.setdefault(masses, image) == image
        if len(image) < 8:
            continue
        for b in SPACE:
            for a in SPACE:
                pulled = 0
                for i, row in enumerate(rows):
                    if a >> i & 1:
                        pulled ^= row
                for x in SPACE:
                    y = sum(val << j for j, val in enumerate(observation(rows, x)))
                    assert sign(a, y ^ b) == sign(a, b) * sign(pulled, x)
                affine += 1
    print("maps, images, affine", 8**3, len(seen), affine)


if __name__ == "__main__":
    checks()
    rank_checks()
