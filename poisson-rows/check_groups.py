"""Exact orbit calculations for the conditional Poisson argument."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import gcd, prod


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def project(a, q):
    # Return H times the average over the subgroup of order q.
    h = len(a)
    assert h % q == 0
    step = h // q
    block = [step * sum(a[j::step]) for j in range(step)]
    return block * q


def count_at(s, t, v, n):
    # t is a cell index. The time is (2t+1)/(2s), and no boundary occurs.
    num = v * (2 * t + 1)
    nearest = (num + s) // (2 * s)
    error = num - 2 * s * nearest
    assert abs(error) * n != 2 * s
    return nearest, error


def trial(primes, seed, n, s0, counts):
    powers = dict(primes)
    h = prod(powers.values())
    s = n * s0
    assert s % h == 0
    speeds = [v for v in range(1, s0 + 1) if s0 % v == 0 and v % h]
    speeds = [v for v in speeds if (seed + v) % 5][:n]
    owners = {}
    for v in speeds:
        for d in range(1, v + 1):
            if v % d == 0:
                owners.setdefault(d, []).append(v)
    accept = {d: vs[(d * seed + d // 3 + seed) % len(vs)] for d, vs in owners.items()}
    assert any(v != min(owners[d]) for d, v in accept.items())
    active = {p: {v for v in speeds if v % q} for p, q in primes}
    group = {p: [] for p, _ in primes}
    for v in speeds:
        group[next(p for p in reversed(powers) if v in active[p])].append(v)
    inactive = {}
    for p, q in primes:
        inactive[p] = {}
        for v in speeds:
            if v in active[p]:
                continue
            power = p
            while v // q % power == 0:
                power *= p
            assert v % power == 0
            inactive[p][v] = power

    totals = Counter()
    nonmonotone = 0
    for v in speeds:
        for d in range(1, v + 1):
            if v % d or accept[d] != v:
                continue
            for e in range(d * 2, v + 1, d):
                if v % e == 0 and accept[e] != v:
                    nonmonotone += 1

    counts["failures of mask monotonicity"] += nonmonotone
    for start in range(s // h):
        hits = {v: [] for v in speeds}
        bad = {p: [0] * h for p in powers}
        for j in range(h):
            t = start + j * (s // h)
            for v in speeds:
                r, err = count_at(s, t, v, n)
                inside = abs(err) * n < 2 * s
                d = v // gcd(r, v)
                # Use error windows [0,1], [-1,0] or [-1,1] by mark.
                sign = (d + seed) % 3 - 1
                hits[v].append(int(inside and accept[d] == v and sign * err >= 0))
                if not inside:
                    continue
                for p in powers:
                    if v in inactive[p] and r % inactive[p][v] == 0:
                        bad[p][j] += 1

        def aggregate(rows, hits=hits):
            return [sum(hits[v][j] for v in rows) for j in range(h)]

        x = aggregate(speeds)
        m = [0] * h
        split_variance = 0
        used = h
        for p, q in primes:
            yi = aggregate(active[p].difference(group[p]))
            xi = aggregate(group[p])
            qi = project(xi, used)
            used //= q
            ui = project(xi, used)
            mi = [u - z for u, z in zip(ui, qi, strict=True)]
            assert sum(mi) == 0 and dot(mi, m) == 0 and dot(mi, mi) == h * dot(mi, xi)
            split_variance += dot(mi, mi)
            m = [a + b for a, b in zip(m, mi, strict=True)]
            off = dot(mi, x) - dot(mi, xi)
            assert off >= -dot(qi, yi) - dot(ui, bad[p]) - dot(qi, bad[p])
            totals[p, "mass"] += sum(xi)
            totals[p, "square"] += dot(qi, qi)
            totals[p, "active"] += dot(qi, yi)
            totals[p, "old bad"] += dot(qi, bad[p])
            totals[p, "new bad"] += dot(ui, bad[p])
            counts["prime steps"] += 1
        assert used == 1 and dot(m, m) == split_variance
        counts["time cells"] += h
        counts["fibers"] += 1

    for p, q in primes:
        b = len(group[p])
        m = Fraction(totals[p, "mass"], s)
        assert (
            Fraction(totals[p, "square"], h * h * s)
            <= Fraction(4 * b * b, n * n) + m / p
        )
        assert Fraction(totals[p, "active"], h * s) <= (
            Fraction(4 * b * (len(active[p]) - b), n * n) + m / p
        )
        margin = (Fraction(4 * b, n * n) + Fraction(2, n)) * sum(
            Fraction(1, u) for u in inactive[p].values()
        )
        for which in ["old bad", "new bad"]:
            assert Fraction(totals[p, which], h * s) <= margin
        counts["projection bounds"] += 4
        counts["nonzero inactive terms"] += int(totals[p, "new bad"] > 0)


def main():
    counts = Counter()
    for seed, s0, n, powers in [
        (2, 420, 19, ((2, 4), (3, 3), (5, 5))),
        (3, 840, 23, ((2, 2), (3, 3), (7, 7))),
        (5, 1260, 29, ((2, 4), (3, 9), (5, 5))),
    ]:
        for primes in permutations(powers):
            trial(primes, seed, n, s0, counts)
    for label, value in sorted(counts.items()):
        assert value
        print(label, value)


if __name__ == "__main__":
    main()
