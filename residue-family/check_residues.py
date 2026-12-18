"""Exact finite examples for the residue-family estimates."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def product_moments():
    # At rho=5/2 all noninteger powers of a count use just square roots.
    trials = 0
    for step in [1, 2, 5, 17, 60, 2310]:
        labels = [step * i for i in range(1, 251)]
        for y in [10, 42, 300]:
            full = Counter(a * v for a in range(1, y + 1) for v in labels)
            for g in [7, 23, 53, 109]:
                restricted = Counter(
                    a * v
                    for v in labels
                    for a in range(1, y + 1)
                    if (a * v) % g in {0, 1, g - 1}
                )
                assert all(n <= full[k] for k, n in restricted.items())
                scale = 10**9
                mass = sum(restricted.values())
                energy = sum(n * n for n in restricted.values())
                upper = sum(
                    n**2 * (isqrt(n * scale**2) + 1) for n in restricted.values()
                )
                assert energy**3 * scale**2 <= mass * upper**2
                trials += 1
    print("Restricted product moments", trials)


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def norm(u):
    return max(map(abs, u))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def vectors(radius, dimension=2):
    return list(product(range(-radius, radius + 1), repeat=dimension))


def check_sumsets():
    g, r, y = 667, (1, 37), 24
    assert all(not norm(b) or dot(b, r) % g for b in vectors(16))
    small = vectors(2)
    counts = [0, 0, 0]
    for v in range(1, g):
        rows = {
            (a, *b)
            for a in range(-y, y + 1)
            for b in small
            if (a * v - dot(b, r)) % g == 0
        }
        if len(rows) == 1:
            counts[0] += 1
            continue
        a, b, c = max(rows)
        assert a > 0
        fibers = Counter((a * j - b * i, a * k - c * i) for i, j, k in rows)
        if len(fibers) == 1:
            counts[1] += 1
            continue
        m, n = len(fibers), max(fibers.values())
        assert m >= 2 and n >= 2
        twice = {add(x, z) for x in rows for z in rows}
        four = {add(x, z) for x in twice for z in twice}
        assert (2 * m - 1) * (2 * n - 1) <= len(four)
        assert len(four) == len({z[0] for z in four}) <= 8 * y + 1
        counts[2] += 1
    assert min(counts) > 0
    print("Solution sets with ranks zero, one and higher", *counts)


def projected_frequencies():
    g, r = 30030, (1, 73)
    assert all(not norm(b) or dot(b, r) % g for b in vectors(34))
    counts = [0, 0]
    for s in vectors(3):
        if not norm(s):
            continue
        for l in range(-3, 4):
            if gcd(l, *s) != 1:
                continue
            x = dot(s, r) + l * g
            sign = 1 if x > 0 else -1
            B = abs(x)
            assert B > 0
            for d in range(1, 9):
                if B % d:
                    continue
                for w, b in product(range(-6, 7), vectors(2)):
                    frequency = dot(b, r) + w * (B // d)
                    lhs = frequency % g == 0
                    rhs = w % d == 0 and all(
                        d * u == -sign * w * z for u, z in zip(b, s)
                    )
                    assert lhs == rhs
                    if lhs:
                        assert frequency // g == sign * (w // d) * l
                    counts[int(lhs)] += 1
    print("Fourier pairs excluded and retained", *counts)


def lifted_centers():
    total = 0
    for B in [60, 140, 210, 420]:
        for a, k in product(divisors(B), range(1, 19)):
            if gcd(a, k) > 1:
                continue
            v = k * B // a
            common = Counter()
            counts = Counter()
            for j in range(v):
                n, z = divmod(a * j, k)
                h = gcd(z, k)
                u, l = z // h, k // h
                assert (l * n + u) % a == 0 and gcd(l, a) == 1
                assert gcd(j, k) == h
                common[h] += 1
                counts[u, l] += 1
            assert len(counts) == k and set(counts.values()) == {B // a}
            # Exact multiplicative version of the mean logarithm.
            for p in divisors(k):
                if p == 1 or len(divisors(p)) != 2:
                    continue
                power = p
                while k % power == 0:
                    assert (
                        sum(c for h, c in common.items() if h % power == 0)
                        == v // power
                    )
                    power *= p
            total += v
    print("Reduced center lifts checked", total)


def sieve():
    primes = [2, 3, 5, 7, 11, 13]
    B = prod(primes)
    trials = 0
    for l, u in [(1, 0), (3, 1), (8, 3), (13, 12), (30, 7)]:
        active = [p for p in primes if l % p]
        hist = Counter(sum((l * n + u) % p == 0 for p in active) for n in range(B))
        for j in range(len(active) + 1):
            lhs = sum(comb(t, j) * c for t, c in hist.items())
            rhs = sum(B // prod(subset) for subset in combinations(active, j))
            assert lhs == rhs
            trials += 1
            if j:
                for threshold in range(j, len(active) + 1):
                    assert (
                        sum(c for t, c in hist.items() if t >= threshold)
                        * comb(threshold, j)
                        <= rhs
                    )
    for n in range(20):
        for cutoff in range(0, 20, 2):
            upper = sum(
                comb(n, j) * (-1) ** j * 10 ** (n - j)
                for j in range(min(n, cutoff) + 1)
            )
            assert upper >= 9**n
    print("Conditional binomial moments", trials)


def small_orders():
    g, r, N = 420, (1, 23), 101
    rows = [
        (a, d)
        for d in divisors(g)
        if 1 < d <= 7
        for a in range(1, 11)
        if gcd(a, d) == 1
    ]
    retained = {}
    for a, d in rows:
        for j in range(a + 1):
            key = (F(j, a), d)
            retained[key] = min(retained.get(key, a), a)
        for b in vectors(2):
            assert norm(b) == 0 or d * dot(b, r) % g != 0
    samples = 0
    for i in range(211):
        conditions = []
        for (z, d), a in retained.items():
            if (
                abs(211 * z.numerator - z.denominator * i) * N * a
                <= d * 211 * z.denominator
            ):
                conditions.append((z.numerator, z.denominator, d))
        for n in range(g):

            def hit(a, d, n=n, i=i):
                residue = (a * (211 * n + i)) % (211 * d)
                return min(residue, 211 * d - residue) * N <= 211 * d

            direct = any(hit(a, d) for a, d in rows)
            via_union = any((s * n + c) % d == 0 for c, s, d in conditions)
            assert direct == via_union
            samples += 1
    print("Small-order fiber comparisons", samples)


def torus_pivots():
    A = (2, 0, 1, -2, 3)
    B = (0, 3, -3, 1, 2)
    P = [[F(x, a) for x in v] for v, a in [(A, 2), (B, 3)]]
    r = (1, 31, 31**2, 31**3, 31**4)
    g = 31**5
    J = 9
    directions = defaultdict(set)
    for i, j in vectors(3):
        b = tuple(i * x + j * y for x, y in zip(A, B))
        if not 0 < norm(b) <= J:
            continue
        assert list(b) == [b[0] * x + b[1] * y for x, y in zip(*P)]
        for a, c in product(range(1, J + 1), range(1, 11)):
            total = c * g + dot(b, r)
            if total % a:
                continue
            v = total // a
            d = gcd(c, *b)
            line = tuple(z // d for z in (c, *b))
            directions[line].add(v)
    assert max(map(len, directions.values())) <= 2 * J**2
    for u, v in vectors(12):
        lifted = [u * x + v * y for x, y in zip(*P)]
        assert all(t.denominator == 1 for t in lifted) == (u % 2 == 0 and v % 3 == 0)
    print("Nonhorizontal lines with bounded representatives", len(directions))


def simultaneous():
    def reduced(g, q):
        return g // gcd(g, q)

    cases = 0
    for q, G, g in product(range(1, 9), range(1, 32), range(2, 46)):
        current = reduced(G, q)
        following = reduced(lcm(G, g), q)
        assert following == lcm(current, reduced(g, q))
        for u in [current, 2 * current, 3 * current]:
            assert (following // current) % reduced(g, q * u) == 0
        for E in [2, 3, 5, 8, 12, 30]:
            assert reduced(lcm(G, g), E) == lcm(reduced(G, E), reduced(g, E))
            assert reduced(reduced(g, E), E) == reduced(g, E * E)
        cases += 1
    print("Successive lcm comparisons", cases)


if __name__ == "__main__":
    product_moments()
    check_sumsets()
    projected_frequencies()
    lifted_centers()
    sieve()
    small_orders()
    torus_pivots()
    simultaneous()
