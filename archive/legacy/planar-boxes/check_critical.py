"""Exact finite checks for the determinant comparison and its power savings."""

from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def smooth(z, m):
    """Split off all prime powers of |z| supported on m."""
    j = abs(z)
    while (d := gcd(j, m)) > 1:
        j //= d
    return abs(z) // j, j


def phase(m, t, z, C, p, q):
    """Check the CRT factorization including the two third-row phases."""
    assert gcd(t, z) == 1 and (C - t * p - z * q) % m == 0
    G = (C - t * p - z * q) // m
    z0, j = smooth(z, m)
    a = F(G * pow(t, -1, abs(z)), abs(z)) % 1
    b = (
        F(G * pow(t * j, -1, z0), z0)
        + F(C * pow(m * z0 * t, -1, j), j)
        - F(p * pow(m * z0, -1, j), j)
    )
    assert a == b % 1
    return a


def determinant_trial(m, a2, d, a3, e, a0, c, bounds):
    """Use basis coordinates (m,0), (a2,d), (a3,e), target (a0,c)."""
    minor = a2 * e - a3 * d
    assert d and e and minor
    D = gcd(d, e)
    index = gcd(m * D, minor)
    member = gcd(index, m * c, a2 * c - a0 * d, a3 * c - a0 * e) == index
    (l1, u1), (l2, u2), (l3, u3) = bounds
    direct = set()
    for y, z3 in product(range(l2, u2 + 1), range(l3, u3 + 1)):
        x, remainder = divmod(a0 - a2 * y - a3 * z3, m)
        if not remainder and l1 <= x <= u1 and d * y + e * z3 == c:
            direct.add(y)
    if c % D:
        assert not member and not direct
        return 0, 0, 0
    t, z, C = d // D, e // D, c // D
    x_limits = sorted(F(a0 * e - a3 * c - x * m * e, minor) for x in (l1, u1))
    z_limits = sorted(F(c - e * z3, d) for z3 in (l3, u3))
    lower = max(l2, x_limits[0], z_limits[0])
    upper = min(u2, x_limits[1], z_limits[1])
    length = max(F(), F(upper - lower))
    count = 0
    predicted = set()
    for p, q in product(range(m), repeat=2):
        if (C - p * t - q * z) % m or (a0 - p * a2 - q * a3) % m:
            continue
        count += 1
        xi = phase(m, t, z, C, p, q)
        local = {
            y
            for y in range(l2, u2 + 1)
            if lower <= y <= upper and F(y - p, m * abs(z)) % 1 == xi
        }
        assert abs(len(local) - length / (m * abs(z))) <= 1
        assert not predicted.intersection(local)
        predicted.update(local)
    assert count == (index // D if member else 0)
    assert predicted == direct
    assert count * length / (m * abs(z)) == member * index * length / (m * abs(e))
    return count, int(member), len(direct)


def check_determinants():
    tested = residues = members = solutions = 0
    rng = Random(223344)
    for m in range(1, 14):
        for _ in range(2000):
            a2, a3, a0 = (rng.randint(-15, 15) for _ in range(3))
            d, e = (rng.randint(-24, 24) for _ in range(2))
            c = rng.randint(-40, 40)
            if not (d and e and c and a2 * e != a3 * d):
                continue
            bounds = [
                sorted((rng.randint(-5, 5), rng.randint(-5, 5))) for _ in range(3)
            ]
            r, h, s = determinant_trial(m, a2, d, a3, e, a0, c, bounds)
            tested += 1
            residues += r
            members += h
            solutions += s
    print(
        f"determinants {tested}, residues {residues}, members {members}, hits {solutions}"
    )


def check_phases():
    tested = mixed = negative = 0
    for m in (1, 2, 4, 6, 10, 12, 30):
        for t, z in product(range(-48, 49), repeat=2):
            if not t or not z or gcd(t, z) > 1:
                continue
            z0, j = smooth(z, m)
            p, q = (3 * t + 17) % m, (5 * z - 8) % m
            C = t * p + z * q + m * (t + z + 19)
            xi = phase(m, t, z, C, p, q)
            new_t = t + m * z0 * j * (1 if t > 0 else -1)
            assert phase(m, new_t, z, C, p, q) == xi
            assert gcd(j, m * z0 * abs(t)) == 1
            mixed += int(z0 > 1 and j > 1)
            negative += int(t < 0 or z < 0)
            tested += 1
    print(
        f"phase identities {tested}, mixed CRT {mixed}, at least one negative {negative}"
    )


def check_powers():
    kap, rho, tau, beta = map(F, (".0001", ".00000001", ".001", ".005"))
    kappa_height = 1 + kap
    r_loss = (1 + kap) * rho
    main = F(".0006")
    assert (1 + kap) * F(".0005") < main
    assert 200 * rho < F(".0005")
    assert tau - 2 * rho - kap > main
    assert beta - kap - tau - 3 * r_loss > F(".003")
    assert beta / 2 - kap > main
    mt_lower = F("1.9979")
    assert 2 - 2 * tau - 2 * r_loss > mt_lower
    theta = 1 + kappa_height + beta
    assert (theta - mt_lower) / 2 < F(".004")
    mt_upper, size = 2 + tau, 1 + tau
    bound = max(
        (F(7, 20) + kap) * mt_upper + size / 4,
        (F(3, 8) + kap) * mt_upper + size / 8,
    )
    assert bound < F(".952")
    assert 1 + 2 * rho + F(".004") + F(".952") < F("1.96")
    assert F("1.96") + 4 * beta + 2 * tau + kap < 2 - main
    print("power margins pass")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check_determinants()
    check_phases()
    check_powers()
