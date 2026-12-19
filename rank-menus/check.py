"""Exact finite checks for second assignments and the integer quotient."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def primitive(v):
    g = gcd(*v)
    return tuple(i // g for i in v)


def cross(v, t):
    return tuple(v[j] * t[k] - v[k] * t[j] for j, k in ((1, 2), (2, 0), (0, 1)))


def record_checks():
    tests = menus = 0
    for v in permutations(range(1, 10), 3):
        x, y, z = v
        g = gcd(x, y)
        u = g // gcd(x, y, z)
        for t in product(range(-2, 3), repeat=3):
            d = cross(v, t)
            if 0 in d:
                continue
            a, b, c = primitive(d)
            assert dot(v, (a, b, c)) == dot(t, (a, b, c)) == 0
            assert c % u == 0 and gcd(b, c) > 0 and x % gcd(b, c) == 0
            assert (d[2] // g) % (c // u) == 0
            assert (a * t[0] + b * t[1]) % (gcd(a, b) * c) == 0
            tests += 1
            # Normalize the two determinants relative to a common root.
            # Multiplying both ratios by z keeps a common arbitrary factor.
            Dy = x * t[1] - y * t[0]
            Dz = x * t[2] - z * t[0]
            Ay, By = primitive((Dy, z))
            Az, Bz = primitive((Dz, z))
            assert b * Ay * Bz + c * Az * By == 0
            assert (x * Az * By) % b == (x * Ay * Bz) % c == 0
            C_z = abs(c) // u
            assert Bz % (C_z // gcd(C_z, x * Ay)) == 0
            menus += 1
    print("fixed-pair congruences", tests, "divisibility menus", menus)


def order(t, q):
    return q // gcd(t, q)


def paths():
    q = 12 * 1009
    coefficients = [a for a in range(-3, 4) if a]
    checks = nonunits = rejected = 0
    for root in (12, 24, 60):
        vertices = []
        for u, v in product(coefficients, repeat=2):
            # v D = u root. No cancellation inside the cyclic group.
            assert root % v == 0 and q % v == 0
            for i in range(abs(v)):
                t = ((u * root) // v + i * (q // abs(v))) % q
                assert order(t, q) > 2 * 3**3
                assert (v * t - u * root) % q == 0
                vertices.append((t, u, v))
        for Dy, Ay, By in vertices:
            for Dz, Az, Bz in vertices:
                for b, c in product(coefficients, repeat=2):
                    integer = b * Ay * Bz + c * Az * By
                    if (b * Dy + c * Dz) % q:
                        if integer == 0:
                            rejected += 1
                        continue
                    assert integer * root % q == 0 and integer == 0
                    checks += 1
                    nonunits += gcd(By * Bz, q) > 1
    assert rejected and nonunits
    print(
        "additional path edges",
        checks,
        "nonunit diagonals",
        nonunits,
        "failed converses",
        rejected,
    )


def posterior_keys(triple):
    hidden = tuple(
        gcd(triple[k], triple[(k + 1) % 3]) // gcd(*triple) for k in range(3)
    )
    for i, j in ((0, 1), (1, 2), (2, 0)):
        yield (i, triple[i], triple[j]), hidden


def posteriors(weights):
    margins = Counter()
    paired = Counter()
    for triple, w in weights.items():
        for key, hidden in posterior_keys(triple):
            margins[key] += w
            paired[key, hidden] += w
    return {key: Fraction(w, margins[key[0]]) for key, w in paired.items()}


def code_lengths():
    weights = {v: 1 + sum(v) % 4 for v in product(range(1, 7), repeat=3)}
    p = posteriors(weights)
    comparisons = strict = 0
    for modulus in range(2, 10):
        for threshold in range(1, modulus):
            selected = {
                v: w
                for v, w in weights.items()
                if dot(v, (1, 2, 3)) % modulus < threshold
            }
            q = posteriors(selected)
            for i in range(3):

                def likelihood(r, selected=selected, i=i):
                    return prod(
                        r[k] ** w
                        for v, w in selected.items()
                        for k in posterior_keys(v)
                        if k[0][0] == i
                    )

                a, b = likelihood(p), likelihood(q)
                assert a <= b
                comparisons += 1
                strict += a < b
    print("conditional codes", comparisons, "strict", strict)
    assert 84 * Fraction(1, 10**12) < Fraction(1, 3 * 10**6)


def determinants():
    pairs = triples = 0
    for q in (4, 6, 8, 12, 15):
        for v in ((2, 3, 5), (3, 6, 4), (6, 10, 12)):
            x, y, z = v
            for t in product(range(q), repeat=3):
                Dyz, Dzx, Dxy = cross(v, t)
                assert x * Dyz + y * Dzx + z * Dxy == 0
                assert (y * order(Dxy, q) * order(Dyz, q)) % order(Dzx, q) == 0
                pairs += 1
                for a, b in product(range(-4, 5), repeat=2):
                    if a * b == 0 or (a * x + b * y) % z:
                        continue
                    c = -(a * x + b * y) // z
                    if c == 0 or dot((a, b, c), t) % q:
                        continue
                    assert (c * Dzx - b * Dxy) % q == 0
                    assert (abs(c) * order(Dxy, q)) % order(Dzx, q) == 0
                    triples += 1
    print("quotient paths", pairs, "adjacent rows", triples)


def sparse_certificates():
    span = consistent = 0
    labels = (2, 3, 5, 7, 11)
    x = labels[0]
    pairs = ((1, 2), (2, 3), (3, 4), (4, 1))
    edges = []
    H = 14
    for i, j in pairs:
        options = []
        for b, c in product((-3, -1, 1, 3), repeat=2):
            a = -(b * labels[i] + c * labels[j]) // x
            if a == 0 or abs(a) > H or gcd(a, b, c) > 1:
                continue
            row = [a, 0, 0, 0, 0]
            row[i], row[j] = b, c
            assert dot(row, labels) == 0
            options.append((b, c, row))
        edges.append(options)
    d = (-labels[1], x, 0, 0, 0)
    for selected in product(*edges):
        A = B = 1
        terms = []
        for step, (b, c, row) in enumerate(selected[:-1], start=1):
            terms = [(-b * k, r) for k, r in terms] + [(B, row)]
            A, B = -b * A, c * B
            assert max(abs(k) for k, r in terms) <= H ** (step - 1)
        b, c, row = selected[-1]
        m = b * A + c * B
        terms = [(-b * x * k, r) for k, r in terms] + [(x * B, row)]
        assert max(abs(k) for k, r in terms) <= x * H**3
        assert all(m * u == sum(k * r[i] for k, r in terms) for i, u in enumerate(d))
        if m:
            span += 1
        else:
            consistent += 1
    assert span and consistent
    print("short certificates", span, "consistent cycles", consistent)


def cuts():
    tests = preserved = 0
    # Complete tripartite 3-uniform family on 9 vertices, one loss
    # from each incident sum. Verify the two cut loss charges.
    roles = (range(3), range(3, 6), range(6, 9))
    original = list(product(*roles))
    for n in range(1, 3):
        for deleted in combinations(range(9), n):
            live = sorted(set(range(9)) - set(deleted))
            incident = [r for r in original if not set(r).intersection(deleted)]
            remaining = [r for r in incident if not (r[0] + 3 == r[1] == r[2] - 3)]
            for k in range(1, 1 + len(live) // 2):
                for left in combinations(live, k):

                    def cross_weight(records, left=left):
                        return sum(
                            0 < len(set(r).intersection(left)) < 3 for r in records
                        )

                    w, u, z = map(cross_weight, (original, incident, remaining))
                    assert w - u <= 3 * k * n
                    assert u - z <= k
                    tests += 1
                    preserved += z > 0
    print("cut comparisons", tests, "remaining positive", preserved)


if __name__ == "__main__":
    record_checks()
    paths()
    code_lengths()
    determinants()
    sparse_certificates()
    cuts()
