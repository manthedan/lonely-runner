"""Finite tests for the congruences and entropy argument."""

from fractions import Fraction
from itertools import product
from math import gcd, lcm
from random import Random


def valuation(q, p):
    if q == 0:
        return float("inf")
    n, d = abs(q.numerator), q.denominator
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    while d % p == 0:
        e -= 1
        d //= p
    return e


def congruences():
    rng = Random(1833)
    count = nonzero = hidden = 0
    for _ in range(24000):
        a = tuple(rng.choice([-1, 1]) * rng.randint(1, 16) for _ in range(3))
        if gcd(*a) != 1:
            continue
        n0, n1 = rng.randint(-20, 20), rng.randint(-20, 20)
        n2 = -(n0 * a[0] + n1 * a[1])
        if n2 % a[2]:
            n0 *= a[2]
            n1 *= a[2]
            n2 *= a[2]
        n = (n0, n1, n2 // a[2])
        v = [
            tuple(Fraction(rng.randint(-12, 12), rng.randint(1, 15)) for _ in range(2))
            for _ in range(2)
        ]
        v.append(tuple(-(a[0] * x + a[1] * y) / a[2] for x, y in zip(*v)))
        if any(not any(vec) for vec in v):
            continue
        d = [lcm(*(x.denominator for x in vec)) for vec in v]
        y = [tuple(int(den * x) for x in vec) for den, vec in zip(d, v)]
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            g = gcd(a[j], a[k])
            assert (a[j] // g * n[j] + a[k] // g * n[k]) % abs(a[i]) == 0
            det = y[j][0] * y[k][1] - y[j][1] * y[k][0]
            assert det % (abs(a[i]) // gcd(d[i], a[i])) == 0
            vec = tuple(x * n[k] - z * n[j] for x, z in zip(v[j], v[k]))
            for p in (2, 3, 5, 7, 11, 13):
                if a[i] % p:
                    continue
                s = [min(valuation(x, p) for x in vv) for vv in v]
                r = min(s[j], s[k])
                u = max(0, r - s[i])
                c = valuation(a[i], p) - u
                assert c >= 0
                assert min(valuation(x, p) for x in vec) >= c + r
                count += 1
                nonzero += int(c > 0)
                hidden += int(u > 0)
    print(
        "prime congruences, positive residuals, positive valuation gaps",
        count,
        nonzero,
        hidden,
    )


def projections():
    cube = list(product(range(2), repeat=3))
    # All assignments by vertex and part with three valuation levels.
    for d in (2, 3):
        tests = [0, 0]
        for mask in range(1, 1 << len(cube)):
            edges = [x for i, x in enumerate(cube) if mask & (1 << i)]
            a = len(edges)
            cover = [
                [
                    sum(
                        1 << k
                        for k, y in enumerate(edges)
                        if x[:i] + x[i + 1 :] == y[:i] + y[i + 1 :]
                    )
                    for x in edges
                ]
                for i in range(d)
            ]
            marg = [[sum(x[i] == t for x in edges) for t in (0, 1)] for i in range(d)]
            # Upper integer bound for the empirical marginal-density ratio.
            bound = 1
            for i in range(d):
                for j in range(i):
                    for x in edges:
                        both = sum(y[i] == x[i] and y[j] == x[j] for y in edges)
                        z = marg[i][x[i]] * marg[j][x[j]]
                        bound = max(bound, (a * both + z - 1) // z)
            for s in product(range(3), repeat=6):
                vals = [tuple(s[2 * i + x[i]] for i in range(3)) for x in edges]
                sample = sorted(z for v in vals for z in v[:d])
                med = sample[len(sample) // 2]
                n = d * a
                k = n * sum(z < med for z in sample) + sum(z > med for z in sample) ** 2
                for i in range(d):
                    pos = [
                        j for j, v in enumerate(vals) if min(v[:i] + v[i + 1 :]) > v[i]
                    ]
                    if not pos:
                        continue
                    for bit in (0, 1):
                        part = [j for j in pos if (vals[j][i] >= med) == bit]
                        if not part:
                            continue
                        size = 1
                        for c in cover:
                            pts = 0
                            for j in part:
                                pts |= c[j]
                            size *= pts.bit_count()
                        if d == 3:
                            assert size * n**4 <= 81 * bound * k**2 * a**3
                        else:
                            assert size * n**2 <= 4 * bound * (
                                k * a**2 + len(pos) * a * n**2
                            )
                        tests[bit] += 1
        print("indicated positions", d, "nonempty events", tests)


if __name__ == "__main__":
    congruences()
    projections()
