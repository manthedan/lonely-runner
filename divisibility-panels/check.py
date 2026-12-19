"""Exact finite identities used in the divisibility argument."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def projective(q, k):
    """One representative per line in a vector space over a prime field."""
    points = [
        v for v in product(range(q), repeat=k) if next((j for j in v if j), 0) == 1
    ]
    masks = []
    for u in product(range(q), repeat=k):
        masks.append(
            sum(
                1 << i
                for i, v in enumerate(points)
                if sum(x * y for x, y in zip(u, v)) % q == 0
            )
        )
    full = (1 << len(points)) - 1
    cuts = Counter(masks)
    ranks = []
    flats = set()
    coeff = Counter()
    for s in range(full + 1):
        common = [m for m in cuts if m & s == s]
        total = sum(cuts[m] for m in common)
        r = next(i for i in range(k + 1) if q ** (k - i) == total)
        ranks.append(r)
        coeff[r] += (-1) ** s.bit_count()
        closure = full
        for m in common:
            closure &= m
        assert closure.bit_count() == (q**r - 1) // (q - 1)
        if closure == s:
            flats.add(s)
    polynomial = [1]
    for j in range(k):
        polynomial = [x - q**j * y for x, y in zip(polynomial + [0], [0] + polynomial)]
    assert [coeff[j] for j in range(k + 1)] == polynomial
    twocuts = Counter(a & b for a, b in product(masks, repeat=2))
    for s in range(full + 1):
        hits = sum(c for m, c in twocuts.items() if m & s == s)
        assert hits == q ** (2 * (k - ranks[s]))
    triangles = [
        (a, b, c)
        for a, b, c in combinations(range(len(points)), 3)
        if ranks[(1 << a) | (1 << b) | (1 << c)] == 2
    ]
    count = 0
    for f in flats:
        outside = [i for i in range(len(points)) if not f >> i & 1]
        for y in outside:
            bit = 1 << y
            g = f | bit
            for x in outside:
                if ranks[f | bit | (1 << x)] == ranks[f] + 1:
                    g |= 1 << x
            assert g in flats and ranks[g] == ranks[f] + 1
            for triple in triangles:
                if y not in triple:
                    continue
                x, z = [u for u in triple if u != y]
                count += 1
                cl = g ^ f
                if (cl >> x & 1) or (cl >> z & 1):
                    continue
                pair = (1 << x) | (1 << z)
                assert not f & pair
                assert ranks[f | pair] == ranks[f] + 2
                assert ranks[g | pair] == ranks[g] + 1
    return full + 1, count


def transport():
    lifts = 0
    images = 0
    for p in (2, 3, 5, 7):
        for e in range(4):
            pe = p**e
            for u in range(1, 12):
                if u % p == 0:
                    continue
                for n in range(p):
                    good = 0
                    for r in range(p * pe):
                        j = -r % pe
                        assert (r + j) % pe == 0
                        good += (n + r * u) % p == 0
                        lifts += 1
                    assert good == pe
            for b in range(e, e + 3):
                for u in (1, 11):
                    v = p**b * u
                    for n in range(-45, 46):
                        old = gcd(v, p * n)
                        increases = 0
                        for j in range(pe):
                            new = gcd(v, p * n + j * (v // pe))
                            assert old % new == 0 or new % old == 0
                            increases += old % new != 0
                            images += 1
                        assert increases * p <= pe
            for v0, w0 in ((1, p), (p + 1, 2 * p), (11, 1)):
                v, w = pe * v0, pe * w0
                for n, m in product(range(-2, 3), repeat=2):
                    old = (v * m - w * n) // gcd(v, w)
                    for j in range(pe):
                        new = v * (p * m + j * w0) - w * (p * n + j * v0)
                        assert new == p * old * gcd(v, w)
    return lifts, images


def losses():
    primes = (2, 3, 5, 7)
    h = sum(Fraction(1, p) for p in primes)
    cases = 0
    for speeds in (
        (1, 2, 3, 4, 6, 15, 35, 42, 60, 105),
        (5, 7, 12, 21, 25, 35, 49, 56, 77, 84),
    ):
        for v in speeds:
            win = [int(all(w * n % v for w in speeds if w < v)) for n in range(v)]
            left = 0
            for p in primes:
                delta = sum(a - win[p * n % v] for n, a in enumerate(win))
                assert delta >= 0
                left += Fraction(delta, v * p)
            size = v * prod(primes)
            right = h * Fraction(sum(win), v)
            right -= Fraction(
                sum(win[n % v] * sum(n % p == 0 for p in primes) for n in range(size)),
                size,
            )
            assert left == right and left * left <= h
            cases += 1
    return cases


if __name__ == "__main__":
    configs = [projective(q, k) for q, k in ((2, 3), (3, 3), (2, 4))]
    print(sum(c[0] for c in configs), "subsets in rank and polynomial tests")
    print(sum(c[1] for c in configs), "triangle contraction tests")
    lifts, images = transport()
    print(lifts, "inverse lifts and", images, "forward gcd tests")
    print(losses(), "prime loss identities")
