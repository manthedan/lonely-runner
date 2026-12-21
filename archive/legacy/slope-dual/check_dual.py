"""Exact checks for the displacement lifts, primal map and dual pullback."""

from fractions import Fraction as F
from math import gcd
from random import Random


def divisors(n):
    return [a for a in range(1, n + 1) if n % a == 0]


def split(displacement, common):
    remaining = displacement
    while (part := gcd(remaining, common)) > 1:
        remaining //= part
    return displacement // remaining, remaining


def coordinates(ambient, shifted, factor, i, vertical):
    return tuple(a - factor * t * vertical for a, t in zip(i, shifted)) + (
        vertical / ambient,
    )


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def check():
    rng = Random(1907)
    systems = lifts = nonunit = maps = 0
    for a in range(2, 24):
        for c in range(1, a):
            if gcd(a, c) > 1:
                continue
            for r in range(1, 12):
                v, w = a * r, c * r
                for D in range(1, 30):
                    P, E = split(D, r)
                    assert P * E == D and gcd(r, E) == 1
                    src = [s for s in range(v) if (c * s - P) % a == 0]
                    dst = [m for m in range(v) if (c * m - D) % a == 0]
                    assert len(src) == len(dst) == r
                    assert sorted(E * s % v for s in src) == dst
                    for m in dst:
                        n = (c * m - D) // a
                        assert w * m - v * n == r * D
                    systems += 1
                    lifts += r
                    nonunit += gcd(E, a) != 1
                    if rng.randrange(3):
                        continue
                    s = rng.choice(src)
                    theta = F(s, v)
                    U = F(a, P)
                    q, N = rng.randint(1, 10), rng.randint(2, 100)
                    shear = F(rng.randint(-5, 5), q * N * v)
                    t = E * theta + shear
                    scale = F(D * q * N, a)
                    b = tuple(rng.randint(-50, 50) for _ in range(3))
                    j = tuple(rng.randint(-50, 50) for _ in range(3))
                    z = dot(j, b)
                    n = rng.randint(-20, 20)
                    u = tuple(rng.randint(-50, 50) for _ in range(3))
                    ell = rng.randint(1, 80)
                    nu = coordinates(F(q * N), b, t, u, ell)
                    for e in divisors(E):
                        last = U / e * (z * e * theta - n)
                        actual_last = scale * last + q * N * z * shear
                        assert actual_last == q * N * (z * t - (E // e) * n)
                        x = s * e * z - n * v
                        assert x == r * P * e * last
                        assert (P * e * z - c * x) % a == 0
                        A = (P * e * z - c * x) // a
                        assert r * P * e * z == A * v + x * w
                        y = (E // e) * ell
                        nu_old = coordinates(U / e, b, e * theta, u, y)
                        shear_pull = tuple(
                            zeta + ell * shear * bi for zeta, bi in zip(nu[:-1], b)
                        ) + (scale * nu[-1],)
                        assert shear_pull == nu_old
                        assert nu_old[-1] == E * ell / U
                        assert (
                            dot(nu, j + (actual_last,))
                            == dot(nu_old, j + (last,))
                            == dot(u, j) - y * n
                        )
                        maps += 1
    print(
        f"dual lifts {systems:,} systems {lifts:,} lifts {nonunit:,} nonunit multipliers {maps:,} exact primal and transpose maps"
    )


if __name__ == "__main__":
    check()
