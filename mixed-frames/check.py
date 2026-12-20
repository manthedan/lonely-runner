"""Exact examples of changes of projective representatives and finite frames."""

from collections import Counter, defaultdict
from functools import reduce
from itertools import permutations, product
from math import gcd


def transpose(a):
    return tuple(zip(*a, strict=True))


def times(a, b):
    return tuple(
        tuple(sum(x * y for x, y in zip(u, v, strict=True)) for v in transpose(b))
        for u in a
    )


def minor(a, i, j):
    return tuple(row[:j] + row[j + 1 :] for row in a[:i] + a[i + 1 :])


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1) ** j * u * det(minor(a, 0, j)) for j, u in enumerate(a[0]))


def adjugate(a):
    return tuple(
        tuple((-1) ** (i + j) * det(minor(a, j, i)) for j in range(len(a)))
        for i in range(len(a))
    )


def primitive(a):
    c = reduce(gcd, (abs(x) for row in a for x in row))
    return tuple(tuple(x // c for x in row) for row in a)


def order(n, p):
    assert n
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def generators(rank, d):
    for i in range(rank):
        for s in (-1, 0, 1):
            yield tuple(
                tuple(
                    (d if j == i else 1) if j == k else s * int(j == i)
                    for k in range(rank)
                )
                for j in range(rank)
            )


def changes():
    examples = preserved = dual = rows = 0
    for r in (2, 3):
        for p in (2, 3, 5):
            steps = list(generators(r, p))
            for t in generators(r, 6):
                determinant = det(t)
                for a, b in product(steps, repeat=2):
                    assert det(a) == det(b) == p
                    z = times(b, t)
                    ordinary = primitive(times(z, adjugate(a)))
                    other = primitive(times(z, transpose(a)))
                    examples += 1
                    assert (order(det(ordinary), p) - order(determinant, p)) % r == 0
                    assert (order(det(other), p) - order(determinant, p) - 2) % r == 0
                    if r > 2:
                        assert order(det(other), p) != order(determinant, p)
                        dual += 1
                    for ell in (2, 3, 5):
                        if ell != p:
                            assert order(det(ordinary), ell) == order(determinant, ell)
                            preserved += 1
                    # Clearing the denominator of the inverse in row coordinates.
                    for i in range(r):
                        v = (tuple(int(i == j) for j in range(r)),)
                        assert times(times(v, adjugate(ordinary)), ordinary) == (
                            tuple(x * det(ordinary) for x in v[0]),
                        )
                        rows += 1
    return examples, preserved, dual, rows


def roots():
    trials = symmetries = rank_two = 0
    for r in (2, 3):
        labels = tuple(permutations(range(r), 2))

        def shared(u, v):
            return u[0] == v[0] or u[1] == v[1]

        allowed = {
            tuple((p[j], p[i]) if dual else (p[i], p[j]) for i, j in labels)
            for dual in (False, True)
            for p in permutations(range(r))
        }
        for images in permutations(labels):
            trials += 1
            changed = dict(zip(labels, images, strict=True))
            if all(
                shared(u, v) == shared(changed[u], changed[v])
                for u, v in product(labels, repeat=2)
            ):
                allowed.remove(images)
                symmetries += 1
        assert not allowed
    skew = ((0, 1), (-1, 0))
    for a, b, c in product(range(-3, 4), repeat=3):
        x = ((a, b), (c, -a))
        assert times(times(skew, x), adjugate(skew)) == ((-a, -c), (-b, a))
        rank_two += 1
    return trials, symmetries, rank_two


def normalize(v, p):
    pivot = next(x % p for x in v if x % p)
    return tuple((x * pow(pivot, -1, p)) % p for x in v)


def flags():
    size = classes = pairs = hits = 0
    for p, n, r in ((2, 2, 2), (3, 1, 2), (5, 1, 2), (2, 1, 3)):
        m = p**n
        vectors = {normalize(v, p) for v in product(range(p), repeat=r) if any(v)}
        for incident in (True, False):
            counts = defaultdict(Counter)
            for flat in product(range(m), repeat=r * r):
                g = tuple(flat[i * r : (i + 1) * r] for i in range(r))
                d = det(g) % m
                if d % p == 0:
                    continue
                v = normalize(adjugate(g)[0], p)
                w = normalize(transpose(g)[int(incident)], p)
                assert (
                    sum(x * y for x, y in zip(v, w, strict=True)) % p == 0
                ) == incident
                counts[d][v, w] += 1
                size += 1
            assert len(counts) == m - m // p
            for table in counts.values():
                classes += 1
                assert len(set(table.values())) == 1
                for v, w in product(vectors, repeat=2):
                    expected = (
                        sum(x * y for x, y in zip(v, w, strict=True)) % p == 0
                    ) == incident
                    assert bool(table[v, w]) == expected
                    pairs += 1
                    hits += int(expected)
    return size, classes, pairs, hits


if __name__ == "__main__":
    for test in (changes, roots, flags):
        print(test.__name__, *test())
