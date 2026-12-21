"""Exact small checks for the one-grid comparison below the square root."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def units(r):
    return [a for a in range(1, r) if gcd(a, r) == 1]


def transpose():
    """Integer bilinear tests and the dual-index reduction including nonunits."""
    rows = pairs = 0
    for r in range(2, 22):
        u = units(r)
        for offset in range(4):
            w = {m: (m + 3 * offset) ** 2 % 11 - 5 for m in range(1, 2 * r + 1)}
            f = {a: (a**3 + offset) % 7 - 3 for a in u}
            b = offset - 1
            shift = b * sum(f.values())
            direct = [
                sum(v * f.get(m * c % r, 0) for m, v in w.items()) - shift for c in u
            ]
            full = [-shift] * r
            for a, x in f.items():
                for m, v in w.items():
                    full[m * a % r] += x * v
            assert sum(x * x for x in direct) == sum(full[c] ** 2 for c in u)
            rows += 1

        for a, d in product(u, repeat=2):
            indices = [i for i in range(-r - 1, r + 2) if i]
            actual = Counter(
                (i, j)
                for k in range(r)
                for i in indices
                if (i - k * a) % r == 0
                for j in indices
                if (j - k * d) % r == 0
            )
            predicted = Counter(
                (i, j)
                for i, j in product(indices, repeat=2)
                if (i * d - j * a) % r == 0
            )
            assert actual == predicted
            pairs += len(actual)
    return rows, pairs


def characters(r):
    """Represent characters by exponents modulo the order of the unit group."""
    u = units(r)
    m = len(u)
    result = [{1: 0}]
    while len(result[0]) < m:
        g = next(a for a in u if a not in result[0])
        powers = [1]
        while (g * powers[-1]) % r not in result[0]:
            powers.append(g * powers[-1] % r)
        k = g * powers[-1] % r
        result = [
            {
                a * b % r: (e + i * j) % m
                for a, e in char.items()
                for i, b in enumerate(powers)
            }
            for char in result
            for j in range(m)
            if (j * len(powers) - char[k]) % m == 0
        ]
    assert len(result) == m
    return result


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    primes = [p for p in divisors(n) if len(divisors(p)) == 2]
    if any(n % (p * p) == 0 for p in primes):
        return 0
    return (-1) ** len(primes)


def character_tests():
    averages = lifts = 0
    for r in range(2, 25):
        chars = characters(r)
        m = len(chars)
        ramanujan = {
            k: sum(d * mobius(m // d) for d in divisors(gcd(m, k))) for k in range(m)
        }
        for char in chars:
            f = min(
                d
                for d in divisors(r)
                if all(e == 0 for a, e in char.items() if (a - 1) % d == 0)
            )
            primitive = {a % f: e for a, e in char.items()}
            assert all(primitive[a % f] == e for a, e in char.items())

            for v in range(1, 2 * r + 1):
                rhs = Counter()
                for d in divisors(gcd(v, r)):
                    if d % f in primitive and (v // d) % f in primitive:
                        rhs[(primitive[d % f] + primitive[(v // d) % f]) % m] += mobius(
                            d
                        )
                lhs = Counter([char[v % r]]) if v % r in char else Counter()
                assert lhs == +rhs and not -rhs
                lifts += 1
        for g in (1, 2, 3):
            q = g * r
            weights = Counter({a: (a + 1) ** 2 % 7 for a in units(q)})
            denoms = [g * s for s in range(r, 2 * r) if gcd(s, r) == 1]
            for j in (g, 2 * g + 1, 4 * g):
                hs = [h for h in range(-j, j + 1) if h]
                original = sum(
                    w
                    for a, w in weights.items()
                    for rho in denoms
                    for h in hs
                    if (a * rho - h) % q == 0
                )
                transformed = 0
                for char in chars:
                    wa = Counter()
                    for a, w in weights.items():
                        wa[char[a % r]] += w
                    rb = Counter(char[(rho // g) % r] for rho in denoms)
                    hb = Counter(
                        char[(h // g) % r]
                        for h in hs
                        if h % g == 0 and (h // g) % r in char
                    )
                    transformed += sum(
                        x * y * z * ramanujan[(u + v - w) % m]
                        for u, x in wa.items()
                        for v, y in rb.items()
                        for w, z in hb.items()
                    )
                assert transformed == original * m * ramanujan[0]
                averages += 1
    return averages, lifts


def path_tests():
    full_paths = normalized = repeated = 0
    p = ((2, 4), (3, 9), (5, 7))
    for numerator in range(11):
        initial = Fraction(numerator, 11)
        partial = [(initial, 1, 1, 0, (), ())]
        for options in p:
            new = []
            for t, A, B, C, history, vertices in partial:
                for a, b in product(options, repeat=2):
                    J = int(a * t)
                    sigma = a * t - J
                    for k in range(b):
                        if gcd(a, b, J - k) != 1:
                            continue
                        nxt = (sigma + k) / b
                        c = a * C + B * (J - k)
                        assert A * a * initial - B * b * nxt == c
                        assert gcd(A * a, B * b, c) == 1
                        new.append(
                            (nxt, A * a, B * b, c, history + ((a, b),), vertices + (t,))
                        )
            partial = new
        seen = {}
        for t, A, B, C, history, vertices in partial:
            key = (t, history)
            assert seen.setdefault(key, vertices) == vertices
            full_paths += 1

    for d, t in product(range(1, 24), (Fraction(i, 17) for i in range(17))):
        j = int(d * t)
        s = d * t - j
        for r in divisors(d):
            for f in divisors(d):
                R = r // gcd(r, f)
                a = d // (R * f)
                assert a * R * t - (s + j % f) / f == (j - j % f) // f
                assert d % (r * a) == 0
                normalized += 1

    for A, B, a, b in product(range(1, 9), repeat=4):
        for c, k in product(range(5), range(6)):
            c_new = a * c - B * k
            g0 = gcd(A * a, B, c_new)
            assert g0 <= gcd(a, B) * gcd(A, B, c)
            h = gcd(A * a, B * b, c_new) // g0
            assert b % h == 0
            h1 = h // gcd(h, B)
            if h1 > 1:
                d = gcd(h, B)
                branch = (a * c // d * pow(B // d, -1, h1)) % h1
                assert k % h1 == branch
            repeated += 1
    return full_paths, normalized, repeated


def hash_tests():
    primes = (2, 3, 5, 7, 11)
    colors = list(product((0, 1), repeat=len(primes)))
    X = {
        m: [
            prod(2 * red for p, red in zip(primes, color) if m % p == 0)
            for color in colors
        ]
        for m in range(1, 64)
    }
    Y = {
        n: [
            sum(2 * (1 - red) for p, red in zip(primes, color) if n % p == 0)
            for color in colors
        ]
        for n in range(1, 64)
    }
    tests = 0
    for m, n in product(X, Y):
        total = sum(x * y for x, y in zip(X[m], Y[n]))
        assert total == len(colors) * sum(1 for p in primes if n % p == 0 and m % p)
        tests += 1

    for c in (X, Y):
        for row in c.values():
            assert (
                sum(a**4 for a in row) * len(colors)
                <= 9 ** len(primes) * sum(a * a for a in row) ** 2
            )
    return tests


def prime_transfer():
    tested = positive = 0
    for x, y, w in product(range(1, 10), repeat=3):
        g = gcd(x, y, w)
        for b1, b2, b3 in product(divisors(x), divisors(y), divisors(w)):
            X, Y, W = x // b1, y // b2, w // b3
            g1 = gcd(X, Y, W)
            r1, r3 = 3 * b1, 8 * b3
            displacement = abs(w * r1 - x * r3) // gcd(x, w)
            m2 = (3 * W - 8 * X) // g1
            assert abs(m2) * b1 * b3 == displacement * (gcd(x, w) // g) * (g // g1)
            if not displacement:
                continue
            for p in (11, 13, 17):
                assert (displacement % p == 0) == (m2 % p == 0)
                tested += 1
                positive += displacement % p == 0
    assert positive > 0
    return tested, positive


def main():
    print("Transpose and dual pairs", transpose())
    print("Character averages and lifts", character_tests())
    print("Paths, normalization and recurrence", path_tests())
    print("Prime coloring", hash_tests())
    print("Prime transfer, including divisible", prime_transfer())


if __name__ == "__main__":
    main()
