"""Exact finite examples for real shifts, integer lifts and block reductions."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, gcd, prod
from random import Random

if not __debug__:
    raise RuntimeError("Use assertions.")


def interval_integral(t, a, h):
    # Length of the portion of [t-h,t+h] within distance a of an integer.
    return sum(
        max(0, min(t + h, i + a) - max(t - h, i - a))
        for i in range(ceil(t - h - a), floor(t + h + a) + 1)
    )


def shifts(stats):
    for n, g, b in product((7, 13, 31), range(1, 11), (1, 3, 5)):
        top = b * g
        for r in range(1, (n + 1) // 2):
            h = F(r, 2 * n * n)
            for w in (1, 3, 7, 16, n * top + 1, 3 * n * n * top + 2):
                d = g // gcd(g, w)
                for t in (F(0), F(1, 17), F(1, n)):
                    avg = sum(
                        interval_integral(w * (t + F(j, g)), F(1, n), h * w / top)
                        for j in range(g)
                    ) / (2 * h * w * g / top)
                    a = F(1, d)
                    bnd = F(2 * n * top, r * d * w)
                    assert 0 <= avg <= F(2, n) + min(a, bnd)
                    stats["shift integrals"] += 1
                    stats["grid bound stronger"] += a < bnd
                    stats["interval bound stronger"] += bnd < a
                    stats["positive excess"] += avg > F(2, n)


def conditioned_grids(stats):
    # Exact product measure on selected residues and the category "all others".
    # Each event fixes a digit at every prime of its modulus.
    primes = (100003, 100019, 100043, 100049)
    assert all(gcd(p, q) == 1 for p, q in combinations(primes, 2))
    n = 10**7
    limit = 10**4 * n
    events = (
        ((0, 0),),
        ((1, 0),),
        ((0, 1), (1, 0)),
        ((1, 1), (2, 1)),
        ((2, 0), (3, 0)),
        ((3, 1),),
    )
    tests = events + (
        ((0, 0), (1, 1), (2, 0)),
        ((0, 1), (1, 1), (2, 0), (3, 0)),
        ((0, 1), (3, 0)),
    )
    moduli = [prod(primes[i] for i, _ in e) for e in tests]
    assert all(d <= limit for d in moduli[: len(events)])
    assert all(d < n // 2 or d > n for d in moduli)
    # The congruence tests model single forbidden tuples. For moduli > n
    # use them as subsets for the conditional probability calculation.
    # First integer whose factorial exceeds the small denominator limit.
    cutoff = factorial = 1
    while factorial <= limit:
        cutoff += 1
        factorial *= cutoff
    bounds = [F(2, n) + F(1, d) for d in moduli]
    for p in primes:
        total = sum(bounds[i] for i in range(len(events)) if moduli[i] % p == 0)
        assert 1000 * cutoff * total <= 1
    law = Counter()
    for a in product(range(3), repeat=4):
        weight = prod(p - 2 if x == 2 else 1 for x, p in zip(a, primes, strict=True))
        mask = sum(
            (1 << j)
            for j, event in enumerate(tests)
            if all(a[i] == v for i, v in event)
        )
        law[mask] += weight
    assert sum(law.values()) == prod(primes)
    for chosen in range(1 << len(events)):
        denom = sum(w for m, w in law.items() if not (chosen & m))
        assert denom > 0
        for j, d in enumerate(moduli):
            prob = F(
                sum(w for m, w in law.items() if not (chosen & m) and (m >> j) & 1),
                denom,
            )
            # 1.004 is below exp(4/1000).
            assert prob <= F(1004, 1000 * d)
            stats["conditional grid tests"] += 1
            stats["conditional increases"] += prob > F(1, d)
            stats["large moduli"] += d > limit


def prime_factors(n):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while not n % p:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def choose(g, top, block):
    last = max(top, *block)
    newg = gcd(g, *block)
    d = g // newg
    selected = []
    for p in prime_factors(d):
        w = next(w for w in block if (w // newg) % p)
        if w not in selected:
            selected.append(w)
    if last > top and last not in selected:
        selected.append(last)
    digits = []
    h = g
    for w in selected:
        hh = gcd(h, w)
        digits.append((w, h, hh))
        h = hh
    assert h == newg
    assert sum(h // hh - 1 for _, h, hh in digits) <= d - 1
    return newg, last, digits


def check_order(s, blocks, stats, rng):
    # Start with the single speed s. Use one block or several.
    top = g = s
    stages = []
    for block in blocks:
        newg, last, digits = choose(g, top, block)
        q = F(last * g, top * newg)
        stages.append((top, last, g, newg, digits, q))
        top, g = last, newg
        stats["blocks"] += 1
        stats["record blocks"] += top > stages[-1][0]
        stats["residue digits"] += len(digits)
    n = 5
    total = 0
    size = n
    caps = Counter()
    for before, after, old, new, digits, q in reversed(stages):
        for w, h, hh in digits:
            caps[w] += h // hh - 1
        if after > before:
            caps[after] += ceil(size)
            size = q
        else:
            size = max(size, q)
        total += q
    caps[s] += ceil(size)
    assert sum(caps.values()) <= n + 2 * total + len(stages) + 1
    max_index = top * n // g
    indices = (
        range(-max_index, max_index + 1)
        if max_index <= 100
        else [rng.randint(-max_index, max_index) for _ in range(30)]
        + [-max_index, 0, max_index]
    )
    for j in indices:
        target = j * g
        cur = target
        coeff = Counter()
        for before, after, old, new, digits, q in reversed(stages):
            assert cur % new == 0
            if after > before:
                k = round(F(cur, after))
                coeff[after] += k
                cur -= k * after
            sign = -1 if cur < 0 else 1
            for w, h, hh in reversed(digits):
                modulus = h // hh
                assert cur % hh == 0
                k = (sign * (cur // hh) * pow(w // hh, -1, modulus)) % modulus
                coeff[w] += sign * k
                cur -= sign * k * w
                assert cur % h == 0
            assert cur % old == 0
        assert cur % s == 0
        coeff[s] += cur // s
        assert sum(v * a for v, a in coeff.items()) == target
        assert all(abs(a) <= caps[v] for v, a in coeff.items())
        stats["represented targets"] += 1
    if top <= 150:
        bits = 1
        shift = 0
        for v, h in caps.items():
            out = 0
            for k in range(2 * h + 1):
                out |= bits << (k * v)
            bits = out
            shift += h * v
        for t in range(-top * n, top * n + 1):
            assert (bits >> (shift + t)) & 1 == int(t % g == 0)
            stats["bitset checks"] += 1
    stats["ordered lists"] += 1


def orders(stats):
    rng = Random(20261218)
    for bound, count in ((60, 100), (50000, 125)):
        for _ in range(count):
            labels = rng.sample(range(1, bound + 1), rng.randint(3, 20))
            s, others = labels[0], labels[1:]
            for width in (1, 3, 7):
                blocks = [others[j : j + width] for j in range(0, len(others), width)]
                check_order(s, blocks, stats, rng)


if __name__ == "__main__":
    stats = Counter()
    shifts(stats)
    conditioned_grids(stats)
    orders(stats)
    assert min(stats.values()) > 0
    for key in sorted(stats):
        print(key, stats[key])
