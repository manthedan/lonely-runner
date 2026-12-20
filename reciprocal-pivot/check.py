"""Exact finite checks for Reciprocal differences."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod


def residue(t, n):
    return t.numerator * pow(t.denominator, -1, n) % n


def normalization():
    tests = powers = others = 0
    for y in range(1, 40):
        seen = {}
        for a, x in product(range(1, 16), range(1, 40)):
            d1 = gcd(a, y)
            d2 = gcd(x, y)
            m = y // d1
            e = gcd(m, d2)
            n = m // e
            A, u = a // d1, x // e
            assert gcd(A * u, n) == 1 and a * x == d1 * e * A * u
            key = d1, d2, a * x % y, a * x // (y * 16)
            r = seen.setdefault(key, A * u)
            assert (A * u - r) % n == 0 and abs(A * u - r) < 16 * n
            assert residue(F(r, A), n) == u % n
            assert abs(u - F(r, A)) < F(16 * n, A)
            tests += 1
            powers += gcd(y, n) < y and gcd(d1, e) > 1
            others += r != A * u
    print("normalized rows, shared factors, other products", tests, powers, others)


def dirichlet(t, d, J):
    seen = {}
    for i in range(J + 1):
        z = (t - residue(t, d)) * i / d
        cell = int(J * (z % 1))
        if cell in seen:
            old, y = seen[cell]
            s = i - old
            p = s * residue(t, d) + d * (z // 1 - y // 1)
            assert 1 <= s <= J and p % d == s * residue(t, d) % d
            assert J * abs(s * t - p) <= d
            return s, p
        seen[cell] = i, z
    raise AssertionError


def differences():
    cases = forced = others = neg = degenerate = nonzero = 0
    for H, d, K in product(
        (1, 3, 5, 7),
        (1, 2, 4, 5, 6, 8, 9, 12, 15, 16, 19, 25, 35, 55, 121, 169),
        (1, 3, 9, 32, 125),
    ):
        B = d * K
        J = 1 + isqrt(H * B - 1)
        pairs = defaultdict(list)
        for a, b in permutations([j for j in range(H, 2 * H + 1) if gcd(j, d) == 1], 2):
            t = F(b - a, a * b)
            pairs[residue(t, d)].append((t, a, b))
        for row in pairs.values():
            for theta, _, _ in row:
                s, p = dirichlet(theta, d, J)
                if J * abs(theta) > gcd(theta.numerator, d):
                    assert p != 0
                    forced += 1
                for t, a, b in row:
                    if abs(t - theta) > F(1, H * K):
                        continue
                    cases += 1
                    others += theta != t
                    neg += p < 0
                    k, r = divmod(p * a * b - s * (b - a), d)
                    assert r == 0
                    assert abs(k) <= F(a * b, J) + F(a * b * J, H * B)
                    assert (p * a - s) * (p * b + s) == p * k * d - s * s
                    if p * k * d == s * s:
                        degenerate += 1
                        assert p != 0 and (p * a == s or p * b == -s)
                    nonzero += k != 0
    assert others and forced and degenerate and neg and nonzero
    print(
        "Dirichlet tests, forced, neighbors, signed, zero product, nonzero k",
        cases,
        forced,
        others,
        neg,
        degenerate,
        nonzero,
    )


def alternating(A):
    return sum((F((-1) ** i, a) for i, a in enumerate(A)), F(0))


def prefixes():
    rows = counts = shifts = strict = charged = 0
    for n in (1, 4, 9, 25, 30, 77):
        A = [i for i in range(5, 16) if gcd(i, n) == 1][:6]
        for j in range(2, 5):
            terms = Counter()
            for block in permutations(A, j):
                D = prod(block)
                t = alternating(block)
                P = int(D * t)
                assert D * t == P
                for i, a in enumerate(block):
                    assert gcd(P, a) == gcd(D // a, a)
                assert D // t.denominator <= prod(
                    gcd(a, b) ** 2 for a, b in combinations(block, 2)
                )
                terms[t] += 1
                rows += 1
            tail = Counter()
            costs = Counter()
            for d in range(1, n + 1):
                if n % d:
                    continue
                col = Counter()
                for t, k in terms.items():
                    col[residue(t, d)] += k
                diag = sum(k * k for k in terms.values())
                unshifted = sum(k * k for k in col.values())
                costs[d] = unshifted - diag
                for r in range(d):
                    shifted = sum(k * col[(x + r) % d] for x, k in col.items())
                    assert shifted <= unshifted
                    shifts += 1
                    strict += shifted < unshifted
                counts += 1
            for t, t2 in combinations(terms, 2):
                a, b = t.denominator, t2.denominator
                num = (t - t2) * a * b
                assert num.denominator == 1 and num
                for d in costs:
                    if residue(t, d) == residue(t2, d):
                        assert num % d == 0 and abs(t - t2) >= F(d, a * b)
                        tail[d] += 2 * terms[t] * terms[t2]
                        charged += 1
            assert all(tail[d] == k for d, k in costs.items())
    print(
        "sums, prefix rows, shifts, strict, divisor charges",
        rows,
        counts,
        shifts,
        strict,
        charged,
    )


def width(w, u, r):
    # Probability of |w - vu| <= r for uniform v on [0,1].
    if u == 0:
        return int(abs(w) <= r)
    a, b = sorted((F(w - r, u), F(w + r, u)))
    return max(0, min(b, 1) - max(a, 0))


def tests():
    congruences = hits = possible = intervals = full = 0
    for n in (1, 4, 6, 9, 10, 15, 24, 35):
        A = [i for i in range(4, 20) if gcd(i, n) == 1][:5]
        values = {alternating(row) for row in permutations(A, 3)}
        for x, y in product(values, repeat=2):
            d = gcd(y.numerator, n)
            count = sum((residue(x, n) + h * residue(y, n)) % n == 0 for h in range(n))
            assert count == (d if x.numerator % d == 0 else 0)
            congruences += 1
            hits += count > 0
            H = 4
            for L in (1, 4, 12):
                K = min(L, max(1, 1 / (H * abs(y)))) if y else L
                p = width(x, -y, F(1, H * L))
                assert p <= F(2 * K, L)
                if p:
                    assert abs(x) <= abs(y) + F(1, H * L)
                    possible += 1
                intervals += 1
                full += p == 1
    print(
        "congruences, soluble, intervals, positive, full",
        congruences,
        hits,
        intervals,
        possible,
        full,
    )


def realizations():
    maps = pairs = real = diagonals = small = 0
    H = 3
    for n, L in product((4, 6, 9, 10, 15), (1, 3)):
        A = [j for j in range(H, 17) if gcd(n, j) == 1][:4]
        D = L * n
        R = [i for i in range(1, H * D + 1) if gcd(i, n) == 1][:12]

        def label(r, a, n=n):
            return (r + n * ((-r * pow(n, -1, a)) % a)) // a

        for r, a in product(R, A):
            u = label(r, a)
            assert 0 <= a * u - r < n * a and (a * u - r) % n == 0
        vals = {}
        for block in permutations(A, 3):
            vals[alternating(block)] = {
                r: sum((-1) ** i * label(r, a) for i, a in enumerate(block)) for r in R
            }
        diffs = {}
        for pos, neg in permutations(vals, 2):
            diffs[pos - neg] = {r: vals[pos][r] - vals[neg][r] for r in R}
        sample = sorted(diffs)[:6] + sorted(diffs)[-6:]
        for lam, eta in product(sample, repeat=2):
            d0 = gcd(n, eta.numerator)
            h = next((h for h in range(n) if residue(lam + h * eta, n) == 0), None)
            if h is None:
                continue
            v = min(1, max(0, -lam / eta))
            if H * L * abs(lam + v * eta) > 1:
                continue
            maps += 1
            col = defaultdict(list)
            for r, s in product(R, repeat=2):
                image = diffs[lam][r] + diffs[eta][s]
                assert residue(lam * r + eta * s - image, n) == 0
                assert abs(lam * r + eta * s - image) <= 12 * n
                col[image].append((r, s))
            assert (
                sum(len(group) ** 2 for group in col.values()) * len(col) >= len(R) ** 4
            )
            for group in col.values():
                for (r, s), (r2, s2) in combinations(group, 2):
                    u, w = r - r2, s - s2
                    assert (w - h * u) % (n // d0) == 0
                    z = w * v.denominator - u * v.numerator
                    assert (
                        abs(z * eta.numerator)
                        <= 25 * n * v.denominator * eta.denominator
                    )
                    pairs += 1
                    small += d0 != 1
                    diagonals += u * w == 0
                    real += z != 0
    print(
        "realizations, collisions, nonexact, zero differences, dropped factors",
        maps,
        pairs,
        real,
        diagonals,
        small,
    )


def balances():
    factors = choices = 0
    for H, S, t in product(range(2, 18), range(1, 11), range(1, 7)):
        N, D = H * H * S, H**3 * S * t
        W = N // H
        for B in [H**3, D // S, D, D * 2, 3 * D + 1]:
            a, b = F(B, H * H), F(D * D, W * W * B)
            assert a * b == F(D, N) ** 2
            assert (a == b) == (D == B * S)
            choices += 1
    for b, k, m, v in product(range(1, 16), repeat=4):
        d, r = divmod(b * m, k)
        if r:
            continue
        g = b // gcd(b, k)
        y = d * v
        assert y % g == 0 and y // g <= m * v
        factors += 1
    print("geometric means, reduced steps", choices, factors)


if __name__ == "__main__":
    normalization()
    differences()
    prefixes()
    tests()
    realizations()
    balances()
