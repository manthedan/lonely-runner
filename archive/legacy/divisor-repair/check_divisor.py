"""Small exact tests for changing a primitive profinite row."""

from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from math import gcd, isqrt, lcm, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def multiplier():
    # Original row (1,0). The kernel mod e has basis (e,0),(0,1).
    # Modulo d, agreeing with this row mod Q is agreement mod e=gcd(Q,d).
    count = 0
    for d in range(2, 49):
        for e in divisors(d):
            r = d // e
            rows = [
                (1 + e * x, e * y)
                for x, y in product(range(r), repeat=2)
                if gcd(1 + e * x, e * y, d) == 1
            ]
            for u, v in product(range(-2, 3), repeat=2):
                if gcd(u, v) != 1:
                    continue
                hits = Counter()
                for x, y in rows:
                    value = e * u * x + v * y
                    assert value % e == 0
                    f = gcd(r, value // e)
                    a = r // f
                    assert a == d // gcd(d, value)
                    assert (a * value) % d == 0 and (a * e * u) % (d // f) == 0
                    assert gcd(e * u, v, f) == 1
                    hits[f] += 1
                for i in divisors(r):
                    good = sum(n for f, n in hits.items() if f % i == 0)
                    assert i * good <= 2 * len(rows)
                    count += 1
    print("Relative primitive lift bounds", count)


def directions():
    # Determinant-one frames (x,y)=(u,v+bu/17). Row (1,k).
    # Test the two cross-precision ray assertions with barrier 2 in place
    # of T^6. Only the product of the two thresholds enters that argument.
    tests = common = 0
    qs = [lcm(*range(1, 2**p + 1)) for p in range(1, 7)]
    for h, b, k in product((4, 8, 16), (1, 7, 11), (0, 1, 3)):
        vectors = [
            (u, v, abs(17 * v + b * u))
            for u in range(1, 2 * h)
            for v in range(-2 * h, 2)
            if abs(17 * v + b * u) < 17
        ]
        for d in (12, 18, 25, 32, 54, 60, 77, 128, 216, 360):
            rays = [set(), set()]
            for e in sorted({gcd(q, d) for q in qs}):
                primitive = [
                    (u, v, y)
                    for u, v, y in vectors
                    if (u + k * v) % e == 0 and gcd((u + k * v) // e, v) == 1
                ]
                exceptional = set()
                for a in divisors(d // e):
                    candidates = [
                        (u, v) for u, v, y in primitive if a * u < 2 * h and a * y < 17
                    ]
                    assert (len(candidates) - 1) * e * a**2 <= 16 * h
                    tests += 1
                    if e * a**2 <= 4 * h:
                        continue
                    exceptional.update(candidates)
                    for u, v in candidates:
                        g = gcd(u, v)
                        c = u // g, v // g
                        if e * a > 4 * h:
                            rays[0].add(c)
                        if 2 * e * a > h and a > 8:
                            rays[1].add(c)
                assert len(exceptional) <= 1
            for group in rays:
                assert len(group) <= 1
                common += bool(group)
    assert common
    print("Determinant counts and nonempty common rays", tests, common)


def local_conditioning():
    # Reject overlapping congruence conditions on three primes. On each
    # pattern of singular primes of an index the other units are uniform.
    ps = (2, 3, 5)
    rows = [[(u, v) for u, v in product(range(p), repeat=2) if u or v] for p in ps]
    counts = Counter()
    for row in product(*rows):
        i, j, k = row
        if (i[0] == j[1] == 0) or (j[0] == k[1] == 0):
            continue
        index = tuple((u + 2 * v) % p for (u, v), p in zip(row, ps))
        counts[index] += 1
    patterns = {}
    for index in product(*(range(p) for p in ps)):
        pattern = tuple(x == 0 for x in index)
        assert patterns.setdefault(pattern, counts[index]) == counts[index]
    assert sum(counts.values()) > 0
    print("Unit patterns after exclusions", len(patterns))


def charge_and_maximum():
    # A residual decreases by a prime each time it is charged.
    tests = 0
    for d in range(1, 257):
        for cutoff in (1, 3, 7, 10):
            rs = list(
                dict.fromkeys(d // gcd(d, lcm(*range(1, h + 1))) for h in range(1, 33))
            )
            for a, b in pairwise(rs):
                assert a % b == 0 and a >= 2 * b
            cost = sum(Fraction(1, r) for r in rs if r > cutoff)
            assert cost <= Fraction(2, cutoff)
            tests += 1

    # The lift precision is allowed to depend on the input residue.
    size = 120
    levels = (1, 2, 6, 12, 60, 120)
    for z in range(1, 33):
        f = [(x * x + 3 * x + z) % (z + 1) for x in range(size)]
        avg = [0] * size
        for q in levels:
            for j in range(q):
                mean = Fraction(sum(f[j::q]) * q, size)
                for x in range(j, size, q):
                    avg[x] = max(avg[x], mean)
        assert sum(x * x for x in avg) <= 4 * sum(x * x for x in f)
    print("Geometric charges and maximal-average tests", tests, z)


def transversal():
    # A finite version with a prescribed smooth prefix and prime blocks.
    # Include a block twice when both removed prime factors belong to it.
    small = (2, 3)
    prefix = 2**3 * 3**2
    limit = 61
    primes = [p for p in range(5, limit) if all(p % d for d in range(2, isqrt(p) + 1))]
    tested = repeated = 0
    for size in (1, 2, 3):
        blocks = [primes[i : i + size] for i in range(0, len(primes), size)]
        block = {p: prod(row) for row in blocks for p in row}
        cap = prefix * max(block.values()) ** 2
        hits = set()
        for q in range(1, 8193):
            r = q
            for p in small:
                while r % p == 0:
                    r //= p
            selected = []
            if prefix % (q // r):
                u = q
            else:
                for p in primes:
                    while len(selected) < 2 and r % p == 0:
                        selected.append(block[p])
                        r //= p
                if len(selected) == 2 and selected[0] == selected[1]:
                    repeated += 1
                assert len(selected) == 2 or all(r % p for p in primes)
                u = prefix * r * prod(selected)
            assert u % q == 0 and 1 <= u // q <= cap
            hits.add(u)
            tested += 1
        assert len(hits) < 8192
    assert repeated > 0
    print("Bounded multiples and repeated blocks", tested, repeated)


if __name__ == "__main__":
    multiplier()
    directions()
    local_conditioning()
    charge_and_maximum()
    transversal()
