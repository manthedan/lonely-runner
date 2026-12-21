"""Exact arithmetic checks for the projections and the central correction."""

from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import gcd

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


@cache
def divisors(q):
    return tuple(i for i in range(1, q + 1) if q % i == 0)


@cache
def units(q):
    return tuple(i for i in range(q) if gcd(i, q) == 1)


@cache
def mobius(q):
    if q == 1:
        return 1
    return -sum(mobius(i) for i in divisors(q)[:-1])


def quotient(f, g):
    """Exact division of monic integer polynomials, constant term first."""
    z = [0] * (len(f) - len(g) + 1)
    f = list(f)
    for k in reversed(range(len(z))):
        z[k] = f[k + len(g) - 1]
        for i, b in enumerate(g):
            f[k + i] -= z[k] * b
    assert not any(f)
    return z


@cache
def cyclotomic(q):
    f = [-1] + [0] * (q - 1) + [1]
    for d in divisors(q)[:-1]:
        f = quotient(f, cyclotomic(d))
    assert len(f) == 1 + len(units(q)) and f[-1] == 1
    return tuple(f)


def zero_at_root(q, f):
    """Evaluate an integer combination of q-th roots without rounding."""
    p = cyclotomic(q)
    f = list(f)
    for k in reversed(range(len(f) - len(p) + 1)):
        c = f[k + len(p) - 1]
        if c:
            for i, b in enumerate(p):
                f[k + i] -= c * b
    assert not any(f)


def projections():
    tested = first = higher = 0
    for q in range(1, 43):
        for r in divisors(q):
            d = q // r
            for b in units(r):
                lifts = [a for a in units(q) if a % r == b]
                for m in range(q):
                    # This includes all unit translates of the physical label.
                    actual = [0] * q
                    for a in lifts:
                        actual[(m * a) % q] += 1
                    f = actual.copy()
                    for ell in divisors(d):
                        j = d // ell
                        if gcd(ell, r) == 1 and m % j == 0:
                            w = m * ell * b * pow(ell, -1, r)
                            f[w % q] -= j * mobius(ell)
                    zero_at_root(q, f)
                    tested += 1

                    for p in divisors(d):
                        if len(divisors(p)) != 2 or r % p == 0 or m % p == 0:
                            continue
                        # Conditional projection of the nonmultiple term.
                        e = q // p
                        if e % p == 0:
                            zero_at_root(q, actual)
                            higher += 1
                            continue
                        f = actual.copy()
                        for a in units(e):
                            if a % r == b:
                                f[(m * p * pow(p, -1, e) * a) % q] += 1
                        zero_at_root(q, f)
                        first += 1
    return tested, first, higher


def signs():
    tested = 0
    ps = (2, 3, 5)
    for a, b, c in product(range(1, 13), repeat=3):
        total = 0
        for bits in product((-1, 1), repeat=2 * len(ps)):
            e, z = bits[: len(ps)], bits[len(ps) :]
            x = sum(v for p, v in zip(ps, e) if a % p == 0)
            y = sum(v for p, v in zip(ps, z) if b % p == 0)
            w = sum(i * j for p, i, j in zip(ps, e, z) if c % p == 0)
            total += x * y * w
        expected = sum(gcd(a, b, c) % p == 0 for p in ps)
        assert total == expected * (1 << (2 * len(ps)))
        tested += 1
    return tested


def centers():
    tested = exceptional = 0
    systems = Counter()
    for x, y, z in combinations_with_replacement(range(1, 21), 3):
        if gcd(x, y, z) != 1:
            continue
        # The coefficient at position one is the fixed divisor when present.
        for a, b, c in sorted(set(permutations((x, y, z)))):
            d = gcd(b, c)
            for mode, factors, mandatory in (
                ("ordinary", (2, 3, 5), 1),
                ("fixed", (d, 3, 5), d),
                ("signed", (2, 6, 10), 2),
            ):
                w = [i * j for i, j in zip((a, b, c), factors)]
                g = gcd(*w)
                assert g % mandatory == 0
                p = (2, 3, 5) if mode == "ordinary" else (1, 3, 5)
                extra = g // mandatory
                for i, prime in enumerate(p):
                    if prime > 1 and extra % prime == 0:
                        assert all(
                            v % prime == 0 for k, v in enumerate((a, b, c)) if k != i
                        )
                        extra //= prime
                assert extra == 1
                exceptional += g != mandatory
                systems[mode] += 1
                for k in range(3):
                    i, j = (k + 1) % 3, (k + 2) % 3
                    q = gcd(w[i], w[j])
                    if all(gcd(v, 30) == 1 for v in (a, b, c)):
                        assert g == mandatory
                        pair = gcd((a, b, c)[i], (a, b, c)[j])
                        if mode == "fixed" and k == 0:
                            pair = 1
                        assert q // g == pair
                    for n in (1, 2, 5, 30, q // g):
                        root_sum(q, (w[k] * n) % q)
                        assert (n % (q // g) == 0) == (n * w[k] % q == 0)
                        tested += 1
    return systems, exceptional, tested


@cache
def root_sum(q, m):
    f = [0] * q
    for d in divisors(q):
        for a in units(d):
            f[(q // d * a * m) % q] += 1
    if m == 0:
        f[0] -= q
    zero_at_root(q, f)


if __name__ == "__main__":
    n, f, h = projections()
    print(f"Projections {n}, prime first powers {f}, higher powers {h}")
    print("Signed products", signs())
    c, x, n = centers()
    print(f"Central label triples per mode {c['fixed']}, extra gcds {x}")
    assert len(set(c.values())) == 1
    print("Exact third-coordinate progressions", n)
