"""Finite lift and shift comparisons, standard library only."""

from collections import Counter
from itertools import combinations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions required")


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def vp(a, p):
    if not a:
        return 10**6
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    return v


def primitive_relation(B):
    a, b, c = B
    D = det(b, c), det(c, a), det(a, b)
    g = gcd(*D)
    return tuple(x // g for x in D)


def dual_reps(B, p):
    # Choose a minor with least absolute p-adic valuation.
    x, y = min(combinations(B, 2), key=lambda xy: vp(det(*xy), p))
    d = det(x, y)
    h = p ** vp(d, p)
    a = pow(d // h, -1, p)
    for t, w in product(range(p), repeat=2):
        z = ((t * y[1] - w * x[1]) * a, (w * x[0] - t * y[0]) * a)
        assert all(dot(z, v) % h == 0 for v in B)
        yield z, h


def verify_lifts(p):
    cnt = deg = 0
    for ex, ey, er in product(range(3), repeat=3):
        H = p ** max(ex, ey) + 1
        B = ((p**ex, 0), (1, p**ey), (H * p**er, p ** (ey + er)))
        ell = primitive_relation(B)
        deg += int(min(vp(det(x, y), p) for x, y in combinations(B, 2)) > 0)
        residues = Counter()
        for num, den in dual_reps(B, p):
            v = [dot(num, z) // den for z in B]
            for w in product(range(p), repeat=2):
                residues[
                    tuple((p + 1) * (u - dot(w, z)) % p for z, u in zip(B, v))
                ] += 1
        for n in product(range(p), repeat=3):
            assert residues[n] == p * p * int(dot(n, ell) % p == 0)
            cnt += 1
    return cnt, deg


def verify_selector(p):
    checked = [0, 0]
    dirs = [(1, 1), (0, 1), (p, p + 1)]
    for x, y, z, r, s in product(range(3), repeat=5):
        B = tuple((p**a * i, p**a * j) for a, (i, j) in zip((x, y, z), dirs))
        R = ((p**r, p**r), (p**s, -(p**s)))
        for rank in (1, 2):
            rows = R[:rank]
            if not any(
                vp(det(a, b), p) < min(vp(det(*t), p) for t in combinations(B, 2))
                for a, b in combinations(B + rows, 2)
            ):
                continue
            allowed = set()
            for num, den in dual_reps(B + rows, p):
                if any((dot(num, a) // den) % p for a in B):
                    continue
                form = tuple((dot(num, a) // den) % p for a in rows)
                if any(form):
                    allowed.add(form)
            expected = set(product(range(p), repeat=rank)) - {(0,) * rank}
            if rank == 2:
                D = det(*R)
                e = vp(D, p)
                h = p**e
                for a in B:
                    u, v = det(a, R[1]), det(R[0], a)
                    factor = p ** max(0, e - min(vp(u, p), vp(v, p)))
                    assert u * factor % h == v * factor % h == 0
                    residue = (u * factor // h, v * factor // h)
                    expected = {f for f in expected if dot(f, residue) % p == 0}
            assert allowed and allowed == expected
            checked[rank - 1] += 1
    return checked


def verify_shift(p):
    # The sum lattice uses coordinates (x, y, p z). Project modulo the
    # common primitive point, which is horizontal modulo p in this basis.
    count = 0
    for x, y in product(range(p), repeat=2):
        if x == y == 0:
            continue
        cov = (-y, x)
        proj = (x, y, 0)
        for a, b in combinations(range(p), 2):
            U = [(a * cov[0], a * cov[1], -1), (b * cov[0], b * cov[1], -1)]
            assert all(dot(q, proj) % p == 0 for q in U)
            # The planes are different modulo the point. Compute all
            # common vectors instead of detecting rank by written minors.
            common = {
                (u, v, (u * U[0][0] + v * U[0][1]) % p)
                for u, v in product(range(p), repeat=2)
                if ((a - b) * dot(cov, (u, v))) % p == 0
            }
            assert common == {(j * x % p, j * y % p, 0) for j in range(p)}
            count += 1
    return count


if __name__ == "__main__":
    for p in (2, 3, 5, 7, 11):
        print(
            p,
            "levels and degenerate families",
            verify_lifts(p),
            "rank-one/two selectors",
            verify_selector(p),
            "projected shift pairs",
            verify_shift(p),
        )
