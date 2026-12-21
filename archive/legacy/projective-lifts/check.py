"""Finite identities from the projective moment and prime lifts.

Python 3.10+. All checks use exact integers, including the root-of-unity
identities verified by polynomial division.
"""

from functools import cache
from itertools import permutations, product
from math import gcd


def divide(poly, divisor):
    """Divide polynomials in ascending order by a monic divisor."""
    assert divisor[-1] == 1
    rem = list(poly)
    quot = [0] * (len(rem) - len(divisor) + 1)
    for i in reversed(range(len(quot))):
        a = rem[i + len(divisor) - 1]
        quot[i] = a
        for j, b in enumerate(divisor):
            rem[i + j] -= a * b
    assert not any(rem)
    return tuple(quot)


@cache
def cyclo(q):
    out = [-1] + [0] * (q - 1) + [1]
    for d in range(1, q):
        if q % d == 0:
            out = divide(out, cyclo(d))
    return tuple(out)


def test(p, x, y):
    """A bounded-on-this-modulus integral weight centered in each x-fiber."""
    if x % p == 0:
        return 0
    slope = y * pow(x, -1, p) % p
    return 2 * slope - (p - 1)


def fourier_and_lines():
    freqs = line_checks = 0
    systems = [(2,), (3,), (5,), (7,), (11,), (2, 3), (2, 5), (3, 5), (3, 7), (2, 3, 5)]
    for primes in systems:
        q = 1
        for p in primes:
            q *= p

        residues = list(product(range(q), repeat=2))
        values = {}
        for x, y in residues:
            f = 1
            for p in primes:
                f *= test(p, x, y)
            values[x, y] = f
        for a, b in residues:
            hist = [0] * q
            for (x, y), f in values.items():
                hist[(-a * x - b * y) % q] += f
            hist[0] -= q * values[-b % q, a]
            divide(hist, cyclo(q))
            freqs += 1
            if gcd(a, b) == 1:
                for n in range(q):
                    assert (
                        values[a * n % q, b * n % q] == (gcd(n, q) == 1) * values[a, b]
                    )
                    line_checks += 1
    print("Fourier frequencies", freqs, "line weights", line_checks)


def dual_norm():
    count = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        if a * d == b * c:
            continue
        for u, v in product(range(-4, 5), repeat=2):
            x, y = a * u + c * v, b * u + d * v
            lhs = (a * d - b * c) ** 2 * (u * u + v * v)
            rhs = (-a * y + b * x) ** 2 + (-c * y + d * x) ** 2
            assert lhs == rhs
            count += 1
    print("Dual norms", count)


def repeated_tuples():
    """Compare distinct-index expansion to signed cycle formula."""
    from math import prod

    count = 0
    for size in range(1, 8):
        for n in (2, 4, 6):
            f = [
                [((i + 1) * (j + 3) + j * j + 1) % 7 - 3 for j in range(size)]
                for i in range(n)
            ]
            direct = sum(
                prod(f[i][j] for i, j in enumerate(p))
                for p in permutations(range(size), n)
            )

            via_cycles = 0
            for perm in permutations(range(n)):
                seen = set()
                value = 1
                for i in range(n):
                    if i in seen:
                        continue
                    cycle = []
                    while i not in seen:
                        seen.add(i)
                        cycle.append(i)
                        i = perm[i]
                    value *= (-1) ** (len(cycle) - 1)
                    value *= sum(prod(f[j][k] for j in cycle) for k in range(size))
                via_cycles += value
                count += 1
            assert direct == via_cycles
    print("Signed cycle contributions", count)


def lifts():
    tests = exceptional = multiples = 0
    for p in (2, 3, 5, 7, 11, 13):
        for v in range(1, 31):
            if v % p == 0:
                continue
            for a, j in product(range(p), repeat=2):
                # Fourier transform in m mod p of 1_{p∤m} e(j v m/p)
                hist = [0] * p
                for m in range(1, p):
                    hist[(j * v + a) * m % p] += 1
                hist[0] -= p * int((a + j * v) % p == 0) - 1
                divide(hist, cyclo(p))
                tests += 1
        for q, b in product(range(1, 20), range(-7, 8)):
            if gcd(q, b) != 1:
                continue
            active = set()
            for n in range(1, 26):
                v, a = n * q, n * b
                if v % p:
                    active.update(j for j in range(p) if (a + j * v) % p == 0)
            assert len(active) == int(q % p != 0)
            if active:
                assert active == {-b * pow(q, -1, p) % p}
            exceptional += 1

    for v, w in product(range(1, 90), repeat=2):
        possible = {q for q in range(1, min(v, w) + 1) if v % q == w % q == 0}
        assert max(possible) == gcd(v, w)
        multiples += len(possible)
    print(
        "Lift transforms",
        tests,
        "exceptional residues",
        exceptional,
        "common divisors",
        multiples,
    )


if __name__ == "__main__":
    fourier_and_lines()
    dual_norm()
    repeated_tuples()
    lifts()
