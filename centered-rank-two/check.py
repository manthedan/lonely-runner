"""Exact finite tests for the centered rank-two paper.

Use Python 3.10 or later with assertions enabled.
"""

from fractions import Fraction
from functools import cache
from itertools import pairwise, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def reduced_vectors(a, b, q, r, s):
    """Gauss reduction of ax+by=0 mod q, after scaling coordinates by s,r."""
    d = gcd(q, a)
    t = d // gcd(d, b)
    step = q // d
    offset = -pow(a // d, -1, step) * (b * t // d) % step
    v, w = (step, 0), (offset, t)

    def dot(x, y):
        return s * s * x[0] * y[0] + r * r * x[1] * y[1]

    while True:
        if dot(v, v) > dot(w, w):
            v, w = w, v
        k = round(Fraction(dot(v, w), dot(v, v)))
        if k == 0:
            break
        w = w[0] - k * v[0], w[1] - k * v[1]
    assert abs(determinant(v, w)) == q // gcd(a, b, q)
    assert 4 * dot(v, w) ** 2 <= dot(v, v) * dot(w, w)
    return v, w


def check_division():
    cases = points = 0
    for q in range(1, 14):
        for a, b in product(range(q), repeat=2):
            # Change the integer lifts as well as the residue classes.
            a += 3 * q
            b -= 5 * q
            for r, s in product(range(1, 7), repeat=2):
                v, w = reduced_vectors(a, b, q, r, s)
                det = determinant(v, w)
                bound_v = (abs(w[1]) * r + abs(w[0]) * s) // abs(det)
                bound_w = (abs(v[1]) * r + abs(v[0]) * s) // abs(det)
                volume = (2 * bound_v + 1) * (2 * bound_w + 1)
                assert volume <= 6 * (2 * r + 1) * (2 * s + 1)
                u = [a * h + b * k for h, k in (v, w)]
                assert all(i % q == 0 for i in u)
                cases += 1
                for x, y in product(range(-r, r + 1), range(-s, s + 1)):
                    target = a * x + b * y
                    if target % q:
                        continue
                    i, rem_i = divmod(determinant((x, y), w), det)
                    j, rem_j = divmod(determinant(v, (x, y)), det)
                    assert not rem_i and not rem_j
                    assert abs(i) <= bound_v and abs(j) <= bound_w
                    assert target // q == i * (u[0] // q) + j * (u[1] // q)
                    points += 1
    print("Integral quotients", cases, "bounded preimages", points)


@cache
def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


def check_bits():
    count = 0
    for x, y in product(range(1, 65), repeat=2):
        primes = [p for p in divisors(x * y) if len(divisors(p)) == 2]
        total = 0
        for bits in product(range(2), repeat=len(primes)):
            left = prod(2 * t for p, t in zip(primes, bits) if x % p == 0)
            right = prod(2 * (1 - t) for p, t in zip(primes, bits) if y % p == 0)
            total += left * right
            count += 1
        assert total == (1 << len(primes)) * (gcd(x, y) == 1)
    print("Pair bit assignments", count)


def check_third_weight():
    count = nontrivial = 0
    for d in range(1, 121):
        for reduced_d, g in product(divisors(d), repeat=2):
            for reduced_g in divisors(gcd(g, reduced_d)):
                terms = [
                    (mobius(e) * mobius(f), lcm(g * e, reduced_g * f))
                    for e in divisors(d // g)
                    for f in divisors(reduced_d // reduced_g)
                    if mobius(e) and mobius(f)
                ]
                assert all(m % reduced_g == 0 and d % m == 0 for _, m in terms)
                for u in range(1, d + 1):
                    direct = gcd(d, u) == g and gcd(reduced_d, u) == reduced_g
                    expanded = sum(c for c, m in terms if u % m == 0)
                    assert expanded == direct
                    count += 1
                    nontrivial += direct and reduced_g > 1 and reduced_d < d
    print("Third-label gcd tests", count, "with a nontrivial reduction", nontrivial)


def sparse_pairs(time, dilation):
    labels = (2, 3, 4, 6, 9, 10, 12, 15, 18, 24, 30, 35, 42)
    first, second = set(), set()
    seen = set()
    for v in labels:
        t = time * v * dilation
        n = round(t)
        if any(n * w % v == 0 for w in labels if w < v):
            continue
        error = 5 * (t - n)
        if -2 <= error <= v % 3 - 1 or -(v % 2) <= error <= 2:
            center = Fraction(n, v * dilation) % 1
            assert center not in seen
            seen.add(center)
        if -2 <= error <= v % 3 - 1:
            first.add((v, n))
        if -(v % 2) <= error <= 2:
            second.add((v, n))
    return {(x, y) for x in first for y in second if x != y}


def check_count_dilation():
    sparse = (2, 3, 4, 6, 9, 10, 12, 15, 18, 24, 30, 35, 42)
    full = {13 + i + 7 * j for i in range(-2, 3) for j in range(-1, 3)}
    selected = {v for v in full if v % 5 in (0, 1, 3)}
    cells = triples = coincident = 0
    for b in (1, 2, 3, 5, 6):
        endpoints = {Fraction(0), Fraction(b)}
        for v in full.union(sparse):
            for n in range(v * b + 1):
                for k in range(-2, 3):
                    t = Fraction(5 * n + k, 5 * v)
                    if 0 < t < b:
                        endpoints.add(t)
        for left, right in pairwise(sorted(endpoints)):
            t = (left + right) / 2
            source, target = set(), set()
            for v in full:
                old = v * t
                n = round(old)
                if n % b == 0 and -1 <= 5 * (old - n) <= 2:
                    source.add((v, n))
                new = old / b
                j = round(new)
                if -1 <= 5 * b * (new - j) <= 2:
                    target.add((v, b * j))
            assert source == target
            pairs = sparse_pairs(t, 1)
            assert pairs == sparse_pairs(t / b, b)
            s_count = sum(v in selected for v, _ in source)
            c_count = sum(v not in selected for v, _ in source)
            assert len(pairs) * (s_count + c_count) == len(pairs) * len(target)
            for ((x, i), (y, j)), (v, n) in product(pairs, source):
                raw = n * x == i * v or n * y == j * v
                scaled = (n // b) * x * b == i * v or (n // b) * y * b == j * v
                assert raw == scaled
                triples += 1
                coincident += raw
            cells += 1
    assert 0 < coincident < triples
    print("Dilation cells", cells, "triples", triples, "coincident", coincident)


def check_exponents():
    # Verify the linear-combination identity on a basis, in units of 1/4.
    for i in range(9):
        p, f, gain, h, v, e, t, b, c = (int(i == j) for j in range(9))
        sigma = 3 * p + t - h - e
        gain4 = 4 * (p + f + 2 * gain)
        left = 3 * sigma - c - gain4
        right = 2 * c - 3 * (t + 2 * v) - gain4
        paths = 3 * h - 4 * b - p - e - 2 * v - c
        assert left + right + paths == -4 * (e + b + 2 * v + 2 * f + 4 * gain)
    print("Projected exponent identity on all nine basis elements")


if __name__ == "__main__":
    check_division()
    check_bits()
    check_third_weight()
    check_count_dilation()
    check_exponents()
