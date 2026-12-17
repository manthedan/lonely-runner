"""An exact averaging step at seven, for three nested symmetric columns."""
from fractions import Fraction as Q
from itertools import product


def profiles():
    for n in product(range(4), repeat=4):
        if min(n[1:], n[2:] + n[1:2], n[3:] + n[1:3]) == n[1:]:
            yield n


def fold(i):
    return min(i % 7, (-i) % 7)


def problem(n):
    signs = [1 if row < n[i] else -1 for row in range(3) for i in range(4)]
    Z = [
        [
            (1 if i == 0 else 2) * (12 if signs[4 * r + i] > 0 else 1) * (r == j)
            for r in range(3) for i in range(4)
        ]
        for j in range(3)
    ]
    edges = sorted({
        (fold(a), fold(b), fold(-a-b)) for a in range(7) for b in range(7) if a or b
    })
    constraints = []
    for edge in edges:
        row = [int(i == j) for j in edge for i in range(4)]
        constraints.append((row, 1))
    for j in range(8):
        row = [0] * 12
        row[j], row[j+4] = -1, 1
        constraints.append((row, 0))
    constraints.append(([-5 * x for x in Z[1]], -56))
    return signs, Z, constraints


def check(n, a, weights):
    signs, Z, constraints = problem(n)
    assert 1 <= a <= 11 and all(0 <= w for w in weights.values())
    objective = [12 * (x + y + a*z) for x, y, z in zip(*Z)]
    bound = -7 * (2 + a)
    for j, w in weights.items():
        assert 0 <= j < len(constraints)
        row, b = constraints[j]
        objective = [x - w*y for x, y in zip(objective, row)]
        bound += w * b
    bound += sum(max(0, x * s) for x, s in zip(objective, signs))
    assert bound <= 13 * 7 * 11, (n, bound)


def verify():
    from pathlib import Path
    source = Path(__file__).with_name("rank.dat")
    cases = set(profiles())
    for line in source.read_text(encoding="ascii").splitlines():
        p, a, *pairs = line.split()
        n = tuple(map(int, p))
        cases.remove(n)
        w = {int(t): Q(r) for t, r in (pair.split(":") for pair in pairs)}
        check(n, Q(a), w)
    assert not cases
    print(len(list(profiles())), "nested symmetric rank checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
