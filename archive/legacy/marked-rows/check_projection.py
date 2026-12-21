"""Integer tests of the projection with a marked divisor."""

from collections import defaultdict
from itertools import combinations, product
from math import gcd


def divisors(m):
    return [v for v in range(1, abs(m) + 1) if m % v == 0]


def call():
    rows = defaultdict(list)
    marks = 0
    # fix z by the equation. Include common factors with x and T
    for x, y in product(range(12, 23), repeat=2):
        if x == y:
            continue
        for a, B, C in product(range(1, 11), range(1, 11), range(1, 9)):
            if gcd(a, B, C) > 1:
                continue
            for b in (B, -B):
                val = a * x + b * y
                if val == 0 or val % C:
                    continue
                c = -C if val > 0 else C
                z = -val // c
                if z in (x, y) or z > 65:
                    continue
                for T in divisors(a):
                    for U, W in product(divisors(B), divisors(C)):
                        marks += 1
                        if (U + W + T + x + y) % 12:
                            continue
                        key = (x, y, U, W, T, b // B, c // C)
                        rows[key].append((z, a, B // U, C // W))
    pairs = overlap = repair = nontrivial = 0
    for (x, y, U, W, T, s, t), values in rows.items():
        Q = x * T
        g = gcd(W, Q)
        for (z1, a1, r1, s1), (z2, a2, r2, s2) in combinations(values, 2):
            if z1 == z2:
                continue
            v = s1 * r2 * z1 - s2 * r1 * z2
            if not v:
                continue
            pairs += 1
            assert W * v == t * x * (a2 * r1 - a1 * r2)
            p1, p2 = g * s1 * r2, g * s2 * r1
            k, rem = divmod(p1 * z1 - p2 * z2, x)
            assert not rem and k % T == 0

            # Recover the complementary data by divisor choices
            assert k and not k % T
            assert not p1 % s1 and not p2 % r1
            repair += v % Q != 0
            overlap += gcd(x, T) > 1
            nontrivial += min(U, W, T, r1, s1) > 1
            if (x + z1 + z2 + T) % 7:
                continue
            # Also include extra factors specified at the setting
            for F, G in product(divisors(gcd(r1, r2)), divisors(gcd(s1, s2))):
                h = gcd(W * G, Q)
                p = h * (s1 // G) * (r2 // F)
                q = h * (s2 // G) * (r1 // F)
                assert (p * z1 - q * z2) % Q == 0
                d = gcd(W, Q)
                residue = U * y * pow(W // d, -1, Q // d) % (Q // d)
                assert (s * F * (r1 // F) * residue + t * d * G * (s1 // G) * z1) % (
                    Q // d
                ) == 0
    print("marked assignments, settings, pairs", marks, len(rows), pairs)
    print("overlap, repair, split", overlap, repair, nontrivial)
    assert overlap and repair and nontrivial


if __name__ == "__main__":
    call()
