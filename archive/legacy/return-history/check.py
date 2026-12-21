"""Check finite identities underlying the return-process proof."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm
from random import Random


def centers(speeds, d):
    # Parameter u ranges over one period [0,d).
    raw = defaultdict(dict)
    for v in speeds:
        for n in range(d * d * v):
            u = Q(n, d * v)
            raw[u][v] = -n % (d * d)
    return raw


def from_anchor(v, n, speeds, d):
    # Compute directly from the gcd and the needed small-prime digits.
    # The modulus below uses d^2 and the part of v supported on primes dividing d.
    part = 1
    m = v
    while (h := gcd(m, d)) != 1:
        part *= h
        m //= h
    short = n % (part * d * d)
    inv = pow(m, -1, d * d)
    result = {}
    for w in speeds:
        if w % (v // gcd(v, n)) == 0:
            z, r = divmod(short * w, part)
            assert r == 0
            result[w] = -z * inv % (d * d)
    return result


def marks():
    rng = Random(594352)
    num = simultaneous = 0
    for d in (1, 2, 3, 4, 6, 10, 12):
        for _ in range(3):
            speeds = sorted([1, 9, 16, 27, 32, 64, *rng.sample(range(65, 130), 5)])
            raw = centers(speeds, d)
            unit = centers(speeds, 1)
            weight = Q(0)
            assigned = Q(0)
            for u, mark in raw.items():
                speed = min(mark)
                assigned += Q(1, speed)
                for v in mark:
                    n = int(u * (d * v))
                    assert from_anchor(v, n, speeds, d) == mark
                    num += 1
                simultaneous += len(mark) > 1
                ordinary = {v for v, r in mark.items() if not r % d}
                if ordinary:
                    assert ordinary == set(unit[u % 1])
                    weight += Q(1, min(ordinary))
            # Ordinary centers repeat d times. All rational centers before
            # testing ordinariness are preimages under multiplication by d.
            mass = sum(Q(1, min(row)) for row in unit.values())
            assert weight == d * mass
            assert assigned == d * d * mass
    print(f"Reconstructed {num} marks at anchors, {simultaneous} simultaneous centers")


def refine():
    total = 0
    for speeds in ((2, 6, 8, 15, 20), (1, 5, 10, 12, 30, 37)):
        for d, e in ((1, 6), (2, 6), (3, 6), (2, 8), (4, 12)):
            small = centers(speeds, d)
            for u, mark in centers(speeds, e).items():
                factor = e // d
                projected = {v: r // factor % (d * d) for v, r in mark.items()
                             if r % factor == 0}
                assert projected == small.get(u % d, {})
                total += 1
    print(f"Checked {total} mark refinements")


def prime_incidence():
    # Rational mark multipliers h_i acting on one finite adelic coordinate a.
    # h_i*a is integral iff a is a multiple (in the finite adeles) of 1/h_i.
    # All measures are on finite unions of subgroups c Zhat, where c>0.
    def join(subgroups):
        return Q(lcm(*(c.numerator for c in subgroups)),
                 gcd(*(c.denominator for c in subgroups)))

    def measure(group_sets):
        terms = {Q(1): 1} if not group_sets else None
        for factors in group_sets:
            union = defaultdict(int)
            for size in range(1, len(factors) + 1):
                for sub in combinations(factors, size):
                    union[join(sub)] += (-1) ** (size + 1)
            if terms is None:
                terms = union
            else:
                product = defaultdict(int)
                for x, a in terms.items():
                    for y, b in union.items():
                        product[join([x, y])] += a * b
                terms = product
        return sum(Q(a) / x for x, a in terms.items())

    count = 0
    for block in ((5, 7), (11, 13), (17, 19, 23, 29, 31)):
        for values in ((1, 2, 4), (12, 35, 55), (77, 119, 161), (5, 7, 11, 13)):
            u = [Q(1, v) for v in values]
            mass = measure([u])
            images = {p: [p * x for x in u] for p in block}
            total = Q(0)
            off = Q(0)
            for p in block:
                assert measure([images[p], u]) == measure([images[p]]) == mass / p
                for q in block:
                    if p == q:
                        continue
                    joint = measure([images[p], images[q]])
                    ratio = measure([u, [x / q for x in images[p]]])
                    assert ratio == q * joint
                    total += ratio / (p * q)
                    off += joint
                    count += 1
            assert total <= off / min(block)
    print(f"Checked {count} prime-pair incidence identities")


def block_weights():
    primes = [p for p in range(2, 4096)
              if all(p % d for d in range(2, int(p**0.5) + 1))]
    sums = {r: sum((Q(1, p) for p in primes if 2**r <= p < 2**(r + 1)), Q(0))
            for r in range(1, 12)}
    for end in range(1, 12):
        forward = sum(sums[j] * sum(sums[r] for r in range((j + 1) // 2, j))
                      for j in range(1, end + 1))
        reverse = sum(sums[r] * sum(sums[j] for j in range(r + 1, min(2 * r, end) + 1))
                      for r in range(1, end + 1))
        assert forward == reverse
    print("Checked prime-block reversal through 4095")


if __name__ == "__main__":
    marks()
    refine()
    prime_incidence()
    block_weights()
