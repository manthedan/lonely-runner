"""Test the arbitrary-residue comparisons in one.md, Section 5.

Widths are exact rational extrema of the (horizontal,layer,deficit)
zonotope. A closed candidate has only the necessary limiting inequalities
from an actual response. Open candidates must all occur at large p. This
checks the logical distinction without simulating the rounding procedure.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from random import Random


def cross(v, w):
    return tuple(v[i] * w[j] - v[j] * w[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def facets(columns):
    # Capacity numerators, i.e. the entire sum is scaled by denominator n.
    out = []
    for v, w in combinations(columns, 2):
        normal = cross(v, w)
        if not any(normal):
            continue
        if normal[2] < 0:
            normal = tuple(-t for t in normal)
        values = [dot(normal, x) * a for x, a in columns.items()]
        out.append(
            (normal, sum(min(0, t) for t in values), sum(max(0, t) for t in values))
        )
    return out


def projected_depth(data, horizontal, layer):
    interior = True
    lo = hi = None
    for (a, b, c), lower, upper in data:
        rhs = a * horizontal + b * layer
        if c == 0:
            if not lower <= rhs <= upper:
                return None
            interior &= lower < rhs < upper
            continue
        l, r = Fraction(lower - rhs, c), Fraction(upper - rhs, c)
        lo = max(lo, l) if lo is not None else l
        hi = min(hi, r) if hi is not None else r
        if lo > hi:
            return None
    return lo, hi, interior and lo < hi


def configs():
    rng = Random(4861)
    for n in (4, 5, 6):
        for form in (1, 2):
            for _ in range(45):
                d = rng.choice((1, 2, 3)) if form == 1 else 1
                b = rng.randint(1, n - 1)
                columns = {(d, 0, 0): n - b, (d, 0, 1): b}
                if form == 1:
                    horizontal = [rng.randrange(-2, 4) for _ in range(2 * n)]
                    if rng.randrange(2):
                        horizontal[: n + 1] = [rng.choice((0, 1))] * (n + 1)
                    if (
                        len(set(horizontal)) < 2
                        or gcd(d, *(v - horizontal[0] for v in horizontal)) != 1
                    ):
                        continue
                else:
                    loss = rng.randrange(1, n + 1)
                    horizontal = [1 - loss] + [1] * (2 * n - 1)
                    if loss >= 2 and rng.randrange(2):
                        horizontal[:2] = [0, 2 - loss]
                # Split every heavy horizontal atom into distinct heights.
                extra = Counter()
                for label, count in Counter(horizontal).items():
                    if count >= n:
                        extra[label] = count - n + 1
                if sum(extra.values()) > n - b:
                    continue
                if not extra:
                    extra[rng.choice(horizontal)] = 1
                for label, count in Counter(horizontal).items():
                    for deficit, size in ((0, count - extra[label]), (1, extra[label])):
                        if size:
                            columns[label, 1, deficit] = size
                if max(columns.values()) < n:
                    yield form, n, columns
        # Deliberately include equality, narrow widths, d>1 and signed labels.
        for b in range(1, n - 1):
            for d in (1, 2):
                for sign in (-1, 1):
                    for h in range(1, n - b):
                        yield (
                            1,
                            n,
                            {
                                (d, 0, 0): n - b,
                                (d, 0, 1): b,
                                (0, 1, 0): n - h,
                                (0, 1, 1): h,
                                (sign, 1, 0): n - 1,
                                (sign, 1, 1): 1,
                            },
                        )
                        if b + h + 1 <= n:
                            data = {
                                (d, 0, 0): n - b,
                                (d, 0, 1): b,
                                (1, 1, 0): n - 1,
                                (1, 1, 1): h + 1,
                                (1 - sign, 1, 0): n - h,
                            }
                            yield 1, n, data
                            if d == 1 and sign == 1:
                                yield 2, n, data


def audit(form, n, columns, stats):
    stats["configurations", form] += 1
    assert max(columns.values()) < n
    for j, mass in ((0, n), (1, 2 * n)):
        assert sum(m for (_, y, _), m in columns.items() if y == j) == mass
        assert 0 < sum(z * m for (_, y, z), m in columns.items() if y == j) < n
    assert sum(z * m for (_, _, z), m in columns.items()) <= n
    h_mass = Counter()
    for (x, y, z), m in columns.items():
        if y:
            h_mass[x] += m
    heavy = max(h_mass.values()) > n
    if form == 2:
        assert heavy and h_mass[1] > n and max(h_mass) == 1
        assert 0 < sum((1 - x) * m for x, m in h_mass.items()) <= n
    inequalities = facets(columns)
    min_x = sum(min(0, x * m) for (x, _, _), m in columns.items())
    max_x = sum(max(0, x * m) for (x, _, _), m in columns.items())
    for X, S in product(range(n + 1), repeat=2):
        levels = []
        for j in range(3):
            layer = S + j * n
            if layer > 2 * n:
                break
            for i in range((min_x - X) // n, 1 + (max_x - X) // n):
                h = projected_depth(inequalities, X + i * n, layer)
                if h is not None:
                    levels.append((i, j, layer, *h))
        if form == 1:
            middle = [t for t in levels if t[2] == n and t[-1]]
            for _, _, layer, lo, hi, _ in levels:
                if layer == 0:
                    assert max(t[4] for t in middle) > hi
                elif layer == 2 * n:
                    assert min(t[3] for t in middle) < lo
                else:
                    continue
                stats["endpoint comparisons", int(heavy)] += 1
        for H in range(n + 1):
            mandatory = set()
            possible = set()
            for i, j, layer, lo, hi, interior in levels:
                for k in range(3):
                    w = (j if form == 1 else i) - k
                    if H + hi < k * n or H + lo > (k + 1) * n:
                        continue
                    possible.add((w, layer, k))
                    if interior and H + hi > k * n and H + lo < (k + 1) * n:
                        mandatory.add(w)
            assert mandatory
            stats["targets", form] += 1
            if len({v % 2 for v in mandatory}) > 1:
                stats["mixed parity", form] += 1
                continue
            assert len(mandatory) == 1
            w0 = next(iter(mandatory))
            stats["consistent", form] += 1
            if (X, S, H) == (0, 0, 0):
                assert w0 == 1
            for w, layer, k in possible:
                if (w0 - w) % 2:
                    continue
                stats["same parity closed", form] += 1
                if layer in (0, 2 * n):
                    stats["endpoint", form] += 1
                if k == 2:
                    stats["carry two", form] += 1
                assert w == w0


if __name__ == "__main__":
    results = Counter()
    for config in configs():
        audit(*config, results)
    print(results)
