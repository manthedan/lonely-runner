"""Additional exact checks for the short-slope and pairing arguments."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import pairwise, product
from math import gcd, lcm, prod
from random import Random

rng = Random(77397177)


@cache
def divisors(x):
    return tuple(y for y in range(1, x + 1) if x % y == 0)


def extraction():
    """Toy thresholds, checking pre-discard frequencies and both raw and cut factors."""
    stats = Counter()
    for _ in range(90):
        dims = (rng.randrange(10, 20), rng.randrange(10, 20))
        # Include intentional overlap even at high powers of the same prime.
        fs = [
            [(rng.randrange(1, 7), rng.randrange(1, 6)) for _ in range(dim)]
            for dim in dims
        ]
        edges = {}
        freq = defaultdict(Counter)
        for i, j in product(range(dims[0]), range(dims[1])):
            if rng.randrange(6) == 0:
                continue
            b, c = (lcm(fs[0][i][k], fs[1][j][k]) * rng.randrange(1, 7) for k in (0, 1))
            pairs = tuple(product(divisors(b), divisors(c)))
            edges[i, j] = b, c, pairs
            for s, v in enumerate((i, j)):
                freq[s, v].update(pairs)
        scores = defaultdict(Counter)
        rights = defaultdict(set)
        # For this finite test the early and late thresholds are 5 and 2.
        # Growth cutoff 3 serves for both the good step and the blocked divisor.
        for count in freq.values():
            for threshold in (5, 2):
                assert (
                    threshold * sum(v >= threshold for v in count.values())
                    <= count.total()
                )
        for (i, j), (b, c, pairs) in edges.items():
            if min(freq[0, i][1, 1], freq[1, j][1, 1]) < 5:
                continue

            def best(side, vertex, threshold, pairs=pairs, freq=freq):
                return max(
                    (p for p in pairs if freq[side, vertex][p] >= threshold),
                    key=lambda p: (prod(p), p),
                )

            earlier, later = (
                tuple(best(s, v, threshold) for s, v in enumerate((i, j)))
                for threshold in (5, 2)
            )
            if any(prod(q) > 3 * prod(p) for p, q in zip(earlier, later)):
                continue
            left, raw = earlier
            short = tuple(y // gcd(x, y) for x, y in zip(left, raw))
            rights[j, raw].add(short)
            stats["accepted"] += 1
            stats["shortened"] += short != raw
            stats["common_prime_kept"] += any(
                gcd(x, y) > 1 for x, y in zip(left, short)
            )
            for k, h in enumerate((b, c)):
                r, rem = divmod(h, left[k] * short[k])
                assert rem == 0 and (h // left[k]) % r == (h // raw[k]) % r == 0
                for copy in ((0, i, left), (1, j, raw, short)):
                    scores[copy, k].update(d for d in divisors(r) if d > 3)
        for (_, raw), choices in rights.items():
            assert len(choices) <= prod(len(divisors(x)) for x in raw)
        for counter in scores.values():
            assert all(c < 2 for c in counter.values())
            stats["blocked_divisors"] += len(counter)
    assert min(stats.values()) > 0
    return stats


def walks():
    """Composite moduli, nonunit interior and endpoint data, independent losses."""
    stats = Counter()
    for _ in range(1200):
        x = rng.choice((48, 84, 108, 140, 180, 216, 420, 840, 1260))
        k = rng.randrange(2, 8)

        def coord():
            return rng.randrange(1, 25), rng.randrange(1, 15)

        start, end = coord(), coord()

        def one(start=start, end=end, k=k, x=x):
            w = [start] + [coord() for _ in range(k - 1)] + [end]
            p = q = joint = 1
            for (u, v), (a, b) in pairwise(w):
                d = rng.choice([d for d in (1, 1, 1, 2, 3, 4, 5, 6) if x % d == 0])
                joint = lcm(joint, d)
                m = x // d
                g = gcd(a * v, m)
                s = rng.choice((-3, -2, -1, 1, 2, 3)) * (g // gcd(g, u * b))
                r = s * u * b // g * pow(a * v // g, -1, m // g) % (m // g)
                r += rng.choice((-2, -1, 1, 2)) * (m // g)
                assert (s * u * b - r * a * v) % m == 0
                p *= s
                q *= r
            m = x // joint
            loss = gcd(m, prod(u * v for u, v in w[1:-1]))
            m //= loss
            assert (p * start[0] * end[1] - q * start[1] * end[0]) % m == 0
            stats["walks"] += 1
            stats["interior_loss"] += loss > 1
            return p, q, m

        samples = [one() for _ in range(7)]
        for (p, q, m), (r, s, n) in product(samples, repeat=2):
            if p * s == r * q:
                continue
            z = gcd(m, n)
            loss = gcd(z, start[0] * end[1])
            z //= loss
            assert (p * s - r * q) % z == 0
            assert abs(Fraction(p, q) - Fraction(r, s)) >= Fraction(z, abs(q * s))
            stats["separated"] += 1
            stats["nontrivial_modulus"] += z > 1
            stats["endpoint_loss"] += loss > 1
            stats["different_losses"] += m != n
    assert min(stats.values()) > 0
    return stats


def weighted_recovery():
    """Two projections, using a common thinned family but original load tables."""
    stats = Counter()
    for _ in range(100):
        # Keys are x,y,z,q,p,t,s,G. No arithmetic relation needed for these sums.
        rows = {}
        first, second = Counter(), Counter()
        groups = [defaultdict(list), defaultdict(list)]
        for x, y, z in product(range(3), range(9), range(10)):
            q, p = rng.sample((7, 11, 13, 17), 2)
            t, s = rng.randrange(1, 3), rng.randrange(1, 3)
            g = 1 + z % 2
            row = x, y, z, q, p, t, s, g
            w = rng.randrange(1, 21)
            first[x, y, t, s] += w
            second[x, z, q, p] += w
            rows[row] = w
            if rng.randrange(4) != 0:
                groups[0][x, z, q, p].append(row)
                groups[1][x, y, t, s, g].append(row)
        for case in (0, 1):
            parts = groups[case]
            buckets = Counter()
            left, right = Counter(), Counter()
            lower = min(sum(rows[e] for e in part) for part in parts.values())
            for part in parts.values():
                mass = sum(rows[e] for e in part)
                for a, b in product(part, repeat=2):
                    w = Fraction(rows[a] * rows[b], mass)
                    left[a] += w
                    right[b] += w
                    x, y, z, q, p, t, s, g = a
                    if case == 0:
                        key = x, g, y, b[1], t, s, b[5], b[6]
                    else:
                        if q == b[3] or p == b[4]:
                            continue
                        key = x, g, z, b[2], q, p, b[3], b[4]
                    buckets[key] += w
            assert all(
                left[e] == right[e] == rows[e] for part in parts.values() for e in part
            )
            stats["marginals"] += len(left)
            for (x, _, label, _, a, b, _, _), weight in buckets.items():
                load = (first if case == 0 else second)[x, label, a, b]
                # With the first row and a projected key, the second triple is fixed.
                assert lower * weight <= load * max(rows.values())
                stats["cofactor" if case == 0 else "prime"] += 1
    return stats


def boundary(n, h):
    """Threshold in units of 1/n, for h in the same units."""
    if h == 0:
        return 0
    m = n // h
    return max(n + (m + 1) * h, Fraction((2 * m + 3) * (n - h), m))


def endpoints():
    stats = Counter()
    for n in (11, 12, 21, 40, 60, 84):
        for h in range(n + 1):
            threshold = boundary(n, h)
            assert threshold <= 2 * n + h
            if 3 * h <= n:
                assert 3 * threshold <= 7 * n
            for f in range(h + 1):
                for a in range(max(h, f + 1), n + 1):
                    k = (n - f) // (a - f) + 1
                    assert k >= 2
                    ceiling = n - f + k * (2 * h - a - f)
                    assert (k - 1) * (a - f) <= n - f < k * (a - f)
                    if h > 0:
                        assert ceiling <= threshold
                        if a > h:
                            assert ceiling < threshold
                    else:
                        assert ceiling < 0
                    if k >= 3:
                        assert 2 * ceiling <= 5 * n
                    if a > h:
                        assert ceiling < 2 * n + h - 3 * f
                    stats["walk_grid"] += 1
        for mu in range(7 * n // 3 + 1, 3 * n + 1):
            for alpha in range((mu - n + 1) // 2, n + 1):
                limit = 2 * alpha + n - mu
                m = min(limit, n - alpha)
                assert 2 * m < min(2 * alpha - n - Fraction(limit, 2), mu - n - alpha)
                assert 2 * (alpha - m) > n
                assert all(boundary(n, h) < mu for h in range(2 * m + 1))
                for g, v in product(range(m + 1), repeat=2):
                    if g + v > limit:
                        beta = 2 * alpha - v - g
                        assert n < beta < mu - n
                        assert 3 * n - beta + max(0, 2 * beta - mu) < 2 * n
                        stats["pair_grid"] += 1
                    elif 0 < v <= g and 2 * g <= limit + v:
                        assert 3 * g <= 2 * limit
                        assert 7 * (alpha - g) >= 4 * mu - 5 * n
                        stats["prime_grid"] += 1
    return stats


if __name__ == "__main__":
    assert __debug__
    for test in (extraction, walks, weighted_recovery, endpoints):
        print(test.__name__, dict(sorted(test().items())))
