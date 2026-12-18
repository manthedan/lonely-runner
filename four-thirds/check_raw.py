"""Exact finite tests for the quotient and marking arguments of raw.md.

Represent each phase by an integer mod 37r. Compare both sums coefficient
by coefficient after multiplying by L, before any root of unity is evaluated.
The real test uses u'x/L = 1/(37r). The sample label weights are positive.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled.")


def units(q):
    return [b for b in range(q) if gcd(b, q) == 1]


def check(r):
    old = units(r)
    length = 512
    pieces = defaultdict(Counter)
    for a in range(2, 8):
        if gcd(a, r) == 1:
            for b in range(1, 43):
                n = a * b
                g = gcd(n, r)
                assert b % g == 0
                pieces[g, 1 << (n.bit_length() - 1)][n] += 43 - b
    assert {g for g, _ in pieces} == {g for g in range(1, r + 1) if r % g == 0}

    phases = permutations = 0
    for (g, x), coeff in pieces.items():
        q = r // g
        new = units(q)
        lifts = Counter(c % q for c in old)
        assert sorted(lifts) == new and max(lifts.values()) <= g
        jacobian = Fraction(x, length)
        xp = Fraction(x, g)
        assert jacobian / max(lifts.values()) >= xp / length
        weights = Counter()
        for b in old:
            weights[b % q] += 1 + b
        assert sorted(weights) == new

        reduced = {n // g: w for n, w in coeff.items()}
        assert all(gcd(m, q) == 1 for m in reduced)
        marked = {c for c in new if 3 * c < q}
        for v in old:
            for m in reduced:
                image = Counter(v * m * c % q for c in new)
                assert image == Counter(new)
                assert sum(image[c] for c in marked) == len(marked)
                permutations += 1

        # The reduced real phase is m u''x_real/X', with u''=(X/L)u'.
        real = length * jacobian / xp
        assert real.denominator == 1
        for c in old:
            before = Counter()
            after = Counter()
            for n, w in coeff.items():
                for b in old:
                    before[n * (37 * b * c + 1) % (37 * r)] += w * (1 + b)
            for m, w in reduced.items():
                for b0, mass in weights.items():
                    power = m * (37 * g * b0 * (c % q) + int(real))
                    after[power % (37 * r)] += w * mass
            assert before == after
            phases += 1
    return len(pieces), phases, permutations


if __name__ == "__main__":
    tests = [check(r) for r in range(2, 37)]
    a, b, c = map(sum, zip(*tests))
    print(f"Moduli {len(tests)}, pieces {a}, phase sums {b}, permutations {c}")
