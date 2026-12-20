"""Small exact checks for the projection and centering arguments."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd


@cache
def divisors(d):
    return tuple(i for i in range(1, d + 1) if d % i == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


@cache
def ram(d, z):
    result = sum(s * mobius(d // s) for s in divisors(d) if z % s == 0)
    assert abs(result) <= gcd(d, z)
    return result


def difference(X, Y):
    return Counter((x - u, y - v) for (x, y), (u, v) in product(X, Y))


def main_projection():
    nforms = nsaved = nmatched = nrepeat = nhigh = nres = 0
    for idx in range(5):
        W = {
            (v, (v * (idx + 1)) // 7 + offset)
            for v in range(1, 8)
            for offset in (0, 1)
            if (v + idx + offset) % 4
        }
        twice = {(x + u, y + v) for (x, y), (u, v) in product(W, repeat=2)}
        diffs = [difference(T, U) for T, U in [(W, W), (twice, twice), (twice, W)]]
        cutoff = 1 + idx % 3
        assert all(diffs[2][z] >= len(W) for z in W)
        for m in range(1, 13):
            for p in [2, 3, 5]:
                if m % (p * p) == 0:
                    continue
                t = p * (p if m % p == 0 else 1)
                for b in range(t):
                    split = [
                        {(x, y): w for (x, y), w in Z.items() if (y + b * x) % t == 0}
                        for Z in diffs
                    ]
                    high_sum = [0, 0]
                    for j in range(m):
                        nforms += 1
                        if p == 2 and t == 4:
                            nrepeat += 1
                        values = []
                        for Z in split:
                            hist = Counter()
                            for (x, y), w in Z.items():
                                hist[(y + j * x) % m] += w
                            values.append(
                                {
                                    d: sum(w * ram(d, z % d) for z, w in hist.items())
                                    for d in divisors(m)
                                }
                            )
                            assert sum(values[-1].values()) == m * hist[0]
                        first, second, cross = (
                            sum(val for d, val in table.items() if d > cutoff)
                            for table in values
                        )
                        assert (
                            min(first, second) >= 0 and cross * cross <= first * second
                        )
                        high_sum[0] += first
                        high_sum[1] += second
                        nhigh += int(cross != 0)
                        coeff = sum(values[-1].values())
                        hits = sum(
                            (y + b * x) % t == 0 and (y + j * x) % m == 0 for x, y in W
                        )
                        assert coeff >= m * hits * len(W)
                        nmatched += int(hits > 0)
                        low = coeff - cross
                        if low > 0:
                            nsaved += 1
                            candidates = []
                            for d in divisors(m):
                                if d > cutoff:
                                    continue
                                for s in divisors(d):
                                    val = sum(
                                        w
                                        for (x, y), w in split[2].items()
                                        if (y + j * x) % s == 0
                                    )
                                    candidates.append((s * val, s))
                            value, s = max(candidates)
                            assert value * len(candidates) >= low
                            assert s % t != 0
                            distinct = sum((y + j * x) % s == 0 for x, y in split[2])
                            assert s * len(W) * distinct >= value
                            nres += int(s > 1 and t == p * p)

                    # Compare the sum over settings with the exact Ramanujan formula before dropping the extra residue.
                    for i in range(2):
                        rhs = sum(
                            m * w * ram(d, y % d)
                            for d in divisors(m)
                            if d > cutoff
                            for (x, y), w in split[i].items()
                            if x % d == 0
                        )
                        assert high_sum[i] == rhs
                        assert rhs <= sum(
                            m * w * gcd(d, y)
                            for d in divisors(m)
                            if d > cutoff
                            for (x, y), w in diffs[i].items()
                            if x % d == 0
                        )
    assert min(nforms, nsaved, nmatched, nrepeat, nhigh, nres) > 0
    print("projection", nforms, nsaved, nmatched, nrepeat, nhigh, nres)


def main_directions():
    nentries = nfirst = nsecond = ninter = 0
    for s in range(1, 40):
        for p in (2, 3, 5, 7):
            if s % (p * p) == 0:
                continue
            for c in range(1, 16):
                if c % p == 0:
                    continue
                g = gcd(c, s)
                q = s // g
                for x, y in product(range(-3, 4), range(-3, 4)):
                    if gcd(x, y) != 1:
                        continue
                    lifts = [j for j in range(s) if c * (y + j * x) % s == 0]
                    if not lifts:
                        continue
                    assert len(lifts) == g and len({j % q for j in lifts}) == 1
                    assert gcd(x, q) == 1 and (y + lifts[0] * x) % q == 0
                    for t in (p, p * p):
                        if s % t == 0:
                            continue
                        assert q % t != 0
                        if x % p == 0:
                            assert all(c * (y + b * x) % t != 0 for b in range(t))
                            continue
                        b = -y * pow(x, -1, t) % t
                        assert c * (y + b * x) % t == 0
                        nentries += 1
                        nfirst += int(t == p)
                        nsecond += int(q % p == 0)
                        ninter += int(q % p != 0 and t == p * p)
    assert nentries == nfirst + nsecond + ninter and min(nfirst, nsecond, ninter) > 0
    print("predictions", nentries, nfirst, nsecond, ninter)


def main_centering():
    npoints = ncompatible = nlines = nrecovered = 0
    for D in range(2, 9):
        b = D * 10**6 - 1
        e = (b + 1) // D
        T = 3 * D
        bounds = range(-T, T + 1)
        for t in range(D):
            c = t * e + 1
            coords = {}
            for i, j in product(bounds, repeat=2):
                value = c + i * e + j * (e + 1)
                X = t + i + (D + 1) * j + D
                Y = t + i + j
                assert D * value == X + b * Y
                assert (X + b * Y) % D == 0
                npoints += 1
                if X % D or Y % D:
                    continue
                coords[i, j] = (X // D, Y // D)
                assert max(abs(X // D), abs(Y // D)) <= 3 * T
                ncompatible += 1
            for axis in (0, 1):
                step = e + axis
                for i in bounds:
                    line = [
                        (key[axis], x, y)
                        for key, (x, y) in coords.items()
                        if key[1 - axis] == i
                    ]
                    assert len(line) >= 6
                    nlines += 1
                    n0, x0, y0 = line[0]
                    row = [(n - n0, x - x0, y - y0) for n, x, y in line[1:]]
                    for n, x, y in row:
                        assert n * step == x + b * y
                    for (n, x, y), (m, z, w) in combinations(row, 2):
                        assert m * x == n * z and m * y == n * w
                    n, x, y = min(row)
                    assert n == D and x == 1 + axis * D and y == 1
                    nrecovered += len(row)
    print("centering", npoints, ncompatible, nlines, nrecovered)


if __name__ == "__main__":
    main_projection()
    main_directions()
    main_centering()
