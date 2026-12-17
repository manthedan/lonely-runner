"""Exact finite checks for the polynomial height preprint, using only the standard library.

None of the checks below establishes an asymptotic assertion.
"""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product
from math import ceil, comb, floor, gcd, lcm, prod


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d != n)


def supported_part(a, b):
    """The part of a at primes of b, denoted by t_b in §3."""
    part = 1
    while (g := gcd(a, b)) > 1:
        a //= g
        part *= g
    return part


def check_projection():
    """Sum over all remaining scalar residues and compare with the grid formula."""
    tests = 0
    for a, d in product(range(1, 13), range(2, 10)):
        if gcd(a, d) != 1:
            continue
        for b in (1, 2, 3, 5, 6):
            t = supported_part(a, b)
            q = d * b
            # A new bit can be required at a label precisely when t divides k.
            for k in range(-2 * a, 2 * a + 1):
                hits = [(a * y + k) // d for y in range(q) if (a * y + k) % d == 0]
                assert len(hits) == b
                assert sum(label % (b * t) == 0 for label in hits) == (k % t == 0)
            for h in divisors(q):
                for z in range(h):
                    for x, c, n in ((F(1, 13), 3, 11), (F(-9, 17), 1, 41)):
                        # A signed weight depending only on the gcd.
                        direct = 0
                        for y in range(z, q, h):
                            phase = F(a, d) * (x + y)
                            label = round(phase)
                            if abs(phase - label) * n <= c and label % (b * t) == 0:
                                direct += gcd(label, a) - 2
                        center = F(a // t, h) * (x + z)
                        width = F(c * d, h * n * t)
                        projected = sum(
                            gcd(t * k, a) - 2
                            for k in range(
                                ceil(center - width), floor(center + width) + 1
                            )
                        )
                        assert direct == projected
                        tests += 1
    print(f"Projection with extra digits agrees on {tests} residue and weight tests.")


def check_masks():
    """Compare the divisibility masks with sorting the actual lifted centers."""
    rows = sorted(
        (F(a, d), a, d) for d in (2, 3, 4, 6) for a in range(1, 10) if gcd(a, d) == 1
    )
    period = lcm(*(d for _, _, d in rows))
    tests = 0
    radius = F(3, 13)
    cuts = {F(0), F(period)}
    for v, _, _ in rows:
        for k in range(int(v * period) + 1):
            for sign in (-1, 1):
                cuts.add(((k + sign * radius) / v) % period)
    for left, right in pairwise(sorted(cuts)):
        w = (left + right) / 2
        y = floor(w)
        previous = set()
        previous_same = set()
        for i, (v, a, d) in enumerate(rows):
            label = round(v * w)
            if abs(v * w - label) > radius:
                continue
            z = F(d * label - a * y, a)
            full = basic = True
            for _, a2, d2 in rows[:i]:
                if label % (a * d2 // gcd(a * d2, a2 * d)) == 0:
                    full = False
                    if d2 == d:
                        basic = False
            assert full == (z not in previous)
            assert basic == ((z, d) not in previous_same)
            assert gcd(label, a) == gcd(d * label - a * y, a)
            previous.add(z)
            previous_same.add((z, d))
            tests += 1
    print(f"Center grouping agrees with the two masks on {tests} active labels.")


def check_extended_pair():
    """Integrate distinct-center overlaps in the extension of §7, with subgrids."""
    rows = [(a, d) for a in range(1, 8) for d in range(2, 7) if gcd(a, d) == 1]
    tests = 0
    c, n = 3, 13
    for (a, d), (a2, d2) in combinations(rows, 2):
        for h in divisors(gcd(d, d2)):
            for b in (1, 2, 3):
                # Restrict the first grid to labels divisible by b.
                period = lcm(b * d, h)
                step1, step2 = F(b * d, a), F(h, a2)
                r1, r2 = F(c * d, n * a), F(c * d2, n * a2)
                total = 0
                for i in range(int(period / step1)):
                    x = i * step1
                    for j in range(
                        ceil((x - r1 - r2) / step2), floor((x + r1 + r2) / step2) + 1
                    ):
                        y = j * step2
                        if x != y:
                            total += max(0, min(x + r1, y + r2) - max(x - r1, y - r2))
                assert total * F(h, d2 * period) <= F(2 * c, n) ** 2 / b
                tests += 1
    print(f"Distinct-center integral bound holds on {tests} projected grid pairs.")


def check_prior_moduli():
    """Test the gcd inversion and the extra factor b of §4."""
    tests = 0
    for q in range(1, 121):
        for m in range(1, 81):
            for q0 in divisors(q):
                weight = sum(mobius(z) for z in divisors(q // q0) if m % (q0 * z) == 0)
                assert weight == (gcd(m, q) == q0)
            q0 = gcd(m, q)
            for b in (1, 2, 3, 6, 10, 30):
                assert gcd(m * b, q) == gcd(q0 * b, q)
                tests += 1
    print(f"Prior-modulus identities agree on {tests} triples.")


def check_copied_primes():
    """Enumerate the third-row projection with fresh and shared digits of §7."""
    # In positions one and two m equals 2 and 4, respectively, and both
    # rare factors are 5. The second row therefore uses a private 5-digit.
    # Both extra factors are 3. The exposed common digits still include
    # the entire product modulus Q, even at the prime copied by row two.
    prior = ((2, 5, 3), (4, 5, 3))
    q = prod(m * rare * b for m, rare, b in prior)
    tests = 0
    for m, rare, copied, b, a in (
        (9, 35, 5, 2, 2),
        (25, 7, 1, 2, 6),
        (16, 25, 25, 3, 3),
    ):
        d = m * rare
        h = gcd(m * b, q)
        t = supported_part(a, b)
        shared = d * b // copied
        assert gcd(a, d) == gcd(copied, shared) == 1
        assert gcd(shared, q) == h
        lift = lcm(q, d * b)
        # Enumerate the original y and reassign the indicated prime power.
        # The scaled phase radius below is 3/13.
        x = F(7, 19)
        direct = [0] * q
        values = []
        for w in range(d * b):
            phase = F(a, d) * (w + x)
            label = round(phase)
            active = 13 * abs(phase - label) <= 3 and label % (b * t) == 0
            values.append((gcd(a, label) - 1) * active)
        for y in range(lift):
            for fresh in range(copied):
                w = (y + fresh * shared) % (d * b)
                direct[y % q] += values[w]
        assert sum(direct) > 0
        for z, amount in enumerate(direct):
            center = F(a // t, h) * (x + z)
            width = F(3 * d, 13 * h * t)
            terms = sum(
                gcd(t * k, a) - 1
                for k in range(ceil(center - width), floor(center + width) + 1)
            )
            assert F(amount * q, copied * lift) == F(h * terms, d * b)
            tests += 1
    print(f"Third-row projection after prime copying agrees on {tests} residues.")


def check_expansions():
    """Test all three-bit weight functions with values zero or one, and Bonferroni."""
    tests = 0
    for truth in product((0, 1), repeat=8):
        coeff = list(truth)
        for bit in (1, 2, 4):
            for mask in range(8):
                if mask & bit:
                    coeff[mask] -= coeff[mask ^ bit]
        for y in range(8):
            for k in range(4):
                val = sum(
                    coeff[s] for s in range(8) if s & y == s and s.bit_count() <= k
                )
                bound = (1 + 3 ** (k + 1)) * comb(y.bit_count(), k + 1)
                assert 0 <= val + bound - truth[y] <= 2 * bound
                tests += 1
    for x in range(25):
        for k in range(0, 16, 2):
            for active in range(min(k, x) + 1):
                rest = x - active
                value = sum((-1) ** j * comb(rest, j) for j in range(k + 1))
                assert 0 <= value - (rest == 0) <= comb(rest, k + 1)
                tests += 1
            assert comb(x, k + 1) >= (x > k)
    print(f"Small-digit and band majorants pass {tests} pointwise checks.")


def check_displacement():
    """Exact final bounds in displacement.md, including the tail recurrence."""
    for b in range(100):
        assert b * (b - 1) >= 4 * b - 4 - 2 * (b not in (1, 4))
        for c in range(100):
            assert b <= b * (b - 1) // 2 + b * c + (abs(b - c) not in (0, 3))

    delta, eps, k, L = F(1, 10**12), F(1, 500), 16, 1000
    R, z = 2**k, F(1, 15)
    G = F(1, 30)
    for _ in range(k):
        G = (7 * G + 3 * delta) / 8
    assert G <= F(7, 8) ** k / 30 + 3 * delta
    b = 2 * eps + 2 * (F(7, 8) ** k / 30 + 3 * delta)
    charge = 2 * delta * max(R * (10 / eps + 8), 2 * L * (10 + 8 * R))
    assert b < F(12, 1000)
    assert charge < F(21, 10000)
    assert z - delta - b > F(54, 1000)
    assert 3 * z * z / 2 + F(6, L) + charge + 2 * b + 2 * delta < F(39, 1000)
    print("Displacement inequalities and finite constants agree.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_projection()
    check_masks()
    check_extended_pair()
    check_prior_moduli()
    check_copied_primes()
    check_expansions()
    check_displacement()
