"""Exact certificate for arbitrary selection on a grid of length 5N."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

C = F(5)
L = 144
TARGET = F(94, 125)
B = int(C * L)
assert B == C * L
DATA = Path(__file__).with_name("prices5.txt")


def primes(bound):
    return [
        n for n in range(2, bound + 1) if all(n % d for d in range(2, isqrt(n) + 1))
    ]


BIN = 10000
TAIL = 1900
DELTA = F(358, 1000)


def product_law(start):
    scale = 10**12
    ps = primes(100000)
    error = sum((scale + p * p - 1) // (p * p) for p in ps if p > 293)
    assert F(error, scale) + F(1, 100000) < F(1, TAIL)
    norm = 1
    law = {(BIN, 0): 1}
    for p in ps:
        if start <= p <= 293:
            norm *= p
            updated = Counter()
            for (i, e), v in law.items():
                updated[i, e] += (p - 1) * v
                updated[i * (p - 1) // p, e + int(p <= 7)] += v
            law = updated
    assert sum(law.values()) == norm
    return norm, law


def pressure(start):
    norm, law = product_law(start)
    U = 10**15
    V = 10**12
    weights = [[0] * (BIN + 1) for _ in range(2)]
    for (i, e), v in law.items():
        weights[int(e == 2)][i] += v * U // norm

    # Pack the convolution with rounded reciprocal differences in base 2^96.
    # All coefficients are nonnegative and at most the total mass times V.
    width = 12
    assert U * V < 1 << (8 * width)

    def pack(values):
        return int.from_bytes(
            b"".join(i.to_bytes(width, "little") for i in values), "little"
        )

    def rates(w):
        assert sum(w) <= U
        h = [0] + [(V + d - 1) // d for d in range(1, BIN + 1)]
        data = (pack(w) * pack(reversed(h))).to_bytes((2 * BIN + 1) * width, "little")
        suffix = [0] * (BIN + 2)
        for i in reversed(range(BIN + 1)):
            suffix[i] = w[i] + suffix[i + 1]
        out = []
        for j in range(BIN + 1):
            pos = (BIN + j) * width
            total = int.from_bytes(data[pos : pos + width], "little")
            stop = min(BIN, j + j // (TAIL - 1))
            for i in range(j + 1, stop + 1):
                total -= w[i] * h[i - j]
            num = (TAIL - 1) * suffix[stop + 1] * V - j * total
            out.append(F(max(0, num), U * V * TAIL))
        return out

    table = list(map(rates, weights))

    def prob(first, last=None):
        if last is None:
            last = first

        def ceil_bin(x):
            assert x >= 0
            return min(BIN, -((-x.numerator * BIN) // x.denominator))

        return table[0][ceil_bin(first)] + table[1][ceil_bin(last)]

    return prob


@cache
def shell(p, modulus, h, m, n):
    """Class of m alpha + n beta with the row (alpha,beta) on direction h modulo p."""
    assert 0 <= h <= p
    if m % modulus == n % modulus == 0:
        g = gcd(m, n)
        scale = 1
        while g % (p * scale) == 0:
            scale *= p
        annihilator = (m + h * n if h < p else n) % (scale * p) == 0
        return [(modulus, F(scale * p, modulus * (1 if annihilator else p - 1)))]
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
            assert d <= 10
            dirs.add((m // d, n // d))
            A.append((m, n))
    assert len(dirs) <= 10
    multiplier = F(1)
    for p in (7,):
        if not any(
            all((m * i + n * j) % p for m, n in dirs)
            for i, j in product(range(p), repeat=2)
            if i or j
        ):
            multiplier *= 1 - F(1, p * p)
    return A, multiplier


def main():
    probs = Counter(gcd(j, 360) for j in range(360))
    loads = {d: [F(0)] * (B + 1) for d in probs}
    prob, prob7 = pressure(5), pressure(7)
    counts = Counter()
    fixed = F(0)
    prefix = [[F(0)] * 32 for _ in range(19)]
    groups = {2: F(1, 2), 3: F(2, 3), 6: F(1, 3)}
    group_demand = {c: [F(0)] * 21 for c in groups}
    groups7 = {
        c: F(sum(1 for j in range(c) if gcd(j, c) == 1), c)
        for c in (2, 3, 5, 6, 10, 15, 30)
    }
    demands7 = {c: [F(0)] * 25 for c in groups7}
    assert L % 4 == 0 and B == 720 and 40 * TARGET <= 31

    def charge(a, m, d, w):
        assert w >= 0 and a * m < B
        loads[d][a * m] += w / m
        loads[d][min((a + 1) * m, B)] -= w / m

    def charge_total(length, ds, w):
        for d in ds:
            v = w * probs[d] / (360 * L)
            loads[d][0] += v
            loads[d][length] -= v

    def charge_central(b, k, c, w, mod=6):
        assert 1 <= k <= 4
        for m in range(1, k + 1):
            if m * b >= B:
                break
            masses = Counter(gcd(m * i, 360) for i in range(360) if gcd(i, mod) == c)
            for d, z in masses.items():
                charge(b, m, d, w * z / masses.total())

    def sieved(z, extra=F(0), small=False):
        if z <= TARGET + extra:
            return F(0)
        assert z <= 2 and extra >= 0
        v = TARGET - DELTA + extra
        if small:
            return prob7(v / (z - DELTA))
        return prob(v / (z - DELTA), v / (z - F(7, 6) * DELTA))

    for line in DATA.read_text().splitlines():
        name, *fields = line.split()
        *args, wt = map(int, fields)
        assert wt > 0 or name == "p"
        w = F(wt, 10**8)
        counts[name] += 1

        if name == "d":
            a, u, v, i, j, h = args
            positions, gain = candidates(a, u, v)
            fixed += w * gain
            for m, n in positions:
                cost = gcd(m, n)
                while gcd(cost, 30) > 1:
                    cost //= gcd(cost, 30)
                for (d, x), (e, y), (u5, z) in product(
                    shell(2, 8, i, m, n), shell(3, 9, j, m, n), shell(5, 5, h, m, n)
                ):
                    charge(a, m, d * e * u5, w * x * y * z * cost)
            continue
        if name == "p":
            (i,) = args
            assert 1 <= i <= 19
            charge_total(i * L // 4, probs, w)
            for j in range(32):
                prefix[i - 1][j] += w * F(max(0, j - int(w > 0)), 40)
            continue
        if name == "r":
            (c,) = args
            charge_total(B, [d for d in probs if gcd(d, c) == 1], w / groups[c])
            for j in range(21):
                group_demand[c][j] += w * F(max(0, j - 1), 20)
            continue

        if name == "c":
            (c,) = args
            charge_total(B, [d for d in probs if gcd(d, c) == 1], w / groups7[c])
            for j in range(25):
                demands7[c][j] += w * F(max(0, j - 1), 24)
            continue
        b = args[0]
        assert 1 <= b < 2 * L
        s = F(b, L)
        t = F(b + 1, L)
        if b >= L:
            z = s / 2
            if t < 2:
                z = max(z, t - C * (t - 1) / (2 - t))
            n = (B - 1) // b
            z0 = z
        else:
            z = s
            z0 = z
            n = (B - 1) // (2 * L - b - 1)

        if name == "a":
            _, c = args
            assert c in groups7 or c == 1
            charge_central(b, n, c, w, mod=30)
            if c == 1:
                assert z > TARGET
                fixed += w * prob7((TARGET - DELTA) / (z - DELTA))
            else:
                for j in range(25):
                    demands7[c][j] += w * prob7(F(j, 24) / z)
            continue
        if name == "f":
            assert args == [b]
            charge_central(b, n, 1, w)
            fixed += w * sieved(z0)
            continue
        if name == "h":
            _, c = args
            charge_central(b, n, c, w)
            for j in range(21):
                group_demand[c][j] += w * prob(F(j, 20) / z)
            continue

        _, k, i = args
        assert 1 <= i <= 19
        X = F(i, 4)
        small = name.startswith("x")
        name = name.removeprefix("x")
        charge_central(b, k, 1, w, mod=30 if small else 6)
        if name == "u":
            assert L <= b and t < 2 and k == n and C * (t - 1) <= X * (2 - t)
        elif name == "l":
            assert b < L and k >= n and X <= (k + 1) * (1 - t)
        elif name == "t":
            assert k >= 2 and C <= (k + 1) * (3 - t) and X <= (k + 1) * (2 - t)
        else:
            raise AssertionError(name)
        for j in range(32):
            lo = F(max(0, j - 1), 40)
            hi = F(j, 40)
            assert lo <= TARGET
            if name == "u":
                demand = max(sieved(z, small=small), sieved(s, hi, small=small))
            elif name == "l":
                demand = max(
                    sieved(z0, small=small),
                    (prob7 if small else prob)((TARGET - lo) / s),
                )
            else:
                demand = sieved(
                    s - (k + 1) * max(F(0), t - 1), TARGET - lo, small=small
                )
            prefix[i - 1][j] += w * demand

    dp = prefix[0]
    for row in prefix[1:]:
        dp = [v + min(dp[max(0, j - 10) : j + 1]) for j, v in enumerate(row)]
    demand = (
        fixed
        + min(dp)
        + sum(min(row) for row in group_demand.values())
        + sum(min(row) for row in demands7.values())
    )
    excess = F(0)
    for d, edges in loads.items():
        cost = F(probs[d], 360)
        running = F(0)
        for diff in edges[:-1]:
            running += diff
            excess += max(0, running - cost)
        assert running + edges[-1] == 0
    out = (demand - excess) / L
    print("prices", dict(sorted(counts.items())))
    print(f"height {C}, bins per unit {L}, classes {len(probs)}")
    print(f"demand >= {int(demand * 10**6)}/1000000")
    print(f"excess < {1 + int(excess * 10**6)}/1000000")
    print(f"conditional lower bound >= {int(out * 10**8)}/100000000")
    print(f"target {TARGET}")
    assert out > TARGET


if __name__ == "__main__":
    main()
