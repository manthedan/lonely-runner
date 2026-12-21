"""Exact finite checks for the two upper tails. Python 3.10 or later."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def projections():
    # The tested center has two relatively prime parts x / p^d and b / m.
    # Keep the smallest speed giving this center. Test its weight after
    # averaging x, holding b fixed, also with a moving common power.
    cases = hits = 0
    for p, d in product((2, 3, 5, 7), (1, 2)):
        m = 3 if p == 2 else 2
        q = p**d
        candidates = sorted(h * p**j for j in range(d + 1) for h in (1, m))
        for mask in range(1, 1 << len(candidates)):
            speeds = [w for j, w in enumerate(candidates) if mask >> j & 1]
            for b in range(m):
                values = []
                lower = 0
                for x in range(q):
                    z = x * m + b * q
                    w = next((w for w in speeds if w * z % (q * m) == 0), 0)
                    # Moving common division leaves the elected numerator fixed.
                    a = p ** (d + 1)
                    u = next((a * v for v in speeds if a * v * z % (a * q * m) == 0), 0)
                    assert u == w * a
                    if w:
                        assert w * z // (q * m) == u * z // (a * q * m)
                        hits += 1
                    if x % p:
                        assert all(v * z % (q * m * p) for v in speeds)
                    lower += bool(w % q)
                    values.append((w > 0) * (-1) ** (w % 3))
                # On x not divisible by p only the top level can contribute.
                assert len({y for x, y in enumerate(values) if x % p}) == 1
                var = q * sum(y * y for y in values) - sum(values) ** 2
                assert var <= 2 * q * lower + 4 * q * q // p
                cases += 1
    return cases, hits


def orientations():
    count = tilt = 0
    primes = (2, 3, 5, 7, 11)
    den = prod(p * p for p in primes)
    # Multiply kappa by den. An A/D choice contributes p to this product.
    weights = {}
    for choice in product(range(3), repeat=len(primes)):
        active = tuple(i for i, bit in enumerate(choice) if bit)
        weight = prod(p if bit else (p - 1) ** 2 for p, bit in zip(primes, choice))
        weights[active] = weights.get(active, 0) + weight
        count += 1
    total = prod(p * p + 1 for p in primes)
    assert sum(weights.values()) == total
    prob = [F(2 * p, p * p + 1) for p in primes]
    assert sum(len(t) * w for t, w in weights.items()) == total * sum(prob)
    assert sum(len(t) ** 2 * w for t, w in weights.items()) == total * (
        sum(prob) ** 2 + sum(x * (1 - x) for x in prob)
    )
    assert F(total, den) == prod(1 + F(1, p * p) for p in primes)
    # Factors |1+Z|^2/4 at five rational cosine values.
    for c in product((-2, -1, 0, 1, 2), repeat=len(primes)):
        # Clear the common 4^5 from the row.
        sums = [0] * (len(primes) + 1)
        for t, w in weights.items():
            sums[len(t)] += w * prod(2 + c[i] for i in t) * 4 ** (len(primes) - len(t))
        tilted = prod(4 * ((p - 1) ** 2 + (2 + x) * p) for p, x in zip(primes, c))
        assert sum(2**k * s for k, s in enumerate(sums)) == tilted
        for k in range(len(sums)):
            assert sum(sums[k:]) * 2**k <= tilted
            tilt += 1
    return count, tilt


def phases():
    # S_p = p^(-1/2) (lambda Z + conjugate(lambda Z)).
    # E Z^j = p^(-|j|/2), c=Re(lambda). Check real moments through order 8.
    count = 0
    for p, j in product((2, 3, 5, 7, 11, 17, 47, 101), range(-24, 25)):
        c = F(j, 24)
        cosine = [F(1), c]
        for _ in range(7):
            cosine.append(2 * c * cosine[-1] - cosine[-2])
        moments = [
            sum(
                comb(k, i) * cosine[abs(2 * i - k)] / p ** max(i, k - i)
                for i in range(k + 1)
            )
            for k in range(9)
        ]
        assert moments[0] == 1 and moments[1] == 2 * c / p
        assert moments[2] - moments[1] ** 2 == F(2 * (p - 1), p * p)
        for k, value in enumerate(moments):
            assert value**2 * p**k <= 4**k
        # Linear and quadratic terms of the exponential moment.
        t = sum(x / factorial(k) for k, x in enumerate(moments))
        assert abs(t - 1 - (2 * c + 1) / p) * p**2 <= 6
        count += 1
    return count


if __name__ == "__main__":
    print("projection cases, elected hits", *projections())
    print("orientations, tilted sums", *orientations())
    print("phase moments", phases())
