"""Exact checks for sampling.md, including one nonprime field."""

from collections import Counter
from fractions import Fraction
from itertools import product


def check_geometry(r, m):
    """Check a generic anchor span with quotient projective plane."""
    dim = m + 3
    field = range(r)
    if r == 4:
        # F2[t]/(t^2+t+1), encoded by coefficient bits.
        add = [[i ^ j for j in field] for i in field]
        mul = [
            [0, 0, 0, 0],
            [0, 1, 2, 3],
            [0, 2, 3, 1],
            [0, 3, 1, 2],
        ]
    else:
        add = [[(i + j) % r for j in field] for i in field]
        mul = [[(i * j) % r for j in field] for i in field]
    inv = [0] + [mul[i].index(1) for i in range(1, r)]
    nonzero = range(1, r)

    def scale(c, u):
        return tuple(mul[c][i] for i in u)

    def shift(u, c, v):
        return tuple(add[i][mul[c][j]] for i, j in zip(u, v))

    def point(u):
        return scale(inv[next(i for i in u if i)], u)

    def line(u, v):
        return {point(shift(u, c, v)) for c in nonzero}

    def group_cosets(directions, level):
        result = {}
        for u in directions:
            if any(u[level:]):
                result.setdefault(point(u[level:]), set()).add(u)
        for coords, members in result.items():
            assert members == {
                point(pre + coords) for pre in product(field, repeat=level)
            }
        return result

    space = {point(s) for s in product(field, repeat=dim) if any(s)}
    assert len(space) == (r**dim - 1) // (r - 1)
    anchors = [tuple(int(i == j) for i in range(dim)) for j in range(m + 1)]
    bins = group_cosets(space, m)
    children = group_cosets(space, m + 1)
    assert len(bins) == r * r + r + 1
    cert = Counter()
    for members in bins.values():
        for u in members:
            reached = {u}
            for h in anchors[:m]:
                reached = reached.union(*(line(s, h) for s in reached))
            assert reached == members
            cert["averages"] += 1

    order = sorted(space)
    for k in range(3):
        full = {x for i, x in enumerate(order) if (i * i + k * i + 1) % 13 < 7}
        if k == 1:
            full = set().union(*list(bins.values())[: len(bins) // 2])
        if k == 2:
            full = {x for i, x in enumerate(order) if i % (r + 1) != 0}
        small = {x for i, x in enumerate(order) if i % 5 < 3} & full

        def proportions(groups, small=small, full=full):
            return {
                x: Fraction(len(v & small), len(v & full))
                for v in groups.values()
                for x in v & full
            }

        f = proportions(bins)
        g = proportions(children)
        assert sum(f.values()) == len(small & f.keys())
        drop = sum((f[x] - g[x]) ** 2 for x in g)
        assert drop == sum(f[x] ** 2 - g[x] ** 2 for x in g)
        energy = sum((f[x] - f[y]) ** 2 for x in g for y in line(x, anchors[-1]) & full)
        assert energy <= 4 * r * drop
        cert["projection tests"] += 1

        left = right = Fraction()
        for i, xs in bins.items():
            for j, ys in bins.items():
                if i == j:
                    continue
                counts = Counter()
                for x in xs & small:
                    for y in ys & small:
                        for z in line(x, y) & small:
                            counts[point(z[m:])] += 1
                for c in nonzero:
                    cj = scale(c, j)
                    kvec = shift(i, 1, cj)
                    index = point(kvec)
                    zs = bins[index]
                    # Coordinates relative to representatives i, c*j and i+c*j.
                    A, B, C = [
                        {u for u in product(field, repeat=m) if point(u + v) in small}
                        for v in (i, cj, kvec)
                    ]
                    t = sum(shift(u, 1, v) in C for u in A for v in B)
                    assert t == counts[index]
                    n, o, h = (len(v & full) for v in (xs, ys, zs))
                    top, middle, bottom = sorted((n, o, h), reverse=True)
                    denom = n * o + n * h + o * h
                    score = Fraction(3 * t, denom) if denom else Fraction()
                    assert 0 <= score <= 1
                    assert top * score <= 3 * bottom
                    left += n * o * score
                    right += t
                    cert["coset triples"] += 1
                    cert["additions"] += t
                    cert["zero case"] += middle > 0 and bottom == 0
        assert left == right
        cert["sampling identities"] += 1
    return cert


if __name__ == "__main__":
    results = Counter()
    for field_size, dimension in ((2, 1), (2, 3), (3, 2), (4, 1), (5, 1)):
        results.update(check_geometry(field_size, dimension))
    for name, amount in sorted(results.items()):
        print(name, amount)
