"""Exact toy checks for essential.md and robustness.md.

No asymptotic estimates depend on this script. Python 3.10 or later.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def require(condition):
    if not condition:
        raise AssertionError


def parts(seq):
    for mask in range(1 << len(seq)):
        yield [a for i, a in enumerate(seq) if (mask >> i) & 1]


def terms(n, bound):
    """All n exponents with total at most bound."""
    if n == 0:
        yield ()
        return
    for a in range(bound + 1):
        for tail in terms(n - 1, bound - a):
            yield (a, *tail)


def essential_checks():
    # Polynomials with signed coefficients, truncated by common sum and support size.
    # Evaluate the restricted product after replacing a group by its
    # nonconstant part by inclusion-exclusion on the full coefficient table.
    cases = cancellations = forced = 0
    for V in ((2, 3, 5, 8, 11, 17), (4, 10, 15, 18, 21, 24), (1, 13, 27, 55, 72, 89)):
        n = len(V)
        for length, distinct in [(5, 2), (8, 4), (10, 6)]:
            maximum = max(V) * length
            coeff = [defaultdict(int) for _ in range(maximum + 1)]
            for m in terms(n, length):
                mask = sum(1 << i for i, e in enumerate(m) if e)
                if mask.bit_count() > distinct:
                    continue
                k = sum(a * b for a, b in zip(V, m))
                # Constant gate coefficient 3. Nonconstant coefficients
                # vary in sign. Apply a Fejer multiplier with denominators cleared.
                weight = (length + 1 - sum(m)) * prod(
                    3 if a == 0 else 1 - 2 * ((a + i) % 2) for i, a in enumerate(m)
                )
                coeff[k][mask] += weight
            for groups in ((1, 2, 4, 8, 16, 32), (3, 4, 24, 32), (17, 34, 12)):
                for row in coeff:
                    total = sum(row.values())
                    missing = {g for g in groups if all(mask & g for mask in row)}
                    second = 0
                    for g, h in combinations(groups, 2):

                        def avoid(group, table=row):
                            return sum(
                                w // (3 ** group.bit_count())
                                for mask, w in table.items()
                                if not mask & group
                            )

                        # Undo the constant 3 for omitted labels and renormalize.
                        pair = (
                            total
                            - avoid(g) * 3 ** g.bit_count()
                            - avoid(h) * 3 ** h.bit_count()
                        )
                        pair += avoid(g | h) * 3 ** ((g | h).bit_count())
                        selected = sum(
                            w for mask, w in row.items() if mask & g and mask & h
                        )
                        require(pair == selected)
                        if g in missing and h in missing:
                            require(selected == total)
                            forced += total != 0
                        second += 2 * selected**2
                    require(second >= len(missing) * (len(missing) - 1) * total**2)
                    cancellations += bool(row) and total == 0
                    cases += 1
    require(cancellations and forced)
    print(
        f"Checked {cases} frequency rows, {cancellations} signed cancellations, {forced} nonzero forced pairs"
    )


def addition_checks():
    growth = dense = 0
    for h in range(2, 10):
        residues = list(range(h))
        subsets = list(parts(residues))
        for tail in parts(residues[1:]):
            B = [0, *tail]
            if gcd(h, *B) > 1:
                continue
            for X in subsets[1:]:
                hit = {(x + b) % h for x in X for b in B}
                require(len(hit) == h or 2 * (len(hit) - len(X)) >= len(B))
                growth += 1
    for h in range(2, 15):
        for inner in parts(list(range(1, h))):
            A = [0, *inner, h]
            if gcd(*A) > 1:
                continue
            # Translate the finite group diameter bound into actual positive sums.
            k = (2 * h + len(A) - 2) // (len(A) - 1) + 1
            bits = 1
            for _ in range(2 * k + 1):
                old = bits
                for a in A:
                    bits |= old << a
            require((bits >> (k * h)) % (1 << (h + 1)) == (1 << (h + 1)) - 1)
            dense += 1
    print(f"Checked {growth} cyclic growth inequalities and {dense} interval lifts")


def prime_powers(a):
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        d = 1
        while a % (p * d) == 0:
            d *= p
        yield p, p * d


def translated_checks():
    arcs = resonances = pairs = 0
    for a in range(1, 38):
        for p, q in prime_powers(a):
            for u in range(1, 44):
                # For every center recover what happens to a possible overlap
                # after the prime-power translation. Test the exact offset,
                # with N one above the separation threshold.
                N = (a + u) * q + 1
                for n in range(a):
                    r = (u * (n * q + a)) % (a * q)
                    shifted = N * min(r, a * q - r) < (a + u) * q
                    if shifted:
                        require(u % q == 0 and u * n % a == 0 and u != a)
                        resonances += 1
                    arcs += 1
    for N in (5, 9, 27):
        for v, w in product(range(1, 15), repeat=2):
            for t in (F(0), F(1, 16), F(3, 25), F(5, 7)):
                # Sum direct linear overlaps of every pair of rational centers.
                scale = N * v * w * t.denominator
                a, b = scale // (N * v), scale // (N * w)
                shift = scale * t.numerator // t.denominator
                hit = 0
                for i, j in product(range(v), range(w)):
                    d = (i * (scale // v) + shift - j * (scale // w)) % scale
                    d = min(d, scale - d)
                    hit += max(0, min(2 * a, 2 * b, a + b - d))
                require(F(hit, scale) <= F(4, N**2) + F(4 * gcd(v, w), N * max(v, w)))
                pairs += 1
    print(
        f"Checked {arcs} translated centers, {resonances} exact alignments, {pairs} pair overlaps"
    )


def shift_checks():
    cases = 0
    for a in range(1, 39):
        for d in range(2, 23):
            m = a * d
            targets = {i * a for i in range(d)}
            forbidden = [q for p, q in prime_powers(a) if d % p == 0]
            require(forbidden)
            examples = [
                [x for x in (1, 2, 3, 6, 10, 12, 19, 30, 42) if x % q]
                for q in forbidden
            ]
            for ms in product(*examples):
                require(m % gcd(m, *ms) == 0 and a % gcd(m, *ms) == 0)
                # Each selected witness x contributes any residue in its
                # cyclic subgroup using fewer than m copies.
                reach = {0}
                for x in ms:
                    g = gcd(m, x)
                    reach = {
                        y + i * g for y in {z % g for z in reach} for i in range(m // g)
                    }
                require(reach >= targets)
                cases += 1
    print(f"Checked {cases} combinations removing all extra prime powers")


if __name__ == "__main__":
    essential_checks()
    addition_checks()
    translated_checks()
    shift_checks()
