"""Finite arithmetic tests of the exponent margins and direction grouping."""

from fractions import Fraction
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def endpoint():
    # Exponents in units of 1/120 at s=11/6.
    n, s = 120, 220
    groups = rank_one = critical = 0
    for h in range(s // 2, n + 1):
        for b in range(2 * h - s + 1):
            e = 3 * h - s - b
            sigma = e - h
            for delta in range(sigma + 1):
                assert h - b - Fraction(e + delta, 2) > sigma + n // 20
                for u in range(h, n + 1):
                    p = 2 * (u - h + b)
                    target = 2 * u + b
                    for v in range(u + 1):
                        k = u - v
                        z = 2 * u + k + b
                        normal = e - delta
                        lines = e + normal + z
                        points = 2 * s + 2 * k - u
                        margin = 2 * lines + p + delta - points - 3 * target
                        assert margin == 10 * h + u - 6 * s - 3 * b - delta
                        assert margin <= 0
                        assert z - s - k - p == sigma
                        assert lines - points < target
                        assert (
                            lines + delta + p + sigma - points + s + k - normal
                            < 2 * target
                        )
                        if 8 * v <= 3 * n:
                            assert 3 * v + 6 * h - 4 * s <= -5 * n // 24
                        else:
                            gain = min(v, h - b) - (2 * h - s + delta)
                            assert gain >= sigma - delta + n // 24
                            assert sigma + n // 20 >= sigma - delta + n // 24
                        if not margin:
                            assert (h, u, delta, b) == (n, n, 0, 0)
                            assert e * 6 == 7 * n
                            assert 3 * points == 8 * n + 6 * k
                            assert 3 * lines == 13 * n + 3 * k
                            critical += 1
                        groups += 1
    for v in range(n + 1):
        for ell in range(v + 1):
            loss = 4 * (v - ell) - 3 * max(0, v - 2 * ell)
            assert loss >= 0
            assert bool(loss) == (v != ell)
            rank_one += 1
    print(
        "endpoint cases, single-direction tests, critical cases",
        groups,
        rank_one,
        critical,
    )


def exponents():
    cases = 0
    for k in range(121):
        kap = Fraction(k, 120)
        rho = Fraction(1, 3) + kap
        points = 2 + 2 * rho
        lines = 4 + rho
        desired = 4 + 2 * rho
        assert 2 * (points + lines) == 3 * desired
        reached = Fraction(0)
        for _ in range(6):
            reached = rho + reached / 2
        assert reached == 2 * rho - rho / 32
        lower = 4 + reached
        upper = (2 * points + 4 + kap + lines) / 3
        assert lower >= desired - Fraction(1, 24)
        assert upper == desired - Fraction(1, 9)
        assert max(lines, points, upper) < lower
        cases += 1
    print("six-step growth tests", cases)


def add(A, B):
    return {(x + a, y + b) for (x, y), (a, b) in product(A, B)}


def differences(A, B):
    return add(A, {(-x, -y) for x, y in B})


def grouped_directions():
    tests = cells = meets = 0
    square = list(product(range(-1, 2), repeat=2))
    centers = list(product(range(-5, 6), repeat=2))
    segments = [{(i, j) for i in range(-2, 3) for j in (h, h + i)} for h in (-2, 0, 2)]
    for A in combinations(square, 4):
        D = differences(A, A)
        D2 = add(D, D)
        D3 = add(D2, D)
        for step in (1, 2, 3):
            assigned = {}
            chosen = {}
            union = set()
            for j in centers:
                y = tuple(step * z for z in j)
                shifted = add({y}, D)
                if shifted.isdisjoint(union):
                    union |= shifted
                    chosen[y] = shifted
                witness = next(c for c, values in chosen.items() if shifted & values)
                assigned[y] = witness
            assert len(union) == len(chosen) * len(D)
            for c in chosen:
                members = {y for y, other in assigned.items() if c == other}
                assert members <= add({c}, D2)
            for example in segments:
                sample = {tuple(step * z for z in j) for j in example}
                touched = {assigned[x] for x in sample}
                bound = add(sample, D3)
                assert set().union(*(chosen[c] for c in touched)) <= bound
                assert len(touched) * len(D) <= len(bound)
                meets += len(touched)
            tests += 1
            cells += len(chosen)
    print("direction partitions, cells, cell visits", tests, cells, meets)


endpoint()
exponents()
grouped_directions()
