"""Small exact checks for the strong Fourier multiplier argument."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
from random import Random


def choices(n):
    return (*range(-n, 0), *range(1, n + 1))


def paths():
    random = Random(123)
    pairs = paths = zeros = differing = 0
    for x, z in product(range(3, 28), repeat=2):
        if x == z:
            continue
        M_z = x // gcd(x, z)
        n_z = z // gcd(x, z)
        edges = []
        for y, b, c in product(range(1, 30), choices(4), choices(4)):
            if y in (x, z):
                continue
            a, r = divmod(-b * y - c * z, x)
            if r or not a or abs(a) > 7 or gcd(a, b, c) != 1:
                continue
            G = gcd(x, y, z)
            ux, uy, uz = (gcd(u, v) // G for u, v in [(y, z), (x, z), (x, y)])
            assert not a % ux and not b % uy and not c % uz
            M = x // gcd(x, y)
            n = y // gcd(x, y)
            bp, cp = b // uy, c // uz
            assert (bp * n + cp * n_z) % gcd(M, M_z) == 0
            edges.append((y, bp, cp, M, n))
            pairs += 1
        if not edges:
            continue
        for _ in range(60):
            y, b, c, M, n = random.choice(edges)
            v, d, e, E, u = random.choice(edges)
            mod = gcd(M, M_z, E)
            F, G, J = abs(b), gcd(c, e), abs(d)
            P = b // F * (e // G)
            R = c // G * (d // J)
            C, rem = divmod(P * F * n - R * J * u, mod)
            assert rem == 0
            B = P * F * (M // mod)
            D = -R * J * (E // mod)
            assert -C * x + B * y + D * v == 0
            assert D % R == 0
            if C == 0:
                assert y % (D // gcd(B, D)) == 0
                zeros += 1
            differing += int(len({M, M_z, E}) > 1)
            paths += 1
    assert differing and zeros
    print(
        "edges, paths, zero anchor coefficients, unequal moduli",
        pairs,
        paths,
        zeros,
        differing,
    )


def propagation():
    split = reached = 0
    for n in range(4, 17):
        all_rows = {}
        # One role is reached. Fix two different slopes at the other pair.
        for u, v, w in product(range(1, n + 1), repeat=3):
            for b, c in product((1, 2, 3), repeat=2):
                if u == b * v + c * w:
                    all_rows.setdefault((u, v, w), []).append((1, -b, -c))
        values = range(1, n + 1)
        for v, w in product(values, repeat=2):
            rows = [(u, *s) for u in values for s in all_rows.get((u, v, w), [])]
            for (u, a, b, c), (t, A, B, C) in combinations(rows, 2):
                det = b * C - B * c
                if not det:
                    continue
                assert det * w == a * B * u - A * b * t
                split += 1
        loads = Counter((v, w) for u, v, w in all_rows)
        for limit in range(1, n + 1):
            d = Counter()
            neighbors = {v: set() for v in values}
            for u, v, w in all_rows:
                if u <= limit:
                    d[v] += Fraction(1, loads[v, w])
                    neighbors[v].add(w)
            # The full family has unit total load at each occupied pair.
            best = max(sum(d[v] for v in d if w in neighbors[v]) for w in values)
            assert best * n >= sum(t * t for t in d.values())
            reached += 1
    print("two-slope solves, last selections", split, reached)


def det(R):
    (a, b, c), (d, e, f), (g, h, i) = R
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def solve(R, v):
    D = det(R)
    return tuple(
        Fraction(
            det(
                [tuple(v[i] if j == k else R[i][j] for j in range(3)) for i in range(3)]
            ),
            D,
        )
        for k in range(3)
    )


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def offsets():
    random = Random(103)
    X = 10**9
    independent = checks = 0
    for _ in range(4000):
        R = [tuple(random.choice(choices(4)) for _ in range(3)) for _ in range(3)]
        D = det(R)
        if not D:
            continue
        independent += 1
        v = [random.randrange(-10, 11) for _ in range(3)]
        r = solve(R, v)
        T = lcm(*(s.denominator for s in r))
        assert abs(D) % T == 0 and all(dot(row, r) == rhs for row, rhs in zip(R, v))
        alpha = [s + Fraction(random.choice((-1, 0, 1)), X) for s in r]
        # Test independent and additional rows. Their integer right sides
        # must agree exactly if within the permitted projection error.
        for row in R + [tuple(R[0][i] - 2 * R[1][i] + R[2][i] for i in range(3))]:
            rhs = round(dot(row, alpha))
            assert abs(dot(row, alpha) - rhs) <= Fraction(sum(map(abs, row)), X)
            assert dot(row, r) == rhs
            checks += 1
    print("independent systems, corrected rows", independent, checks)


def determinants():
    tests = reduced = 0
    for x, y, z in product(range(1, 16), repeat=3):
        for b, c in product(choices(3), repeat=2):
            a, rem = divmod(-b * y - c * z, x)
            if rem or not a:
                continue
            for f, g in ((1, 0), (2, -2), (3, 4), (x, y)):
                _, rem = divmod(-a * f - b * g, c)
                if rem:
                    continue
                tests += 1
                D = x * g - y * f
                assert D % (c // gcd(b, c)) == 0
                if D == 0:
                    for q in (2, 5, 7):
                        r = Fraction(f, q * x)
                        assert r == Fraction(g, q * y)
                        assert q * gcd(x, y) % r.denominator == 0
                        reduced += 1
    print("divisibility tests, reduced fractions", tests, reduced)


def convolution(f, g):
    result = Counter()
    for a, m in f.items():
        for b, n in g.items():
            result[a + b] += m * n
    return result


def scale(f, r):
    return Counter({r * x: m for x, m in f.items()})


def majorants():
    cases = transforms = 0
    for A in combinations(range(1, 8), 3):
        f = Counter(A)
        h = Counter({0: 1})
        for k in range(1, 5):
            h = convolution(f, h)
            left = convolution(f, scale(h, -1))
            w = convolution(Counter(set(left)), h)
            for x in A:
                assert w[x] == len(A) ** k
            for a, b, c in ((1, 1, -1), (1, 2, -3), (3, -2, 1), (-2, -2, 1)):
                lhs = convolution(convolution(scale(w, a), scale(w, b)), scale(w, c))[0]
                raw = sum(
                    a * x + b * y + c * z == 0 for x, y, z in product(A, repeat=3)
                )
                assert lhs >= raw * len(A) ** (3 * k)
                transforms += 1
            cases += 1
    print("majorants, coefficient counts", cases, transforms)


def fejer():
    tests = 0
    for L in range(1, 19):
        coeffs = Counter(i - j for i, j in product(range(2 * L), repeat=2))
        assert all(coeffs[k] == 2 * L - abs(k) for k in range(-2 * L, 2 * L + 1))
        for q in range(2, 18):
            for t in range(q):
                lhs = Counter(
                    (t * (i - j)) % q for i, j in product(range(2 * L), repeat=2)
                )
                rhs = Counter()
                for k, n in coeffs.items():
                    rhs[t * k % q] += n
                assert lhs == rhs
                tests += 1
    print("Fejer coefficient checks", tests)


def ratios():
    counts = 0
    for c, K in product(range(1, 97), range(1, 15)):
        small = {a for a in range(1, 181) if max(a, c) <= K * gcd(a, c)}
        assert len({Fraction(a, c) for a in small}) == len(small) <= K * K
        counts += 1
    beta = Fraction(1, 50)
    # Cost Y^9/X improves -4/5, including all denominator choices.
    assert 9 * beta - 1 < -Fraction(4, 5)
    # Cost X^3 at the upper endpoint.
    assert 3 - Fraction(4, 5) - 3 < 1
    print("reduced ratio counts", counts)


if __name__ == "__main__":
    paths()
    propagation()
    offsets()
    determinants()
    majorants()
    fejer()
    ratios()
