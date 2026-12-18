"""Exact low-dimensional checks of saturation, interval bases and path replacements."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Use assertions.")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
    )


def short_vectors(m, budget):
    if m == 0:
        yield ()
        return
    for x in range(-budget, budget + 1):
        for y in short_vectors(m - 1, budget - abs(x)):
            yield (x, *y)


def choose_basis(s, cutoff):
    basis = []
    for vec in short_vectors(len(s), cutoff):
        if dot(s, vec):
            continue
        rows = [*basis, vec]
        if any(
            det([[row[i] for i in idx] for row in rows])
            for idx in combinations(range(len(s) - 1), len(rows))
        ):
            basis.append(vec)
            if len(basis) == len(s) - 1:
                return basis
    return None


def coordinates(z, basis):
    rows = [b[:-1] for b in basis]
    out = [
        F(det(rows[:i] + [z[:-1]] + rows[i + 1 :]), det(rows))
        for i in range(len(basis))
    ]
    assert all(
        dot(col, out) == x for col, x in zip(zip(*basis, strict=True), z, strict=True)
    )
    return out


def integral_caps(stats):
    for m in (2, 3, 4):
        for s in combinations(range(1, 11), m):
            cutoff = 5
            basis = choose_basis(s, cutoff)
            if basis is None:
                continue
            stats["spanning systems"] += 1
            source_index = s[-1] // gcd(*s)
            index = abs(det([b[:-1] for b in basis]))
            assert index % source_index == 0
            stats["proper initial sublattices"] += index > source_index
            caps = [1 + sum(map(abs, col)) for col in zip(*basis, strict=True)]
            caps[-1] += cutoff
            assert sum(caps) <= m + cutoff * m
            # Exact subset-sum calculation in the translated nonnegative box.
            bits = 1
            for speed, h in zip(s, caps, strict=True):
                block = 0
                for k in range(2 * h + 1):
                    block |= bits << (speed * k)
                bits = block
            shift = dot(s, caps)
            d = gcd(*s)
            for t in range(-s[-1] * cutoff, s[-1] * cutoff + 1):
                assert (bits >> (shift + t)) & 1 == int(t % d == 0)
                stats["interval targets"] += 1
            # Arbitrary long relations can be reduced by the real basis.
            for z in short_vectors(m, 9):
                if dot(z, s):
                    continue
                c = coordinates(z, basis)
                ints = [x.numerator // x.denominator for x in c]
                rem = [
                    x - dot(col, ints)
                    for x, col in zip(z, zip(*basis, strict=True), strict=True)
                ]
                assert dot(rem, s) == 0
                assert sum(map(abs, rem)) <= sum(sum(map(abs, b)) for b in basis)
                stats["residual relations"] += 1
                stats["nonzero residual relations"] += any(rem)


def witnesses(s, width):
    reps = {}
    for n in range(width + 1):
        for a in short_vectors(len(s), n):
            reps.setdefault(dot(s, a), a)
    return reps


def check_paths(stats):
    for speeds, sample in (
        ((1, 2, 3, 4, 5), (2, 5)),
        ((6, 9, 12, 15), (6, 9, 15)),
        ((6, 10, 15, 30), (6, 10, 15, 30)),
    ):
        width = 3
        reps = witnesses(sample, 3 * width)
        assert set(witnesses(speeds, width)) <= set(reps)
        images = [reps[x] for x in speeds]
        for z in short_vectors(len(speeds), 8):
            if dot(speeds, z):
                continue
            projected = [dot(col, z) for col in zip(*images, strict=True)]
            assert dot(projected, sample) == 0
            seq = [
                i if x > 0 else -i for i, x in enumerate(z, 1) for _ in range(abs(x))
            ]
            end = [0] * len(sample)
            corrections = [0] * len(sample)
            for start in range(0, len(seq), width):
                value = 0
                for term in seq[start : start + width]:
                    index = abs(term) - 1
                    sign = 1 if term > 0 else -1
                    nxt = value + sign * speeds[index]
                    delta = [
                        a - b - sign * c
                        for a, b, c in zip(
                            reps[nxt], reps[value], images[index], strict=True
                        )
                    ]
                    assert dot(sample, delta) == 0
                    assert sum(map(abs, delta)) <= 9 * width
                    corrections = [
                        x + y for x, y in zip(corrections, delta, strict=True)
                    ]
                    value = nxt
                    stats["prefix substitutions"] += 1
                end = [x + y for x, y in zip(end, reps[value], strict=True)]
            assert dot(sample, end) == 0
            assert [x - y for x, y in zip(end, corrections, strict=True)] == projected
            stats["block decompositions"] += 1


if __name__ == "__main__":
    stats = Counter()
    integral_caps(stats)
    check_paths(stats)
    assert min(stats.values()) > 0
    for key in sorted(stats):
        print(key, stats[key])
