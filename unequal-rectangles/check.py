"""Exact arithmetic illustrations for the unequal-step estimates."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, lcm


def trace():
    """Expand the four coordinates by orthogonality, retaining the
    two displacement frequencies as formal variables. Compare with
    direct rectangle enumeration including repeated corners.
    """
    systems = terms = varied = 0
    for b, c in [(1, 1), (6, 1), (7, 2), (5, 4), (8, 6), (15, 5), (30, 18)]:
        g, period = gcd(b, c), lcm(b, c)
        B, C = b // g, c // g
        for limit in [14, 21]:
            raw = [
                (m, z)
                for m in range(1, limit + 1)
                for z in range(1, 12)
                if m * z <= limit * g
            ]
            weights = Counter()
            direct = Counter()
            for m, z in raw:
                g1 = gcd(z, g)
                assert (m * z % g == 0) == (m % (g // g1) == 0)
                if m * z % g:
                    continue
                w = (m // (g // g1)) * (z // g1)
                assert Fraction(w, B * C) == Fraction(m * z, period)
                weights[w] += 1
            # The independent row coordinates change j by C, the
            # column coordinates by B. Use the unscaled lift period.
            for x, y, z, t in product(weights, repeat=4):
                if any(
                    a * step * g % period
                    for a, step in [(x - y, C), (t - z, C), (x - z, B), (t - y, B)]
                ):
                    continue
                assert (x - y - z + t) * g % period == 0
                if x - y - z + t:
                    continue
                direct[
                    Fraction((x - z) * g, period), Fraction((t - y) * g, period)
                ] += weights[x] * weights[y] * weights[z] * weights[t]
            by_rectangles = Counter()
            for x in weights:
                for i in range(-limit // B, limit // B + 1):
                    y = x + B * i
                    for j in range(-limit // C, limit // C + 1):
                        z = x + C * j
                        t = y + C * j
                        if y in weights and z in weights and t in weights:
                            by_rectangles[-Fraction(j, B), Fraction(j, B)] += (
                                weights[x] * weights[y] * weights[z] * weights[t]
                            )
                            varied += i * j != 0
            assert direct == by_rectangles
            systems += 1
            terms += sum(direct.values())
    assert varied > 0
    print(
        "lift and trace:",
        systems,
        "systems,",
        terms,
        "terms,",
        varied,
        "nondegenerate rectangles",
    )


def scale_types():
    """Test ratio rounding and the mixed inequalities on oriented cycles.
    Verify divisibility of the minors within repeated tuples of types.
    """
    cycles = coincidences = minors = 0
    ranks = set()
    rank_three = 0
    for H, c, N, L, P in [
        (7, 1, 14, 2, 3),
        (11, 3, 22, 2, 5),
        (9, 4, 27, 3, 5),
        (17, 6, 34, 2, 9),
        (47, 3, 30000, 2, 25),
    ]:
        b = H
        assert gcd(b, c) == 1
        times = [N * H * H, N * H * H + 1]
        xs = list(range(0, 9 * L, L))
        scales = range(1, P + 1)
        if H == 47:
            # Include cycles with four scales congruent to 1 mod 3
            # and two upward and two downward increments.
            times = [N * H * H // 100 + 1]
            scales = range(7, 26, 6)
            xs = sorted(
                {
                    0,
                    *(i * L * c for i in scales),
                    *((i + j) * L * c for i, j in product(scales, repeat=2)),
                }
            )
        for t in times:
            val = {x: t + b * x for x in xs}
            for h in {gcd(y, c) for y in val.values()}:
                C = c // h
                bucket = [x for x in xs if gcd(val[x], c) == h]
                edge = defaultdict(list)
                for x, y in permutations(bucket, 2):
                    for p in scales:
                        if gcd(p, L * C) > 1 or (x - y) % (L * p):
                            continue
                        mod = pow(p, -1, C)

                        # Both real entries are stored in units c/H.
                        (r, r_star), (s, s_star) = [
                            (v // h * mod % C, -((-P * v) // (p * N * H * c)))
                            for v in (val[x], val[y])
                        ]
                        assert gcd(r, C) == gcd(s, C) == 1
                        assert 0 <= p * N * H * c * r_star - P * val[x] < p * N * H * c
                        assert 0 <= p * N * H * c * s_star - P * val[y] < p * N * H * c
                        edge[x, y].append(
                            (p, ((x - y) // (L * p), r, s, r_star, s_star))
                        )
                groups = defaultdict(list)
                for vertices in permutations(bucket, 4):
                    if vertices[0] != min(vertices) or vertices[1] > vertices[3]:
                        continue
                    choices = [edge[vertices[i - 1], vertices[i]] for i in range(4)]
                    for selected in product(*choices):
                        vector, types = zip(*selected)
                        assert sum(p * typ[0] for p, typ in selected) == 0
                        for i in range(4):
                            p, (_, _, s, _, S) = selected[i - 1]
                            q, (_, r, _, R, _) = selected[i]
                            assert (s * p - r * q) % C == 0
                            assert abs(S * p - R * q) < max(p, q)
                        groups[types].append(vector)
                        cycles += 1
                for points in groups.values():
                    if len(points) < 2:
                        continue
                    coincidences += 1
                    for a, d in combinations(points, 2):
                        for i, j in combinations(range(4), 2):
                            value = a[i] * d[j] - a[j] * d[i]
                            assert value % C == 0
                            ranks.add((C > 1, value != 0))
                            minors += 1
                    for a, d, f in combinations(points, 3):
                        for i, j, k in combinations(range(4), 3):
                            det = (
                                a[i] * (d[j] * f[k] - d[k] * f[j])
                                - a[j] * (d[i] * f[k] - d[k] * f[i])
                                + a[k] * (d[i] * f[j] - d[j] * f[i])
                            )
                            assert det % (C * C) == 0
                            rank_three += C > 1 and det != 0
                            minors += 1
    print(
        "rounded types:",
        cycles,
        "cycles,",
        coincidences,
        "repeated tuples,",
        minors,
        "minors",
    )
    assert cycles and coincidences and minors and (True, True) in ranks and rank_three
    print("nonzero cubic minors at nontrivial moduli:", rank_three)


def divisors():
    projections = boxes = 0
    for z, alpha, beta in product(range(1, 51), range(1, 11), range(1, 11)):
        if z * alpha % beta:
            continue
        w = z * alpha // beta
        for a in range(1, 13):
            if w % a:
                continue
            step = beta * a // gcd(alpha, beta * a)
            assert z % step == 0 and z // step <= w // a
            projections += 1
    for b, c in [(5, 1), (7, 2), (8, 3), (11, 6), (16, 4)]:
        for u, v in product(range(1, 17), repeat=2):
            M = gcd(b * u, c * v)
            for q in range(1, 2 * max(b, c) + 1):
                assert (M % q == 0) == (
                    u % (q // gcd(q, b)) == v % (q // gcd(q, c)) == 0
                )
                boxes += 1
    print("divisibility:", projections, "grid pullbacks,", boxes, "resonance tests")


if __name__ == "__main__":
    trace()
    scale_types()
    divisors()
