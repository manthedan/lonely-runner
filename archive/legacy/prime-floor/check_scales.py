"""Rational normalization and the center at the common divisor."""

from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, lcm

values = {Fraction(a, b) for a in range(1, 7) for b in range(1, 7)}
R = 10**100 * lcm(*(q.denominator for q in values))
triples = proper = high = 0
for group in combinations(sorted(values), 3):
    L = lcm(*(q.denominator for q in group))
    triples += 1
    for u, v, w in permutations(group):
        a, b, c = u.denominator, v.denominator, w.denominator
        e = a // lcm(gcd(a, b), gcd(a, c))
        x, y, z = map(int, (u * R, v * R, w * R))
        assert gcd(y, z) // gcd(x, y, z) % e == 0
        assert int(v * L) % e == int(w * L) % e == 0
        assert gcd(int(u * L), e) == 1
        proper += e > 1
        high += e == a != 1

centers = 0
for a in range(1, 61):
    for b in range(1, 61):
        g = gcd(a, b)
        H = max(a, b) // g
        for m in range(g):
            z = Fraction(m, g)
            assert (a * z).denominator == (b * z).denominator == 1
            # Half-width of the overlap at this common center.
            assert min(Fraction(1, a), Fraction(1, b)) == Fraction(1, g * H)
            centers += 1
print(
    "triples", triples, "omissions", proper, "full omissions", high, "centers", centers
)
