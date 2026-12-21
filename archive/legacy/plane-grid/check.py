"""Finite checks for a grid in a rational two-generator progression."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def strips():
    cases = selected = rank_two = 0
    for a, b in product(range(-6, 7), repeat=2):
        if gcd(a, b) != 1:
            continue
        for i_max, j_max in ((1, 3), (2, 2), (2, 5)):
            width = max(abs(a) * i_max, abs(b) * j_max)
            for d in range(1, 5):
                samples = [
                    (i, j, a * i + b * j)
                    for i in range(-d * i_max, d * i_max + 1)
                    for j in range(-d * j_max, d * j_max + 1)
                    if i and gcd(i, j, d) == 1 and a * i + b * j > 0
                ]
                for r, s in product(range(1, 6), repeat=2):
                    if gcd(r, s) != 1:
                        continue
                    t = r * d // gcd(s, d)
                    points = [
                        (i, j, s * z // (r * d)) for i, j, z in samples if z % t == 0
                    ]
                    assert len(points) == sum(
                        s * z % (r * d) == 0 for _, _, z in samples
                    )
                    for length in (3, 11, 43):
                        ps = [(i, j) for i, j, m in points if m <= length]
                        n = len(ps)
                        selected += n
                        cases += 1
                        if not ps:
                            continue
                        x, y = ps[0]
                        dets = [x * j - y * i for i, j in ps]
                        assert all(det % t == 0 for det in dets)
                        if any(dets):
                            rank_two += 1
                            assert (
                                n - 1
                            ) * width * s * t <= 8 * i_max * j_max * d * d * r * length
                            assert (n - 1) * width <= 8 * i_max * j_max * d * length
                        else:
                            assert n <= 2 * d * i_max
                        assert (
                            n * width
                            <= 2 * d * i_max * width + 16 * d * i_max * j_max * length
                        )
    return cases, selected, rank_two


def normalization():
    cases = 0
    for p, q, d, t in product(range(1, 15), range(1, 15), range(1, 9), range(1, 101)):
        if gcd(p, q) != 1 or p * t % (q * d):
            continue
        v = p * t // (q * d)
        assert t % q == 0 and d * v % p == 0
        step = p // gcd(p, d)
        assert v % step == 0 and v // step <= t
        cases += 1
    return cases


def stars():
    pair_count = masks = same_ray = high = reflected = 0
    large = 100003
    for a, b in [(1, 5), (5, 1), (2, 9), (7, 3), (4, 7)]:
        g = 6
        rows = {}
        for d in (1, 2, 3):
            for i, j in product(range(-d, d + 1), range(-2 * d, 2 * d + 1)):
                v = (g // d) * (a * i + b * j)
                if v > 0 and gcd(i, j, d) == 1:
                    rows.setdefault(v, (i, j, d))
        assert any(i == 0 for i, _, _ in rows.values())
        omega = lcm(*(v * d for v, (_, _, d) in rows.items()))
        starred = {
            v: (omega // d) * (large * i + (large + 1) * j)
            for v, (i, j, d) in rows.items()
        }
        assert len(set(map(abs, starred.values()))) == len(rows)
        competitors = set(rows).union([5, 13, 19])
        for v, w in starred.items():
            assert w and w % v == 0
            reflected += int(w < 0)
            smaller = [v // gcd(v, u) for u in competitors if u < v]

            def win(x, excluded=smaller):
                return all(x % k for k in excluded)

            for n in range(v):
                assert win(n) == win(-n) == win(n + w)
                assert win(n) or not win(6 * n)
                assert win(n) == win(gcd(n, abs(w)))
                masks += 1
        for v, u in combinations(rows, 2):
            i, j, d = rows[v]
            r, s, e = rows[u]
            w, z = starred[v], starred[u]
            pair_count += 1
            if i * s == j * r:
                same_ray += 1
                assert w * u == z * v
                assert v // gcd(v, u) == abs(w) // gcd(w, z)
            else:
                high += 1
                height = max(abs(w), abs(z)) // gcd(w, z)
                # Independent rows have no relation with coefficients this small.
                assert 4 * d * e * height >= large
    return pair_count, masks, same_ray, high, reflected


def bonferroni():
    groups = range(3)
    # A center has one owner, or none. Relaxing can put it in several groups.
    states = [
        (owner, mask)
        for mask in range(8)
        for owner in [-1, *groups]
        if owner == -1 or (mask >> owner) & 1
    ]
    total = 0
    for data in product(states, repeat=3):
        counts = [sum(owner == i for owner, _ in data) for i in groups]
        relaxed = [
            {c for c, (_, mask) in enumerate(data) if (mask >> i) & 1} for i in groups
        ]
        pairs = sum(
            any(c != d for c in relaxed[i] for d in relaxed[j])
            for i, j in combinations(groups, 2)
        )
        both = sum(
            1
            for i, j in product(groups, repeat=2)
            for c in relaxed[i]
            for d in relaxed[j]
            if c != d
        )
        assert int(any(counts)) >= sum(z > 0 for z in counts) - pairs
        assert 2 * pairs + sum(z * (z - 1) for z in counts) <= both
        assert sum(bool(t) for t in relaxed) - pairs >= sum(counts) - both // 2
        total += 1
    return total


def correction():
    total = 0
    for x, z in product(range(40), repeat=2):
        if x:
            new = 0
            if x + z >= 3:
                new = 3 * (x - 1) * (x - 2 + 2 * z) * min(1, Fraction(2, x + z - 2))
            assert new >= 6 * (x - 2 + min(z, 1))
        if z and x:
            assert 3 * x * (x - 1) * min(1, Fraction(2, x)) == 6 * (x - 1)
    for x, a, r, s in product(range(27), repeat=4):
        # All masses in units of 1/13.
        m = x + a
        if m + r + s > 26:
            continue

        def f(v, u):
            return (v + u) ** 3 - v**3 - 6 * 13 * max(0, v - 13) * u

        upper = (x + r) ** 3 + 3 * (x + r) ** 2 * (a + s)
        lower = (
            6 * 13 * r * max(m - 13, 0) - 3 * r * a * a + 6 * 13 * s * max(x - 13, 0)
        )
        allowance = s * (3 * (x + r) ** 2 - 6 * 13 * max(x - 13, 0))
        assert upper - lower == x**3 + 3 * x * x * a + f(m, r) + allowance
        assert f(a, s) + allowance <= f(m, r + s) - f(m, r)
        total += 1
    return total


if __name__ == "__main__":
    print("Strips, selected rows, rank-two samples", strips())
    print("Divided labels", normalization())
    print("Star pairs, masks, same ray, independent, reflected", stars())
    print("Group overlap cases", bonferroni())
    print("Score pairs, mass tuples", 40**2, correction())
