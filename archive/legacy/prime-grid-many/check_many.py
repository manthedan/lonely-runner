"""Rational certificate for three arbitrary exceptional primes."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise
from math import gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions to check the inequalities")

UNIT = 10**7
UP = F(500, 751)
TARGET = F(7511, 10000)
PRECISION = 10**18


def prime(p):
    return p > 1 and all(p % i for i in range(2, p))


def height(q, a, b):
    assert prime(q) and q > 2 and a < b <= q
    z = int(q / ((a + b) / 2))
    assert 1 <= z <= 4 and z * b <= q <= (z + 1) * a
    n = (q - 1) // 2
    if z != 2:
        return (n + z - 1) // z
    d = 1
    while pow(2, d, q) not in (1, q - 1):
        d += 1
    assert n % d == 0
    return (n // d) * ((d + 1) // 2)


def read_rows(path):
    cert = {}
    for line in path.read_text().splitlines():
        first, *xs = line.split()
        if first == "P":
            p = tuple(map(int, xs))
            assert len(p) <= 3 and tuple(sorted(set(p))) == p and all(map(prime, p))
            assert p not in cert
            data = cert[p] = []
        else:
            b, w, *extras = xs
            assert len(extras) % 2 == 0
            charges = [(int(q), int(v)) for q, v in zip(extras[::2], extras[1::2])]
            data.append((F(first), F(b), int(w), charges))
    return cert


def density(p):
    return prod((F(q - 1, q) for q in p), start=F(1))


def verify_rows(p, data):
    jumps = defaultdict(F)
    demand = defaultdict(F)
    offsets = defaultdict(F)
    for a, b, w, charges in data:
        assert a < b and w >= 0
        delta = (1 / a - 1 / b) / UNIT
        if a < 1:
            assert F(1, 2) <= a < b <= UP and not charges
            offsets[a] += F(w, UNIT)
            offsets[b] -= F(w, UNIT)
            demand[1] += w * delta
            continue
        k = max(min(15, int(a)), 1 + int(a / 2))
        demand[1] += w * k * delta
        jumps[a] += F(w, UNIT)
        jumps[b] -= F(w, UNIT)
        total = 0
        enriched = []
        for q, v in charges:
            assert q not in p and v > 0
            h = height(q, a, b)
            enriched.append((h, q, v))
        for h, q, v in sorted(enriched):
            total += v
            assert total <= w * (h - k)
            demand[q] += v * delta
            offsets[a / q] += F(v, q * UNIT)
            offsets[b / q] -= F(v, q * UNIT)
    # Replace the extra price at smaller arguments by an upper step function.
    cuts = sorted({F(i, 60) for i in range(12, 61)} | {UP})
    assert all(cuts[0] <= x <= cuts[-1] for x in offsets)
    level = F(0)
    events = iter(sorted(offsets.items()))
    x, z = next(events, (2, 0))
    for a, b in pairwise(cuts):
        peak = F(0) if x == a else level
        while x < b:
            level += z
            assert level >= 0
            peak = max(peak, level)
            x, z = next(events, (2, 0))
        jumps[a] += peak
        jumps[b] -= peak
    assert sum(offsets.values()) == sum(jumps.values()) == 0
    return demand, sorted((x, z) for x, z in jumps.items() if z)


def check_cost(p, jumps):
    variation = 2 * sum(z / x for x, z in jumps if z > 0)
    level = integral = F(0)
    for (a, z), (b, _) in pairwise(jumps):
        level += z
        assert level >= 0
        # Trapezoids, using upward rounding for the integral.
        width = (b - a) / 32
        for j in range(32):
            x = a + width * j
            cost = level * width * (1 / x + 1 / (x + width)) / 2
            integral += -(-cost * PRECISION // 1)
    mu = density(p) * F(integral, PRECISION)
    error = (1 << max(0, len(p) - 1)) * variation
    cutoff = 64
    while mu + error / cutoff > 1 and cutoff < 1024:
        cutoff *= 2
    tail = mu + error / cutoff
    step = defaultdict(int)
    modulus = prod(p)
    for x, z in jumps:
        mul = z.numerator * PRECISION
        den = z.denominator
        for r in range(1, int(x * cutoff) + 1):
            if gcd(r, modulus) == 1:
                step[r / x] -= mul // (den * r)
    current = peak = 0
    for x in sorted(step):
        current += step[x]
        peak = max(peak, current)
    return max(tail, F(peak, PRECISION), F(1)), len(step)


def value(p, demand, scale):
    return density(p) * sum(a for q, a in demand.items() if q not in p) / scale


def evaluate(certs):
    answer = {}
    tests = 0
    for p, data in certs.items():
        demand, jumps = verify_rows(p, data)
        scale, count = check_cost(p, jumps)
        answer[p] = demand, scale
        tests += count
    return answer, tests


def test_all(results):
    relevant = {
        q for p, (demand, scale) in results.items() for q in set(p) | set(demand)
    }
    cutoff = max(relevant | {2})
    assert cutoff < 1000
    primes = [q for q in range(2, cutoff + 1) if prime(q)]
    for _ in range(3):
        q = max(cutoff, primes[-1]) + 1
        while not prime(q):
            q += 1
        primes.append(q)
    best = F(1)
    total = 0
    for p in combinations(primes, 3):
        total += 1
        choices = (r for k in range(4) for r in combinations(p, k) if r in results)
        top = max((value(p, *results[r]) for r in choices), default=F(0))
        assert top > TARGET, (p, top)
        best = min(best, top)
    return best, total


def main():
    cert = read_rows(Path(__file__).with_name("prices.txt"))
    results, tests = evaluate(cert)
    minimum, total = test_all(results)
    print(
        "Tables, rows and breakpoints", len(cert), sum(map(len, cert.values())), tests
    )
    print("Prime triples tested", total)
    print("Lower bound in millionths rounded down", int(minimum * 10**6))


if __name__ == "__main__":
    main()
