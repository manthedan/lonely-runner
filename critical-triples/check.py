"""Exact small arithmetic checks for the two ranges of critical triples."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, permutations, product
from math import gcd, lcm


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    return -sum(mobius(d) for d in divisors(n) if d < n) if n > 1 else 1


@cache
def sieve(a, b, T):
    return sum(mobius(a // d) for d in divisors(a) if d < b * T)


def cuts():
    labels = tuple(range(1, 51)) + (
        60,
        70,
        72,
        90,
        98,
        108,
        120,
        144,
        168,
        192,
        216,
        240,
    )
    freq = Counter(d for x in labels for d in divisors(x))
    assert max(freq) == 240
    counts = Counter()
    for T, S in product((2, 3, 5), (2, 4, 7)):

        @cache
        def approx(x, b, T=T, S=S):
            return sum(sieve(a, b, T) for a in divisors(x) if freq[a] >= S) ** 2

        for i, j, k in combinations(labels, 3):
            b = gcd(i, j, k)
            g = (gcd(j, k), gcd(i, k), gcd(i, j))
            prior = 1
            assigned = 0
            for q in g:
                if q >= b * T and freq[q] >= S:
                    assigned += prior
                prior *= approx(q, b)
            if min(freq[q] for q in g) >= S:
                assert assigned == int(max(g) >= b * T)
                counts["exact"] += 1
            else:
                assert assigned >= 0
                counts["rare"] += 1
                counts["changes"] += assigned != int(max(g) >= b * T)
    assert counts["changes"] > 0
    print(
        "sieve assignments, rare triples, changed",
        counts["exact"],
        counts["rare"],
        counts["changes"],
    )


def periods():
    labels = tuple(v for v in range(5, 131) if v % 5 or v > 96)

    @cache
    def winner(v, d):
        return all(u % (v // d) for u in labels if u < v)

    mask = shift = gains = 0
    for v, M in product(labels, (1, 2, 4, 6, 12, 30, 72, 144, 400)):
        m = gcd(v, M)
        for n in range(v):
            actual = winner(v, gcd(n, v))
            relaxed = winner(v, gcd(n, m))
            assert actual <= relaxed
            mask += 1
            gains += relaxed - actual
            for q in divisors(v):
                q0 = q // gcd(q, M)
                assert v % q0 == 0 and (v // q0) % m == 0
                assert gcd(n, m) == gcd(n + v // q0, m)
                shift += 1
    assert gains
    print("mask tests, gains, periods", mask, gains, shift)
    modes = hits = 0
    for v in combinations(range(2, 17), 3):
        for M in (6, 10, 12, 30):
            m = tuple(gcd(x, M) for x in v)
            V = tuple(x // d for x, d in zip(v, m))
            for k in product(range(-3, 4), repeat=3):
                if not any(k):
                    continue
                modes += 1
                if sum(x * y for x, y in zip(k, V)):
                    continue
                c = tuple(x * (M // d) for x, d in zip(k, m))
                assert any(c) and sum(x * y for x, y in zip(c, v)) == 0
                assert max(map(abs, c)) <= 3 * M
                hits += 1
    print("Fourier frequencies, relations", modes, hits)


def cross(a, b):
    return tuple(
        a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]
        for i in range(3)
    )


def normal(v, n):
    p = cross(v, n)
    d = gcd(*p)
    d = d if p[0] > 0 else -d
    return tuple(x // d for x in p), d


def records():
    intervals = triples = short = multi = 0
    for N in (9, 12, 17):
        V = tuple(range(2, 26)) + (31, 35, 42, 57)
        L = lcm(*V) * N
        end = defaultdict(list)
        end[0] = []
        end[L] = []
        for x in V:
            R = L // (N * x)
            for n in range(x + 1):
                m = L * n // x
                end[max(0, m - R)].append((1, x, n))
                end[min(L, m + R)].append((-1, x, n))
        active = {}
        rec = Counter()
        times = sorted(end)
        for l, r in pairwise(times):
            for sign, x, n in end[l]:
                if sign > 0:
                    assert x not in active
                    active[x] = n
                else:
                    assert active.pop(x) == n
            if not 3 <= len(active) <= 9:
                continue
            intervals += 1
            for v in combinations(sorted(active), 3):
                n = tuple(active[x] for x in v)
                p = cross(v, n)
                if not all(p):
                    continue
                a, m = normal(v, n)
                triples += 1
                G = gcd(*v)
                h = max(map(abs, a))
                assert m % G == 0
                assert abs(m) * h * N <= 2 * max(v)
                assert a[0] > 0 and gcd(*a) == 1 and all(a)
                for y in v, n:
                    assert sum(t * b for t, b in zip(y, a)) == 0
                assert normal(v, tuple(x + y for x, y in zip(v, n))) == (a, m)
                for i in range(3):
                    g = gcd(v[(i + 1) % 3], v[(i + 2) % 3])
                    u = g // G
                    assert a[i] % u == 0 and p[i] // g == m // G * (a[i] // u)
                rec[v, a] += r - l
        byv = Counter()
        pair = Counter()
        for (v, a), width in rec.items():
            h = max(map(abs, a))
            assert width * N * N * h <= 8 * L
            byv[v] += 1
            for i in range(3):
                b = v[:i] + v[i + 1 :]
                u = gcd(*b) // gcd(*v)
                for d in divisors(abs(a[i]) // u):
                    pair[b, d] += width
        # One unordered triple per set of labels and at most nine active.
        for (_, d), t in pair.items():
            assert t * N * N * d <= 8 * 7 * L
        low = set()
        for a in product(range(-N // 4, N // 4 + 1), repeat=3):
            if not any(a) or max(map(abs, a)) * 4 > N:
                continue
            for v in byv:
                if sum(x * y for x, y in zip(v, a)) == 0:
                    low.add(v)
                    assert byv[v] == 1
                    assert all(a)
        short += len(low)
        multi += sum(k > 1 for k in byv.values())
    assert short and multi
    print(
        "time segments, triple occurrences, short triples, multiple normals",
        intervals,
        triples,
        short,
        multi,
    )


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def apply(T, v):
    return tuple(sum(x * y for x, y in zip(u, v)) for u in T)


def boxes():
    pairs = tests = axis = 0
    for S in (((2, 1), (1, 3)), ((3, -1), (1, 2)), ((6, 4), (2, 5)), ((1, 2), (0, 2))):
        for d in range(1, 6):
            T = tuple(tuple(F(x, d) for x in row) for row in S)
            a = (10**9 + 7, 1061)
            b = (a[0] * S[0][0] + a[1] * S[1][0], a[0] * S[0][1] + a[1] * S[1][1])
            rows = []
            M = 0
            for v in product(range(1, 9), range(-13, 14)):
                tv = apply(T, v)
                assert sum(i * j for i, j in zip(b, v)) == d * sum(
                    i * j for i, j in zip(a, tv)
                )
                if any(i.denominator > 1 for i in tv):
                    continue
                if not tv[0]:
                    axis += 1
                    continue
                rows.append((v, tv))
            if len(rows) < 4:
                continue
            index = 0
            for (x, X), (y, Y) in combinations(rows, 2):
                index = gcd(index, det(x, y))
                if abs(det(x, y)) > M:
                    M = abs(det(x, y))
                    u, U, v, V = x, X, y, Y
            assert M
            assert all((index * i).denominator == 1 for row in T for i in row)
            assert 2 * 4 * 8 * 13 >= index * (len(rows) - 1)
            for x, X in rows:
                n, p = det(x, v), det(u, x)
                assert abs(n) <= M and abs(p) <= M
                assert tuple(n * s + p * t for s, t in zip(U, V)) == tuple(
                    det(u, v) * s for s in X
                )
                tests += 1
            pairs += 1
    assert axis and pairs
    print("proper box overlaps, transferred rows, axis losses", pairs, tests, axis)


def translates():
    qcheck = levels = triples = 0
    for m, d, k in product(range(-31, 32), range(1, 9), range(-19, 20)):
        if not m or not k or gcd(m, d) > 1:
            continue
        r = F(m, d * k)
        assert r.denominator == d * abs(k) // gcd(k, m)
        assert abs(r.numerator) == abs(m) // gcd(k, m)
        qcheck += 1
    for X, g, G, d, D in product((113, 257), (2, 5, 9), (3, 7, 12), (2, 3), (4, 5)):
        r, R = F(2, 3), F(3, 5)
        y = r * X + F(9, d) * g
        x = (y - F(7, D) * G) / R
        L = F(g, d) / F(G, D)
        P, Q = L.numerator, L.denominator
        for z in range(-9, 10):
            k, j = 9 + Q * z, 7 + P * z
            assert r * X + F(k, d) * g == R * x + F(j, D) * G
            assert (k - 9) % Q == 0 and (j - 7) % P == 0
            levels += 1
        for t, s in permutations(range(-6, 7), 2):
            if not t:
                continue
            c = (F(9, d) - F(7, D) * F(G, g)) / R
            assert t * x + s * G == t * r / R * X + (t * c + s * F(G, g)) * g
            triples += 1
    print(
        "ratio reductions, shared levels, translate transfers", qcheck, levels, triples
    )


def progression():
    slopes = columns = 0
    for H in range(2, 12):
        B = 2 * H**3 + 1
        for x, z in product((B, 2 * B + 3, 5 * B + 7), range(1, 2 * B + 1, 5)):
            solutions = {
                F(a, c)
                for a in range(-H, H + 1)
                if a
                for c in range(1, H + 1)
                if abs(a * x + c * z) <= c * H * x / B
            }
            assert len(solutions) <= 1
            slopes += 1
    for a, c, e in product(range(1, 6), repeat=3):
        for b, d, f in product(range(a), range(a), range(c)):
            U = ((a, b, d), (0, c, f), (0, 0, e))
            T = (
                (F(1, a), F(-b, a * c), F(b * f - c * d, a * c * e)),
                (0, F(1, c), F(-f, c * e)),
                (0, 0, F(1, e)),
            )
            for x in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (11, 4, -3)):
                assert apply(T, apply(U, x)) == x
                columns += 1
            assert all(abs(i) <= 2 for row in T for i in row)
    print("tiny-pair slope tests, Hermite inverse column tests", slopes, columns)


if __name__ == "__main__":
    cuts()
    periods()
    records()
    boxes()
    translates()
    progression()
