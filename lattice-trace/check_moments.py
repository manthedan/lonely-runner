"""Direct rational tests of the moment inclusion. Python 3.10+, no dependencies."""

from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, gcd, lcm, prod
from random import Random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def normalize(row):
    g = gcd(*row)
    return tuple(x // g for x in row) if g > 1 else tuple(row)


def clear(row, basis, i):
    if not row[i]:
        return row
    return normalize(tuple(x * basis[i] - y * row[i] for x, y in zip(row, basis)))


def insert(basis, row):
    for i, b in basis.items():
        row = clear(row, b, i)
    if not any(row):
        return False
    i = next(index for index, x in enumerate(row) if x)
    row = normalize(row)
    for j in basis:
        basis[j] = clear(basis[j], row, i)
    basis[i] = row
    return True


def kernel(rows, size):
    basis = {}
    for row in rows:
        insert(basis, row)
    scale = lcm(*(b[i] for i, b in basis.items()))
    result = []
    for j in range(size):
        if j in basis:
            continue
        v = [0] * size
        v[j] = scale
        for i, b in basis.items():
            v[i] = -(scale // b[i]) * b[j]
        assert all(dot(v, b) == 0 for b in basis.values())
        result.append(normalize(v))
    return tuple(result)


@cache
def indices(r, d):
    if r == 1:
        return ((d,),)
    return tuple((d - j,) + rest for j in range(d + 1) for rest in indices(r - 1, j))


@cache
def flats(columns):
    r = len(columns[0])
    assert not kernel(columns, r)
    seen = {}
    for k in range(1, r):
        for subset in combinations(columns, k):
            annihilators = kernel(subset, r)
            if len(annihilators) != r - k:
                continue
            members = tuple(
                i
                for i, v in enumerate(columns)
                if all(dot(v, w) == 0 for w in annihilators)
            )
            seen[members] = (subset, annihilators)
    return tuple((members, subset, fs) for members, (subset, fs) in seen.items())


def multiply(f, v):
    result = Counter()
    for alpha, c in f.items():
        for j, x in enumerate(v):
            if x:
                new = list(alpha)
                new[j] += 1
                result[tuple(new)] += c * x
    return result


@cache
def conditions(subset, a, d):
    """Orthogonal complement of degree d in the a-th power of a span ideal."""
    r = len(subset[0])
    top = indices(r, d)
    rows = []
    for linear in combinations_with_replacement(subset, a):
        for alpha in indices(r, d - a):
            f = {alpha: 1}
            for v in linear:
                f = multiply(f, v)
            rows.append(tuple(f.get(i, 0) for i in top))
    return kernel(rows, len(top))


def sites(columns, weights, z, den):
    r = len(z)
    forms = [tuple(int(i == j) for i in range(r)) for j in range(r)]
    forms.extend(fs[0] for _, _, fs in flats(columns) if len(fs) == 1)
    box = []
    cuts = []
    for index, f in enumerate(forms):
        steps = [w * dot(f, v) for v, w in zip(columns, weights)]
        low = dot(z, f) + sum(min(0, t) for t in steps)
        high = dot(z, f) + sum(max(0, t) for t in steps)
        if index < r:
            box.append(range(low // den + 1, -((-high) // den)))
        else:
            cuts.append((low, tuple(den * u for u in f), high))
    for x in product(*box):
        if all(low < dot(f, x) < high for low, f, high in cuts):
            yield x


@cache
def powers(r, d):
    rows = []
    for j in range(d + 1):
        for alpha in indices(r, j):
            coefficient = factorial(j) // prod(factorial(u) for u in alpha)
            rows.append((coefficient, alpha))
    return tuple(rows)


def check(columns, weights, d, den, stats):
    r = len(columns[0])
    total = sum(weights)
    if total <= den * (r + d):
        return
    rows = []
    for members, subset, _ in flats(columns):
        k = len(subset)
        wt = sum(weights[i] for i in members)
        if total - wt <= den * (r - k):
            return
        a = min(d, max(0, (wt + den - 1) // den - k))
        if a:
            rows.extend(conditions(subset, a, d))
    top = len(indices(r, d))
    K = kernel(rows, top)
    stats["eligible"] += 1
    if not K:
        stats["zero K"] += 1
        return
    kind = "full" if len(K) == top else "proper"
    stats[kind] += 1
    labels = powers(r, d)
    for z in ((0,) * r, tuple(i - 2 for i in range(r)), (3,) * r):
        stats["translates"] += 1
        basis = {}
        for x in sites(columns, weights, z, den):
            row = tuple(c * prod(t**a for t, a in zip(x, alpha)) for c, alpha in labels)
            insert(basis, row)
            if len(basis) == len(labels):
                break
        if len(basis) < len(labels):
            stats["partial span"] += 1
        for h in K:
            assert not insert(basis, (0,) * (len(labels) - top) + h), (
                columns,
                weights,
                d,
                z,
                h,
            )
            stats["target vectors"] += 1


def main():
    rng = Random(4193019)
    totals = Counter()
    for r in range(1, 6):
        stats = Counter()
        axes = tuple(tuple(int(i == j) for i in range(r)) for j in range(r))
        if r >= 3:
            roots = axes + tuple(
                tuple(u + s * v for u, v in zip(a, b))
                for a, b in combinations(axes, 2)
                for s in (-1, 1)
            )
            for d in range(1, min(4, r) + 1):
                check(roots, (10 * (r + d) + 1,) * len(roots), d, 10 * r * r, stats)
        extra = tuple(u for u in product((0, 1), repeat=r) if any(u) and u not in axes)
        for trial in range(6 if r < 5 else 3):
            offset = list(extra)
            rng.shuffle(offset)
            vectors = axes + tuple(offset[:5])
            if trial % 2:
                vectors += (tuple(-u for u in axes[0]),)
            if trial % 3 == 0:
                vectors += ((2,) + (-1,) * (r - 1),)
            for k in range(7 if r <= 3 else 3):
                if k == 0:
                    weights = (7,) * len(vectors)
                elif k == 1:
                    weights = (8,) * len(vectors)
                else:
                    weights = tuple(rng.randrange(3, 15) for _ in vectors)
                for d in range(5 if r <= 3 else 7 - r):
                    check(vectors, weights, d, 8, stats)
        print(r, dict(sorted(stats.items())))
        totals.update(stats)
    print("Totals", dict(sorted(totals.items())))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
