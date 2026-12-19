"""Finite checks for weighted ratios and occupied components. Run with assertions."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def height(r):
    return max(abs(r.numerator), r.denominator)


def walks():
    total = congruences = 0
    labels = [F(-4, 3), F(-1), F(-2, 5), F(1, 2), F(1), F(4, 3), F(5, 2)]
    for walk in product(labels, repeat=4):
        r = [u / v for u, v in zip(walk, walk[1:] + walk[:1])]
        a = [x.numerator for x in r]
        b = [x.denominator for x in r]
        assert prod(a) == prod(b)
        rows = list(map(abs, a))
        columns = b[:]
        c = [[1] * 4 for _ in range(4)]
        for i, j in product(range(4), repeat=2):
            t = gcd(rows[i], columns[j])
            c[i][j] = t
            rows[i] //= t
            columns[j] //= t
        assert rows == columns == [1] * 4
        for i in range(4):
            assert c[i][i] == 1
            assert prod(c[i]) == abs(a[i])
            assert prod(c[j][i] for j in range(4)) == b[i]
            assert prod(b[:i]) % prod(c[i][:i]) == 0
            assert prod(a[:i]) % prod(c[j][i] for j in range(i)) == 0
        total += 1
        for chosen in ((0,), (2,), (0, 2)):
            for i in chosen:
                left = [j for j in range(i + 1, 4) if j not in chosen]
                for sign in (1, -1):
                    diff = a[i] + sign * b[i]
                    if not diff:
                        continue
                    for d in divisors(abs(diff))[1:]:
                        for x, y, q in [
                            (a[i], sign * b[i], prod(c[i][j] for j in left)),
                            (sign * b[i], a[i], prod(c[j][i] for j in left)),
                        ]:
                            fixed = x // q
                            assert (
                                gcd(fixed, d) == 1
                                and (q + y * pow(fixed, -1, d)) % d == 0
                            )
                            congruences += 1
    print("signed walks", total, "row or column congruences", congruences)


def ratios():
    total = 0
    labels = [F(1, 6), F(-3, 2), F(7, 3), F(3, 4), *map(F, range(-5, 6))]
    for x, y, z in permutations(labels, 3):
        t = (x - y) / (z - y)
        a, b = t.numerator, t.denominator
        h = max(abs(a), b, abs(b - a))
        r = (x - y) / (z - x)
        assert h <= 2 * height(r) <= 2 * h
        assert abs(r.numerator + r.denominator) == b
        for root in labels:
            if root == y:
                continue
            B = ((x - y) / (root - y)).denominator
            A = ((z - y) / (root - y)).numerator
            assert (B * A) % b == 0
            assert A % (b // gcd(b, B)) == 0
            total += 1
    print("normalizations and changed anchors", total)


def progression_counts():
    positions = pairs = 0
    for H in (4, 6, 10, 12):
        B = 3
        xset = set(range(-2 * H, 2 * H + 1)) - set(range(1, H, 3))
        offsets = Counter()
        for q in range(1, H // B + 1):
            volume = 0
            for a in range(-2 * H - q * B, 2 * H - q + 1):
                occupied = [a + q * j for j in range(1, B + 1) if a + q * j in xset]
                volume += len(occupied)
                for x, y, z in combinations(occupied, 3):
                    assert height(F(y - x, z - x)) <= B
                    positions += 1
                if len(occupied) >= 3:
                    offsets.update(permutations(occupied, 2))
            assert volume == B * len(xset)
        for (x, y), count in offsets.items():
            assert count <= B * len(divisors(abs(x - y)))
        steps = {F(a, b) for a, b in product(range(1, 9), repeat=2)}
        for d, e in product(steps, repeat=2):
            common = {j * d for j in range(1, 4 * H + 1)} & {
                j * e for j in range(1, 4 * H + 1)
            }
            assert len(common) == 4 * H // height(d / e)
            pairs += 1
    print("short triples", positions, "step intersections", pairs)


def primitive(v):
    g = gcd(*v)
    if v[0] < 0:
        g = -g
    return tuple(x // g for x in v)


def tags():
    both = one = 0
    for t in product(range(-2, 3), repeat=3):
        if gcd(*t) != 1:
            continue
        p, q, r = t
        for x, y, z in permutations(range(1, 11), 3):
            k = q * z - r * y, r * x - p * z, p * y - q * x
            if 0 in k:
                continue
            a, b, c = primitive(k)
            h = max(abs(a), abs(b), abs(c))
            assert a * x + b * y + c * z == 0 and a * p + b * q + c * r == 0

            if 0 not in t:
                X, Y, Z = F(x, p), F(y, q), F(z, r)
                v = (X - Y) / (Z - Y)
                A = v.numerator
                B = v.denominator
                assert primitive((a * p, b * q, c * r)) == (B, A - B, -A)
                assert max(abs(A), B, abs(A - B)) <= h * max(map(abs, t))
                both += 1
            elif not r:
                v = F(q * x - p * y, z)
                assert a % q == 0 and v == -F(c, a // q) and height(v) <= h
                one += 1
    print("tags with all entries", both, "zero last entry", one)


def paths():
    total = 0
    M = 96
    for x, y, z in permutations([i for i in range(-9, 10) if i], 3):
        a, b = primitive((y, -x))
        c, d = primitive((z, -x))
        rmax = M // (4 * max(a, abs(b)))
        smax = M // (4 * max(c, abs(d)))
        normals = set()
        for r, s in product(range(1, rmax + 1), range(1, smax + 1)):
            if gcd(r, s) != 1:
                continue
            k = primitive((r * a + s * c, r * b, s * d))
            assert k not in normals and max(map(abs, k)) <= M
            assert F(k[1] * d, k[2] * b) == F(r, s)
            normals.add(k)
            total += 1
        assert len(normals) * 3 >= rmax * smax
    print("distinct path normals", total)


def mean(f):
    return F(sum(f), len(f))


def dot(f, g):
    return sum(a * b for a, b in zip(f, g)) / F(len(f))


def conditional(f, d):
    m = [mean(f[j::d]) for j in range(d)]
    return m * (len(f) // d)


def add(vectors, n):
    z = [0] * n
    for v in vectors:
        z = [a + b for a, b in zip(z, v)]
    return z


def sub(v, w):
    return [a - b for a, b in zip(v, w)]


def conductors(f, ds):
    pieces = {}
    for d in ds:
        pieces[d] = sub(
            conditional(f, d), add((w for e, w in pieces.items() if d % e == 0), len(f))
        )
    assert add(pieces.values(), len(f)) == f
    assert sum(dot(v, v) for v in pieces.values()) == dot(f, f)
    for q in (2, 4, 3, 5):
        low = conditional(f, len(f) // (4 if q == 2 else 2 if q == 4 else q))
        assert dot(sub(f, low), sub(f, low)) == sum(
            dot(w, w) for d, w in pieces.items() if d % q == 0
        )
    return pieces


def projections():
    # For each real cell these are the allowed residues in the two lists.
    B = 60
    ds = divisors(B)
    projected = negative = assignments = different = 0
    for shift in range(8):
        moduli = (2, 3, 4, 5, 3, 5)
        residues = (shift, 1, 3, shift + 2, shift + 1, 4)
        raw = [
            [int((n - r) % b == 0) for n in range(B)] for b, r in zip(moduli, residues)
        ]
        for new in (False, True):

            def winners(n, new=new, raw=raw):
                return tuple(
                    next((i for i in group if raw[i][n]), None)
                    for group in (range(4), range(4, 6) if new else ())
                )

            first = [winners(n) for n in range(B)]
            s = [int((a is None) != (b is None)) for a, b in first]
            marks = [[int(s[n] and i in first[n]) for n in range(B)] for i in range(6)]
            assert add(marks, B) == s
            for d, q in ((15, 2), (30, 4), (20, 3), (12, 5)):
                for n in range(B):
                    for m in range(n % d, B, d):
                        if first[n] != first[m]:
                            assert any(
                                i is not None and moduli[i] % q == 0 and not raw[i][t]
                                for pair, t in ((first[n], m), (first[m], n))
                                for i in pair
                            )
                        assignments += 1

            S = conductors(s, ds)
            pieces = [conductors(f, ds) for f in marks]
            for R in (5, 7, 10, 13, 18, 24, 31, 60):
                F0 = add((w for d, w in S.items() if d <= R), B)
                assert dot(F0, s) == dot(F0, F0) and mean(F0) == mean(s)
                total = [0] * B
                for b, vals, p, mask in zip(moduli, marks, pieces, raw):
                    J = add((w for d, w in p.items() if lcm(b, d) <= R), B)
                    assert mean(J) == mean(vals)
                    assert all(m or not j for m, j in zip(mask, J))
                    assert dot(J, vals) == dot(J, J)
                    total = add((total, J), B)
                    projected += 1
                    negative += sum(j < 0 for j in J)
                different += total != F0
    assert negative and different
    print(
        "priority resamplings",
        assignments,
        "supported projections",
        projected,
        "negative entries",
        negative,
        "different sums",
        different,
    )


def frequencies():
    cases = 0
    for e in product(range(1, 5), repeat=3):
        for j in product([k for k in range(-5, 6) if k], repeat=3):
            raw = tuple(a * prod(e) // b for a, b in zip(j, e))
            k = primitive(raw)
            l = raw[0] // k[0]
            assert tuple(l * c * b // prod(e) for c, b in zip(k, e)) == j
            assert max(map(abs, j)) * prod(e) >= abs(l) * max(map(abs, k))
            cases += 1
    print("frequency lifts", cases)


def final_moments():
    cases = 0
    for y in range(101):
        g = y * (y - 1) * min(max(0, y - 2), 10) - 6 * y * (y - 1) + 16 * y - 16
        assert g >= -16 * (y == 0) + 2 * (y not in (0, 1, 4))
        assert (y == 1) >= y - y * (y - 1)
        cases += 1

    products = 0
    for n in range(1, 6):
        for values in product(range(5), repeat=n):
            hits = n
            x = [F(v, 2) for v in values]
            y = [min(1, v) for v in x]
            for j in (2, 3):
                loss = sum(1 - prod(combination) for combination in permutations(y, j))
                assert loss <= j * hits ** (j - 1) * sum(abs(1 - v) for v in x)
                products += 1
    print("integer tests", cases, "clipped products", products)


def pair_mesh():
    tests = 0
    N = 11
    for a, b in permutations([i for i in range(-7, 8) if i], 2):
        if gcd(a, b) > 1:
            continue
        H = max(abs(a), abs(b))
        period = N * lcm(abs(a), abs(b))
        for A, B in product(range(1, 4), repeat=2):
            for shift in range(N):
                count = sum(
                    (a * t) % period < A * period // N
                    and (b * t + shift * (period // N)) % period < B * period // N
                    for t in range(period)
                )
                assert abs(F(count, period) - F(A * B, N * N)) <= F(max(A, B), N * H)
                tests += 1
    print("pair meshes", tests)


if __name__ == "__main__":
    walks()
    ratios()
    progression_counts()
    tags()
    paths()
    projections()
    frequencies()
    pair_mesh()
    final_moments()
