"""Finite arithmetic checks for simultaneous high counts."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def hits(a, b, I, J, M, t, T):
    pts = []
    for x, y in product(range(-I, I + 1), range(-J, J + 1)):
        z = (a * x + b * y) * t
        n = (2 * z + T) // (2 * T)
        if M * abs(z - T * n) <= T:
            pts.append((x, y, n))
    return pts


def normal(pts):
    if len(pts) < 2:
        return None
    x, y, n = pts[0]
    assert x or y or n
    for X, Y, N in pts:
        r, s, q = y * N - n * Y, n * X - x * N, y * X - x * Y
        g = gcd(r, s, q)
        if g:
            if q < 0:
                g = -g
            return r // g, s // g, q // g
    return None


def planes():
    ranks = Counter()
    spanning = primitive = checked = 0
    for (a, b), (I, J), M, T in product(
        ((1, 7), (5, 13), (8, 21), (19, 67), (-4, 15)),
        ((4, 3), (7, 2)),
        (7, 13, 19),
        range(13, 32),
    ):
        for t in range(T):
            pts = hits(a, b, I, J, M, t, T)
            p = normal(pts)
            if p is None:
                ranks[0 if len(pts) == 1 else 1] += 1
                continue
            r, s, q = p
            if any(r * x + s * y != q * n for x, y, n in pts):
                ranks[3] += 1
                assert (len(pts) - 3) * M <= 48 * I * J
                continue
            ranks[2] += 1
            # Plane section of [-1,1]^3 has area <= 4 sqrt(3).
            area = max(
                I * M * abs(T * r - a * q * t), J * M * abs(T * s - b * q * t), T * q
            )
            assert (len(pts) - 2) * area <= 14 * I * J * T
            assert gcd(r, s, q) == 1
            primitive += 1
            if not q:
                continue
            projected = [(a * x + b * y, n) for x, y, n in pts]
            spans = any(v * m != w * n for (v, n), (w, m) in combinations(projected, 2))
            assert spans == (b * r != a * s)
            if spans:
                spanning += 1
                assert a and b
                centers = Counter(
                    Fraction(n, a * x + b * y) for x, y, n in pts if y and a * x + b * y
                )
                assert max(centers.values(), default=0) <= 2 * J
                checked += sum(centers.values())
    print("Ranks", *(ranks[i] for i in range(4)), primitive, spanning, checked)


def basis():
    trials = points = 0
    for a, b, D in product(range(1, 14), range(-7, 8), range(1, 13)):
        c = D // gcd(a, D)
        d, f = min(
            (j, i) for j in range(1, D + 1) for i in range(c) if not (a * i + b * j) % D
        )
        assert 0 <= f < c <= D and 1 <= d <= D
        A, B = a * c // D, (a * f + b * d) // D
        trials += 1
        for x, y in product(range(-9, 10), range(-6, 7)):
            if (a * x + b * y) % D:
                continue
            assert y % d == 0
            Y = y // d
            assert (x - f * Y) % c == 0
            X = (x - f * Y) // c
            assert abs(Y) <= 6 and abs(X) <= 15
            assert A * X + B * Y == (a * x + b * y) // D
            points += 1
    print("Basis", trials, points)


def translates():
    cases = retained = 0
    for a, b, r, s in product(range(1, 6), range(1, 7), range(3), range(-1, 3)):
        det = a * s - b * r
        if not det:
            continue
        I, J, U = 4, 3, 10
        P = [
            (a * i + b * j, r * i + s * j)
            for i, j in product(range(-I, I + 1), range(-J, J + 1))
        ]
        for u, v in ((1, 0), (2, 3), (-1, 2), (3, -1), (6, 4)):
            S = Counter((x + k * u, y + k * v) for x, y in P for k in range(U + 1))
            cases += 1
            (x, y), mass = S.most_common(1)[0]
            assert mass * len(S) >= len(P) * (U + 1)
            if mass < 2:
                continue
            ks = [k for k in range(U + 1) if (x - k * u, y - k * v) in P]
            assert len(ks) == mass
            f, g = Fraction(u * s - b * v, det), Fraction(a * v - r * u, det)
            e = lcm(f.denominator, g.denominator)
            assert e * (mass - 1) <= U
            assert abs(f) * (mass - 1) <= 2 * I
            assert abs(g) * (mass - 1) <= 2 * J
            retained += 1
    print("Translates", cases, retained)


def branches():
    tests = summed = congruent = 0
    I, J, M = 41, 3, 40
    for b in (10007, 10009, 10013):
        intervals = []
        for q in (5, 7):
            slopes = set()
            for j in range(1, q):
                # a=1, theta=1/b, r=0, s=1 so Delta=-1.
                z = -(1 + b * j) * pow(j, -1, q) % q
                assert z not in slopes
                slopes.add(z)
                t, T = b * j + 1, q * b
                pts = hits(1, b, I, J, M, t, T)
                assert normal(pts) == (j, 1 + b * j, q)
                assert all(q * n == j * x + (1 + b * j) * y for x, y, n in pts)
                assert all((x - z * y) % q == 0 for x, y, n in pts)
                assert len(pts) == sum(
                    (x - z * y) % q == 0
                    for x, y in product(range(-I, I + 1), range(-J, J + 1))
                )
                tests += 1
                congruent += len(pts)
                center = Fraction(t, T)
                delta = Fraction(1, 100 * T * J)
                intervals.append((center - delta, center + delta))
        for (l1, r1), (l2, r2) in combinations(intervals, 2):
            assert r1 < l2 or r2 < l1
            summed += 1
    print("Branches", tests, congruent, summed)


def residue():
    rows = tests = 0
    for q, N, k in product((2, 3, 5, 7, 11, 13, 17), range(3, 28), range(2, 9)):
        total = Counter()
        rhs = 0
        for y in range(-6, 7):
            if y % q == 0:
                continue
            xs = [x for x in range(-N, N + 1) if (x + y * y) % k < k // 2]
            ys = Counter(x * pow(y, -1, q) % q for x in xs)
            total.update(ys)
            moment = q * sum(c * c for c in ys.values()) - len(xs) ** 2
            dual = sum(q * int((x - z) % q == 0) - 1 for x, z in product(xs, repeat=2))
            assert dual == moment
            rhs += moment
            rows += 1
        assert (
            q * sum(c * c for c in total.values()) - sum(total.values()) ** 2
            <= 12 * rhs
        )
        tests += 1
    print("Residues", tests, rows)


if __name__ == "__main__":
    assert __debug__
    planes()
    basis()
    translates()
    branches()
    residue()
