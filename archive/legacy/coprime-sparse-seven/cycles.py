"""Integer potentials and rational tail estimates for cycles.md."""

from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

moments = run_path(str(Path(__file__).with_name("rows.py")))["moments"]
rows = [frozenset(i for i in range(7) if m >> i & 1) for m in range(128)]
aps = [
    {frozenset((c + j * a) % 7 for j in range(3)) for c in range(7)}
    for a in (1, 2, 3)
]
progressions = set.union(*aps)


def cycle(marker, cap, bound):
    # A potential at V must dominate the potential at U plus
    # min(cap, |U|) - bound on every edge U -> V.
    scale = cap.denominator * bound.denominator
    score = [int(scale * (min(cap, len(U)) - bound)) for U in rows]
    edges = []
    for i, U in enumerate(rows):
        sums = {(x + y) % 7 for x in marker for y in U if x or y}
        edges.extend((i, j) for j, V in enumerate(rows) if V.isdisjoint(sums))
    potential = [0] * 128
    for step in range(128):
        old = potential.copy()
        for i, j in edges:
            potential[j] = max(potential[j], potential[i] + score[i])
        if old == potential:
            break
    assert all(potential[j] - potential[i] >= score[i] for i, j in edges)


def potentials():
    for B in rows:
        if len(B) == 4:
            cycle(B, Q(11, 3), Q(23, 11))
            cycle(B, Q(3), Q(23, 11))
        if len(B) == 3 and B not in progressions:
            cycle(B, Q(3), Q(15, 7))
    assert len(progressions) == 21
    for i in range(3):
        for j in range(i):
            for A in aps[i]:
                for B in aps[j]:
                    assert len({(x + y) % 7 for x in A for y in B}) == 7


def tail():
    F = moments()
    a, b, c = Q(1, 3), Q(1, 13), Q(1, 13)
    for k, target in [
        (6, ".0008"),
        (5, ".016"),
        (6, ".000001"),
        (5, ".003"),
        (4, ".125"),
        (5, ".002"),
        (4, ".022"),
        (3, ".00001"),
        (3, ".0000003"),
    ]:
        t = Q(target)
        p = {
            6: 2 - Q(2, 3) * (Q(7, 3) - a - b - 2 * c),
            5: 2 - Q(1, 2) * (Q(7, 3) - b - 2 * c),
            4: (Q(4, 3) + a / 3 + b + 2 * c) / (Q(11, 3) - Q(23, 11)),
            3: (Q(2, 3) + a + b + 2 * c) / (3 - Q(23, 11)),
        }[k]
        assert F(p) < t
        if k == 6:
            c = t
        elif k == 5:
            b = t
        else:
            a = t
        b = min(b, a)
        c = min(c, b)
    assert F((Q(2, 3) + 4 * a) / (3 - Q(15, 7))) < Q(".00003")
    e = Q(".00004")
    assert F(".95") < Q(1, 3) - e
    assert Q(1, 3) - Q(22, 117) - Q(".05") - 3 * e > Q(".094")
    assert F(".906") < Q(".061")
    assert F(Q(2, 3) + e + Q(".061")) < Q(".000001")
    assert F(Q(2, 3) + e + Q(".000001")) < Q(".00000000002")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    potentials()
    tail()
    print("All cycle and moment checks passed.")
