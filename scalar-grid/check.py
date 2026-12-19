"""Finite arithmetic checks for the scalar grid argument."""

from collections import Counter, defaultdict
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check_denominators():
    counts = Counter()
    for a in range(1, 16):
        for d in range(1, 32):
            for b in range(d):
                if gcd(b, d) != 1:
                    continue
                for j in range(a):
                    full = b + j * d
                    g = gcd(full, a * d)
                    c, q = full // g, a * d // g
                    assert gcd(c, q) == 1
                    assert q // gcd(q, a) == d
                    assert a * c * d == q * full
                    counts["lifts"] += 1
                    for s in range(1, 28):
                        for n in range(1, 12):
                            assert (s * n % d == 0) == (s * a * n % q == 0)
                            counts["central terms"] += 1
    for s in range(1, 28):
        for q in range(1, 28):
            for z in range(q):
                if gcd(z, q) != 1:
                    continue
                d = (s * q) // gcd(s * q, z)
                for n in range(1, 40):
                    assert (n % q == 0) == (s * n % d == 0)
                    counts["lattice divisibilities"] += 1
    return counts


def check_prime():
    counts = Counter()
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        groups = defaultdict(list)
        for E in range(1, 201):
            J = E // gcd(E, p)
            groups[J].append(E)
            assert lcm(E, p) == J * p
            for n in range(1, 56):
                assert (n % J == 0) == (p * n % E == 0)
                counts["shortened terms"] += 1
        assert max(map(len, groups.values())) <= 2
        for n in range(1, 101):
            assert sorted(
                e for J, terms in groups.items() if n % J == 0 for e in terms
            ) == [e for e in range(1, 201) if p * n % e == 0]
            counts["coefficient supports"] += 1
    return counts


def check_correction():
    counts = Counter()
    for r in range(1, 201):
        for t in range(1, r + 1):
            if r % t or gcd(t, r // t) != 1:
                continue
            inv_t = pow(t, -1, r // t)
            for a in range(1, 47):
                if gcd(a, r) != 1:
                    continue
                inv_a = pow(a, -1, r)
                numerator = a * t * inv_a * inv_t - 1
                assert numerator % (r // t) == 0
                assert (a * t) % ((a * r) // gcd(numerator, a * r)) == 0
                counts["rational corrections"] += 1
    return counts


def check_exponents():
    # All exponents measured in units of 1/500.
    counts = Counter()
    for eta in range(5):
        for gamma in range(6):
            limit = 3 * eta + gamma
            for z in range(limit + 1):
                for k in range(limit + 1):
                    for v in range(k, limit + 1):
                        for b in range(2 * limit + 1):
                            if 2 * (z - k + 2 * v) + b > 2 * limit:
                                continue
                            jmin = 500 - b - gamma - 2 * eta
                            assert jmin >= 500 - 8 * eta - 3 * gamma
                            assert jmin - z + k >= 500 - 11 * eta - 4 * gamma
                            jmax = 500 + eta - z - v
                            assert jmax - z + k <= 500 + eta - z
                            counts["constant conductor"] += 1
    for gamma in range(11):
        for p in range(201):
            for f in range(51):
                gain = p + f - gamma
                for sigma in range(-12, 2 * p + 1):
                    if gain <= 0:
                        allowed = sigma >= gain
                    else:
                        # Among C>=3*gain the angular upper bound is
                        # largest at C=3*gain. Use sigma'<=sigma.
                        allowed = sigma > 0 and 4 * gain <= 3 * sigma - 3 * gain
                    if allowed:
                        assert p + f <= 7 * gamma
                        assert 3 * p - sigma <= 22 * gamma
                        counts["other conductors"] += 1
    return counts


if __name__ == "__main__":
    counts = Counter()
    for check in check_denominators, check_prime, check_correction, check_exponents:
        counts.update(check())
    for name, count in counts.items():
        print(f"{name}: {count:,}")
