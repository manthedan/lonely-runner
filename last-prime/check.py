"""Finite checks for Predicting the scale at the last lost prime."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd
from random import Random


def ij(gamma, multiplier, state):
    """Recover l from l_0 by local unit multiplication."""
    l = 0
    left = gamma
    for p in (2, 3, 5, 7, 11):
        d = 1
        while left % p == 0:
            d *= p
            left //= p
        if d > 1:
            unit = multiplier
            while unit % p == 0:
                unit //= p
            m = gamma // d
            l += m * pow(m, -1, d) * unit * state
    assert left == 1
    return l % gamma


def disp(x, nx, y, ny):
    return (x * ny - y * nx) // gcd(x, y)


def check_reversal():
    rng = Random(20)
    paired = smaller = third = lower = both = coincident = signs = 0
    for _ in range(3000):
        gamma = rng.choice(
            (
                1,
                2,
                3,
                4,
                5,
                6,
                7,
                9,
                10,
                11,
                14,
                15,
                21,
                25,
                30,
                35,
                36,
                45,
                49,
                55,
                60,
                70,
                105,
                210,
            )
        )
        X = rng.choice((3, 7, 9, 11, 13, 17))
        Y = rng.choice([y for y in range(1, X) if gcd(y, 10 * X) == 1])
        x, y = gamma * X, gamma * Y
        p0, q, R = 2, 5, 7
        size = 3 * rng.choice((1, 11, 13))
        new = p0 * q
        old = rng.choice((-1, 1)) * p0 * R
        state = rng.randrange(gamma)
        P = (-pow(Y, -1, X)) % X
        Q = (1 + P * Y) // X

        def at(m, gamma=gamma, state=state, size=size, P=P, X=X, Q=Q, Y=Y, x=x, y=y):
            l = ij(gamma, m, state)
            j = m * size
            nx = P * j + X * l
            ny = Q * j + Y * l
            assert disp(x, nx, y, ny) == j
            return nx, ny

        nx, ny = at(new)
        if gamma % q == 0 and nx % q == 0:
            assert ny % q == 0
            continue
        ox, oy = at(old)
        choices = []
        for f in (2, 3, 5, 6, 10, 15, 30):
            for u in range(1, 13):
                if gamma % u or u % R == 0:
                    continue
                c = u * f
                for _ in range(3):
                    b = rng.randrange(1, 101)
                    zprime = (
                        (-b * Y * pow(f, -1, X)) % X
                        if gcd(f, X) == 1
                        else rng.randrange(X)
                    )
                    zprime += rng.randrange(1, 4) * X
                    if gcd(zprime, u) > 1:
                        continue
                    z = gamma // u * zprime
                    a = -(b * y + c * z) // x
                    if (
                        a * x + b * y + c * z
                        or (a * nx + b * ny) % c
                        or gcd(a, b, c) > 1
                    ):
                        continue
                    nz = -(a * nx + b * ny) // c
                    d = gcd(size * new, disp(x, nx, z, nz), disp(y, ny, z, nz))
                    assert size * new == f * d
                    prime = max(r for r in (2, 3, 5) if f % r == 0)
                    if prime < q:
                        assert q > prime and u % q
                    choices.append((prime, z, nz, u, a, b, c))
        if not {p0, q} <= {t[0] for t in choices}:
            continue
        paired += 1
        slopes = defaultdict(list)
        for p, z, nz, u, a, b, c in choices:
            k = gcd(a, b)
            f = c // u
            slopes[(a // k, b // k)].append((p, z, u, f, k))
            if p == q:
                continue
            smaller += 1
            lower += u > 1
            third += p != p0
            both += u > 1 and p != p0
            signs += old < 0
            assert (a * ox + b * oy) % c == 0
            oz = -(a * ox + b * oy) // c
            for w, n, o in ((x, nx, ox), (y, ny, oy)):
                assert new * disp(w, o, z, oz) == old * disp(w, n, z, nz)
        for (a0, b0), row in slopes.items():
            for (p, z, u, f, k), (p2, z2, u2, f2, k2) in combinations(row, 2):
                if p == p2:
                    continue
                coincident += 1
                assert z * u * f * k2 == z2 * u2 * f2 * k
                assert z // gcd(gamma, z) * f == k * abs(a0 * X + b0 * Y)
    assert min(paired, smaller, third, lower, both, coincident, signs) > 0
    print(
        "states, reversed, third prime, lower, both, coincidences, negative",
        paired,
        smaller,
        third,
        lower,
        both,
        coincident,
        signs,
    )


def check_budget():
    widths = ratios = rounds = 0
    for p, q in combinations((2, 3, 5, 7, 11, 13, 17, 19), 2):
        for power in range(24, 240):
            for lead in (1, 3, 5, 7, 9):
                lam = Fraction(1, 8)
                Z = lead * 2**power
                rho = Fraction(p * q, Z)
                m = (Z // (8 * p * q)).bit_length() - 1
                window = Fraction(1, 2**m)
                assert rho / lam <= window < 2 * rho / lam
                assert power // 3 <= m <= power + 4
                jacobian = Fraction(1, window**2) * rho
                assert lam**2 / 4 < jacobian * rho <= lam**2
                widths += 1
                for fraction in (lam, Fraction(1, 2), 1, 2):
                    assert window * fraction / rho <= 4 / lam
                    ratios += 1
    for h in (7, 13, 35, 71):
        for b in range(4, 15):
            total = (
                sum(
                    (Fraction(1, m * b) for m in range(2**b // h, 2 ** (b + 1) // h)),
                    Fraction(),
                )
                if 2**b // h >= 2
                else None
            )
            if total is not None:
                assert total <= Fraction(1, b)
                rounds += 1
    assert rounds > 0
    print("widths, inverse errors, harmonic sums", widths, ratios, rounds)


if __name__ == "__main__":
    check_reversal()
    check_budget()
