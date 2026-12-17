"""Finite sanity checks for the progression preprint. Run with python3 -IB check.py.

The checks cover the singular local tilt over Z/p^2 at p=2,3, including
its change-of-variables density. They also check the kernel-line factor,
primitive preimage counts and distinct-center overlaps. They do not verify
the limiting arguments.
"""

from collections import Counter
from itertools import product


def invertible_pairs(p):
    return {(x, y) for x, y in product(range(p), repeat=2) if x or y}


def local_check(p):
    q = p * p
    # Iterate the first two horizontal rows [pa b | e], [pc d | f].
    # Their cross product is the last inverse column when det=1.
    # Solve for the bottom left entry using its unit cofactor.
    by_top = Counter()
    by_inverse = Counter()
    matrices = []
    for a, c in product(range(p), repeat=2):
        for b, d, e, f in product(range(q), repeat=4):
            if (a * d - b * c) % p == 0:
                continue
            v1, v2, delta = (
                (b * f - e * d) % q,
                (p * c * e - p * a * f) % q,
                p * (a * d - b * c) % q,
            )
            if v1 % p == 0:
                continue
            inv = pow(v1, -1, q)
            for y, z in product(range(q), repeat=2):
                x = (1 - y * v2 - z * delta) * inv % q
                assert x % p
                assert (v1 * x + v2 * y + delta * z) % q == 1
                # Last row of inverse is cross product of the FIRST TWO
                # COLUMNS, whereas the expansion above used the first two rows.
                w1 = (p * c * y - d * x) % q
                w2 = (b * x - p * a * y) % q
                assert w1 % p or w2 % p
                assert (w1 * p * a + w2 * p * c + delta * x) % q == 0
                assert (w1 * b + w2 * d + delta * y) % q == 0
                assert (w1 * e + w2 * f + delta * z) % q == 1
                by_top[a, b % p, c, d % p] += 1
                by_inverse[w1, w2] += 1
                # One representative per first-two-column block suffices
                # for the horizontal congruence kernel checked below.
                if y == z == 0:
                    matrices.append((p * a, b, p * c, d))
    assert len(by_top) == (p * p - 1) * (p * p - p)
    assert len(set(by_top.values())) == 1
    assert set(by_inverse) == {
        (a, b) for a, b in product(range(q), repeat=2) if a % p or b % p
    }
    assert len(set(by_inverse.values())) == 1

    # Mod p the exceptional horizontal block kills exactly the first axis.
    # Every other primitive input has uniform primitive output mod p.
    for a, b in invertible_pairs(p):
        outputs = Counter(
            ((A * a + B * b) % p, (C * a + D * b) % p) for A, B, C, D in matrices
        )
        assert set(outputs) == (invertible_pairs(p) if b else {(0, 0)})
        assert len(set(outputs.values())) == 1

    # Change of variables at denominator one. The pushforward from
    # horizontal columns at fixed vertical n has local density
    # p Pr(w.u=n mod p) for a uniform primitive inverse row w.
    prim = invertible_pairs(p)
    for n in range(p):
        shifted = Counter()
        for a, b, c, d, e, f in product(range(p), repeat=6):
            if (a * d - b * c) % p == 0 or (b * f - e * d) % p == 0:
                continue
            for y in range(p):
                shifted[(b * y + e * n) % p, (d * y + f * n) % p] += p
        total = sum(shifted.values())
        for x, y in product(range(p), repeat=2):
            eligible = sum((a * x + b * y - n) % p == 0 for a, b in prim)
            assert shifted[x, y] * p * p * len(prim) == total * p * eligible
    return sum(by_top.values())


def check_lines(p):
    """Count all possible horizontal blocks with determinant of valuation one."""
    q = p * p
    counts = Counter()
    for a, b, c, d in product(range(q), repeat=4):
        det = (a * d - b * c) % q
        if not det or det % p:
            continue
        # If T mod p has rank one, every such block has equally many
        # completions. The last column above the corner must be outside
        # the image mod p. The bottom row then solves a primitive equation.
        row = (a, b) if a % p or b % p else (c, d)
        r, s = row
        axis = None if not s % p else (-r * pow(s, -1, p)) % p
        if axis is None:
            assert b % p == d % p == 0
        else:
            assert (a + b * axis) % p == (c + d * axis) % p == 0
        counts[axis] += 1
    assert set(counts) == set(range(p)) | {None}
    assert sum(counts.values()) == (p + 1) * counts[0]
    assert len(set(counts.values())) == 1
    return sum(counts.values())


def check_incidence():
    """Compare literal maps of numerator classes to the prime averaging factors."""
    from math import gcd

    tested = 0
    for period, v in product((1, 2, 3, 6, 10, 12), range(1, 34)):
        modulus = period * v
        for prime in (2, 3, 5, 7, 11):
            # The allowable gcd of the other coordinates divides the speed.
            for content in range(1, v + 1):
                if v % content:
                    continue
                images = Counter(
                    (prime * j) % modulus
                    for j in range(modulus)
                    if gcd(j, content) == 1
                )
                for k in range(modulus):
                    if gcd(k, content) != 1:
                        continue
                    multiplicity = 1 if modulus % prime else prime * int(k % prime == 0)
                    assert images[k] == multiplicity
                    tested += 1
    return tested


def check_overlap():
    """Enumerate both complete grids in units 1/(p N v w) for unequal windows."""
    tested = 0
    for scale, k, v, w in product((7, 11, 19), (1, 2, 3), range(1, 25), range(1, 25)):
        full = scale * v * w
        total = 0
        for i, j in product(range(v), range(w)):
            dist = scale * abs(w * i - v * j)
            if not dist:
                continue
            for t in (dist, full - dist):
                total += max(0, min(w, t + k * v) - max(-w, t - k * v))
        assert total * scale <= 4 * k * v * w
        tested += 1
    return tested


if __name__ == "__main__":
    for prime in (2, 3):
        print(f"p={prime}, {local_check(prime)} singular level-p² frames verified")
    for prime in (2, 3, 5):
        print(
            f"p={prime}, {check_lines(prime)} blocks split equally among {prime + 1} kernels"
        )
    print(f"{check_incidence()} primitive preimage counts passed.")
    print(f"{check_overlap()} distinct-center overlaps passed.")
