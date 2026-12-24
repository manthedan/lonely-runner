"""Exact replay for the common grid, paths and finite orbit tests."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

try:
    import oracle
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    import oracle


def check(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def residue(r, m):
    return min(r % m, -r % m)


def grid():
    for p in (8, 16, 32, 64):
        b = 2 * p
        m = b * b
        for t in (1, 2, 4, 8, 16, 32, 64, 128):
            mass = sum(i % p != 0 for i in range(1, (m * t) // (2 * b + 4) + 1))
            loss = t * (p - 1) - mass
            check(
                loss == (b * t + b + 1) // (b + 2) - (2 * t + b + 1) // (b + 2), "mass"
            )
            if t >= 8:
                check(8 * p * (t * (p - 1) + 1) > m * t and 2 * loss > t, "rectangle")
        bad = {
            r
            for r in range(1, m // 2, 2)
            if all(residue(h * r, m) > 4 * (p - 1) for h in range(1, p))
        }
        expected = {
            residue((4 * p - d) * pow(a, -1, m), m) for a, d in ((1, 1), (1, 3), (3, 3))
        }
        check(bad == expected, "Farey exceptions")
        for a in range(1, b + 2):
            for z in (0, a // 2, a):
                # Four selected deep speeds or just a pair at t=4.
                for c, n in ((2, 0), (1, 3), (0, 4), (1, 2)):
                    lo = 16 * z + 4 * c * (a - 4 - z) + n * (2 * a - 3 * z)
                    hi = 8 * a - 24 - 4 * c
                    check(
                        lo > hi or (c == 2 and z == 0 and lo == hi), "collision budget"
                    )
    print("Grid masses, Farey exceptions and collision budget passed")


def logs(b):
    q = 8 * b
    values = {}
    x = 1
    for i in range(2 * b):
        values[residue(x, q)] = i
        x = 3 * x % q
    check(len(values) == 2 * b, "generator")
    return values


def paths():
    for j in range(4, 15):
        b = 1 << j
        g = logs(b)
        e = g[5] - g[7]
        if b in (16, 64, 128):
            m = residue(e, 2 * b)
            check(m == {16: 3, 64: 35, 128: 93}[b], "small displacement")
            for o in range(1, b // 2):
                check(o <= b - m or o + b - m > b // 2 + 4, "overlap")
        if b in (32, 64, 128):
            k = b // 32
            check(residue(b - k * e, 2 * b) == 3 * k, "short path")
            check((4 if b == 32 else 2) * 3 * k + 4 * k + 8 * (k - 1) <= b // 2, "cost")
        elif 256 <= b < 16384:
            check(
                min(4 * residue(b - k * e, 2 * b) + 12 * k for k in range(1, 49))
                <= b // 2,
                "path",
            )
        elif b == 16384:
            check(
                min(residue(s * e, 2 * b) for s in range(1, 17)) == 1211,
                "large separation",
            )
            check(
                Fraction(4, 17) + Fraction(192, 1211) + Fraction(96, b)
                < Fraction(1, 2),
                "large cost",
            )
    print("Translation certificates passed")


def masks(b, h):
    if h == 0:
        yield set()
    else:
        yield set(range(h))
        for j in range(1, h):
            for a in range(1, b - h):
                yield set(range(j)) | set(range(j + a, h + a))


def tiles(b, holes, d):
    if len(holes) > 2 * d:
        return
    if not holes:
        if d == 0:
            yield ()
        elif d == 1:
            for i in range(2 * b):
                yield (i,)
        else:
            raise ValueError(d)
        return
    z = min(holes)
    for i in (z, (z - 1) % (2 * b)):
        for tail in tiles(b, holes - {i, (i + 1) % (2 * b)}, d - 1):
            yield tuple(sorted((i,) + tail))


def choices(b, H):
    A = sorted(set(range(b)) - H)

    def rec(k, S, p):
        if p > 2:
            return
        if k == len(A):
            if p + int((S[-1] + 1) % (2 * b) in S) <= 2:
                yield S
            return
        for s in (A[k], A[k] + b):
            yield from rec(k + 1, S + [s], p + int(s - 1 in S))

    yield from rec(0, [], sum((z - 1) % b not in H for z in H))


def small():
    b = 16
    size = 32
    g = logs(b)
    X = [g[i] for i in range(1, 14, 2)]
    check(
        [
            sum(h * 36 < 64 * t * l for h in range(1, 20, 2))
            for l in (2, 4)
            for t in (1, 2)
        ]
        == [2, 4, 4, 7],
        "small odds",
    )

    def counts(v, limit):
        c = [0] * size
        for i in v:
            for x in X[:limit]:
                c[(i + x) % size] += 1
        return c

    def passes(s, t, u):
        for l in (2, 4):
            a = counts(s, l)
            c = counts(t, 2 * l)
            d = counts(u, l // 2)
            if any(a[i] * 2 + c[i] + 4 * d[i] < l for i in range(size)):
                return False
        return True

    tot = 0
    for h in range(9):
        for H in masks(b, h):
            S = list(choices(b, H))
            for d in (h, h + 1):
                if d > 8:
                    continue
                for t in sorted(set(tiles(b, H | {i + b for i in H}, d))):
                    for s in S:
                        if d > h:
                            cases = [(s, [])]
                        else:
                            cases = [
                                (s + [i], []) for i in range(size) if i % b not in H
                            ] + [(s, [i, i + b]) for i in range(b)]
                        for v, u in cases:
                            tot += 1
                            check(not passes(v, t, u), (v, t, u))
    check(tot == 24668, "branch count")
    print(tot, "B=16 projections excluded (including relaxed cases)")


def orbits(e):
    s = [i for i in (0, 1, 3, 5, 7, 8, 10, 12, 14) if i != 8 or not e]

    def mask(q, i, L):
        return sum(1 << ((i + h) % q) for h in L)

    def pair(i):
        return mask(32, i, (0, 1, 11)), mask(64, i, (0, 1, 11, 46, 2, 39))

    pairs = [[pair(i + 16 * z) for z in range(4)] for i in s]
    if e:
        pairs.append(
            [
                (mask(32, 9, (0, 1, 16, 17)), mask(64, i, (0, 1, 11, 32, 33, 43)))
                for i in (9, 25)
            ]
        )
    for item in product(*pairs):
        p = q = 0
        for x, y in item:
            p |= x
            q |= y
        u = ~p
        v = ~q
        yield (
            (u | u >> 8 | u >> 16 | u >> 24) & 255,
            (v | v >> 16 | v >> 32 | v >> 48) & 65535,
        )


def endpoint():
    for q, L in ((128, (0, 1, 11)), (256, (0, 1, 11, 46, 2, 39))):
        g = logs(q // 8)
        for n in (20, 21):
            check(tuple(g[i] for i in range(1, q // n + 1, 2)) == L, "hit logs")
    for e in (0, 1):
        needs = set(orbits(e))
        check(len(needs) == (967, 600)[e], "mask pairs")
        check(min(x.bit_count() for x, y in needs) == 5 + e, "valuation two")
        D = {(0, 0)}
        for n in range(1, 8):
            D = {
                (a | (1 << (j % 8)), b | (1 << j) | (1 << ((j + 1) % 16)))
                for a, b in D
                for j in range(16)
            }
            if n < 5 + e:
                continue
            best = 8
            for x, y in needs:
                if x.bit_count() > n:
                    continue
                for a, b in D:
                    if x & ~a:
                        continue
                    z = y & ~b
                    best = min(best, ((z | z >> 8) & 255).bit_count())
                    if best == 0:
                        break
                if best == 0:
                    break
            check(best == 7 - n, (e, n, best))
        s = [i for i in (0, 1, 3, 5, 7, 8, 10, 12, 14) if i != 8 or not e]
        outsiders = [pow(3, -i, 64) for i in s] + [2 * pow(3, -9, 32)] * e
        clear = oracle.exact_p_N(outsiders + [16 * (2 * i + 1) for i in range(11)], 20)
        check(clear > 0, "orbit representative")
        unique = 0
        for v in outsiders:
            if v % 2:
                a = 3 * pow(v, -1, 64)
                unique += int(sum(residue(a * u, 64) <= 3 for u in outsiders) == 1)
        check(unique == 7, "unique threes")
    print(
        "Both four-shell boundaries, unique threes and representative measures passed"
    )


if __name__ == "__main__":
    grid()
    paths()
    small()
    endpoint()
