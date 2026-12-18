"""Exact diagonal-frame certificate for arbitrary profinite selection profiles."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(4)
L = 188
TARGET = F(19, 25)
B = int(C * L)
assert B == C * L and C <= 4
DATA = Path(__file__).with_name("prices_four.txt")


def primes(bound):
    return [
        n for n in range(2, bound + 1) if all(n % d for d in range(2, isqrt(n) + 1))
    ]


BIN = 10000
TAIL = 1900
DELTA = F(2, 5)


def product_law():
    scale = 10**12
    ps = primes(100000)
    error = sum((scale + p * p - 1) // (p * p) for p in ps if p > 293)
    assert F(error, scale) + F(1, 100000) < F(1, TAIL)
    norm = 1
    law = {(BIN, 0): 1}
    for p in ps:
        if 5 <= p <= 293:
            norm *= p
            updated = Counter()
            for (i, e), v in law.items():
                updated[i, e] += (p - 1) * v
                updated[i * (p - 1) // p, e + int(p <= 7)] += v
            law = updated
    assert sum(law.values()) == norm
    return norm, law


def lower(z, norm, law):
    assert z > TARGET
    thresholds = [(TARGET - DELTA) / (z - factor * DELTA) for factor in (1, 1, F(7, 6))]
    costs = [(v.denominator, v.numerator * BIN) for v in thresholds]
    scale = 10**8
    result = 0
    for (i, e), v in law.items():
        b, a = costs[e]
        if i * b <= a:
            continue
        num = (i * b - a) * TAIL
        result += v * max(0, scale * (num - i * b) // num)
    return F(result, norm * scale)


@cache
def shell(p, modulus, h, m, n):
    """Class of m alpha - n beta with the row (alpha,-beta) on direction h modulo p."""
    assert 0 <= h <= p
    vals = Counter()
    for i, j in product(range(modulus), repeat=2):
        if (i % p, j % p) == (0, 0):
            continue
        if ((j - h * i) if h < p else i) % p == 0:
            vals[gcd(modulus, m * i + n * j)] += 1
    return [(d, F(v, vals.total())) for d, v in vals.items()]


def candidates(a, b, c):
    assert a >= 1 and a + 1 <= L and c > 0 and 0 <= 2 * b <= c
    A = []
    dirs = set()
    for m in range(1, (B - 1) // a + 1):
        for n in range(m * b // c, m * b // c + 2):
            if L * abs(m * b - n * c) >= c * (a + 1):
                continue
            d = gcd(m, n)
            assert d in (1, 2, 3, 4, 6)
            dirs.add((m // d, n // d))
            A.append((m, n))
    assert len(dirs) <= 6
    assert any(
        all((m * i + n * j) % 5 for m, n in dirs)
        for i, j in product(range(5), repeat=2)
        if i or j
    )
    return A


def main():
    probs = Counter(gcd(j, 72) for j in range(72))
    loads = {d: [F(0)] * (B + 1) for d in probs}
    norm, law = product_law()
    demand = F(0)
    ordinary = forced = 0

    def charge(a, m, d, w):
        assert w >= 0 and a * m < B
        loads[d][a * m] += w / m
        loads[d][min((a + 1) * m, B)] -= w / m

    for line in DATA.read_text().splitlines():
        a, b, c, i, j, w = map(int, line.split())
        assert w > 0
        w = F(w, 10**7)
        if a:
            ordinary += 1
            demand += w
            for m, n in candidates(a, b, c):
                for (d, x), (e, y) in product(
                    shell(2, 8, i, m, n), shell(3, 9, j, m, n)
                ):
                    charge(a, m, d * e, w * x * y)
        else:
            assert L <= b < 2 * L and c == i == j == 0
            forced += 1
            z = F(b, 2 * L)
            t = F(b + 1, L)
            if t < 2:
                z = max(z, t - C * (t - 1) / (2 - t))
            demand += w * lower(z, norm, law)
            for m in (1, 2, 3):
                if b * m < B:
                    charge(b, m, m, w)

    excess = F(0)
    for d, edges in loads.items():
        cost = F(probs[d], 72)
        running = F(0)
        for delta in edges[:-1]:
            running += delta
            assert running >= 0
            excess += max(0, running - cost)
        assert running + edges[-1] == 0
    out = (demand - excess) / L
    print(f"{ordinary} diagonal rows, {forced} horizontal rows")
    print(f"height {C}, bins per unit {L}, classes {len(probs)}")
    print(f"demand >= {int(demand * 10**6)}/1000000")
    print(f"excess < {1 + int(excess * 10**6)}/1000000")
    print(f"conditional lower bound >= {int(out * 10**8)}/100000000")
    print(f"target {TARGET}")
    assert out > TARGET


if __name__ == "__main__":
    main()
