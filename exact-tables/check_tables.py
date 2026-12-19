"""Verify the open-cell path criterion by exact planar subdivisions."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, gcd


def dot(p, x):
    return p[0] * x[0] + p[1] * x[1]


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def split(poly, row, const):
    vals = [dot(row, x) - const for x in poly]
    if min(vals) >= 0 or max(vals) <= 0:
        return (poly,)
    left = []
    right = []
    for i, (x, a) in enumerate(zip(poly, vals)):
        y, b = poly[i - 1], vals[i - 1]
        if a * b < 0:
            p = tuple((a * v - b * u) / (a - b) for u, v in zip(x, y))
            left.append(p)
            right.append(p)
        if a <= 0:
            left.append(x)
        if a >= 0:
            right.append(x)
    return left, right


def area(poly):
    return abs(sum(det(poly[i - 1], x) for i, x in enumerate(poly))) / 2


def select_pairs(delta, ends):
    cap = ends[-1]
    domain = [
        (delta, 1 - delta),
        (1 - delta, delta),
        (F(1), delta),
        (F(1), F(1)),
        (delta, F(1)),
    ]
    assert 0 < delta < F(1, 4)
    assert all(a < b for a, b in zip((0, *ends), ends))

    def lo(p):
        return min(dot(p, x) for x in domain)

    pairs = [
        (u, n - u)
        for n in range(1, ceil(cap / delta))
        for u in range(n + 1)
        if lo((u, n - u)) < cap
    ]
    cuts = {(p, b) for p in pairs for b in ends}
    cuts.update((plus(p, q), F(abs(det(p, q)))) for p, q in combinations(pairs, 2))
    lines = set()
    for (a, b), c in cuts:
        g = gcd(a, b)
        if lo((a, b)) < c < a + b:
            lines.add(((a // g, b // g), c / g))

    cells = [domain]
    for row, c in sorted(lines):
        cells = [piece for poly in cells for piece in split(poly, row, c)]
    assert sum(map(area, cells)) == area(domain)
    for poly in cells:
        assert area(poly) > 0
        x = tuple(sum(a) / len(a) for a in zip(*poly))
        assert all(dot(row, x) != c for row, c in lines)
        available = []
        for p in pairs:
            h = dot(p, x)
            if h < cap:
                cell = next(i for i, b in enumerate(ends) if h <= b)
                available.append((p, cell, h))
        yield x, available


def connected(selected):
    reached = {p for p in selected if p[1] == 0}
    pending = list(reached)
    while pending:
        p = pending.pop()
        if p[0] == 0:
            return True
        for q in selected.keys() - reached:
            if selected[p] + selected[q] > abs(det(p, q)):
                reached.add(q)
                pending.append(q)
    return False


def intervals(x, selected):
    # Independent interval sweep at the sample point, including the endpoints.
    a, b = x
    pieces = sorted(
        ((v * b - a * b) / h, (v * b + a * b) / h) for (_, v), h in selected.items()
    )
    end = F(0)
    for l, r in pieces:
        if l >= end:
            break
        end = max(r, end)
    return end > 1


def cases(delta, ends, tables):
    checks = 0
    tally = dict.fromkeys(tables, 0)
    for x, entries in select_pairs(delta, ends):
        for masks in tables:
            modulus = len(masks[0])
            assert len(masks) == len(ends)
            assert all(len(m) == modulus for m in masks)
            assert all(
                all(c == "1" for c in m)
                for j, m in enumerate(masks)
                if ends[j] <= delta or 1 - delta < ends[j] <= 1
            )
            for r in product(range(modulus), repeat=2):
                if gcd(*r, modulus) != 1:
                    continue
                sel = {
                    p: h for p, c, h in entries if masks[c][dot(p, r) % modulus] == "1"
                }
                ok = connected(sel)
                assert ok == intervals(x, sel)
                checks += 1
                tally[masks] += int(not ok)
    assert {m: n == 0 for m, n in tally.items()} == tables, tally
    return checks


if __name__ == "__main__":
    d = F(1, 5)
    examples = {
        ("1", "1", "1", "0"): True,  # the initial interval
        ("11", "10", "11", "10"): True,  # the even interval plus the strips
        ("111", "111", "111", "010"): True,  # initial interval with extra speeds
        ("1", "0", "1", "0"): False,  # only the strips
        ("11", "10", "11", "00"): False,  # truncated even interval
        ("11", "01", "11", "00"): False,
    }
    print(
        "Two-unit cutoff, cells and residues",
        cases(d, (d, 1 - d, F(1), F(2)), examples),
    )
    extras = {
        ("1", "1", "0", "1", "0"): False,
        ("1", "1", "1", "1", "0"): True,
        ("11", "11", "10", "11", "00"): False,
    }
    print(
        "Six-fifths cutoff, cells and residues",
        cases(d, (d, F(3, 5), 1 - d, F(1), F(6, 5)), extras),
    )
