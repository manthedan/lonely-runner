"""Finite rational checks for prime-counts. Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def profile():
    # Realize the first two marginals at exact product frequencies.
    probs = [(F(19, 25), F(6, 25)), (F(21, 25), F(4, 25))]
    n = 625
    residues = []
    for i, j in product((0, 1), repeat=2):
        count = n * probs[0][i] * probs[1][j]
        assert count.denominator == 1
        r = next(r for r in range(6) if r % 2 == 1 - i and r % 3 == 1 - j)
        residues.extend([r] * int(count))
    w = [6 * i**2 + r for i, r in enumerate(residues, 1)]
    assert len(set(w)) == n == len(w)
    for p in (2, 3):
        assert sum(x % p == 0 for x in w) * p * 25 == 12 * n
    assert sum(x % 6 == 0 for x in w) == 24
    diffs = Counter(x - y for x, y in product(w, repeat=2))
    energy = sum(v * v for v in diffs.values())
    square = Counter(i * i - j * j for i, j in product(range(1, n + 1), repeat=2))
    bound = sum(v * (v + square[s - 1] + square[s + 1]) for s, v in square.items())
    assert energy <= bound
    return n, energy, bound


def lowerings():
    # Integral and first nonintegral shell only, vectors in height basis.
    # Use v_p=sqrt(p-1)/p. The map v_p L_p takes height one on shell
    # one to height (p-1)/p on the integral ball.
    primes = (2, 3, 5)
    masks = range(1 << len(primes))

    def selected(b):
        return [p for i, p in enumerate(primes) if b >> i & 1]

    volume = [prod(p - 1 for p in selected(b)) for b in masks]
    d = [prod(selected(b)) for b in masks]
    common = prod(primes)
    count = collisions = 0
    for bits in range(1 << len(masks)):
        f = [bits >> i & 1 for i in masks]
        # Clear common denominators in each transformed vector.
        out = {
            b: [0 if i & b else f[i | b] * volume[b] * (common // d[b]) for i in masks]
            for b in masks
        }
        for k in range(1, len(primes) + 1):
            group = [b for b in masks if b.bit_count() == k]
            norm = sum(volume[i] * sum(out[b][i] for b in group) ** 2 for i in masks)
            ordered = 0
            for b, c in product(group, repeat=2):
                if d[b] < d[c]:
                    continue
                pair = sum(volume[i] * out[b][i] * out[c][i] for i in masks)
                ordered += pair * (1 if b == c else 2)
                # Finer than (8) for these choices of v_p.
                high = sum(volume[i] * f[i] for i in masks if i & b == b)
                assert pair * d[b] <= common**2 * high
                collisions += 1
            assert norm == ordered
            count += 1
    return count, collisions


def coefficients():
    # Fixed majorant in (10) at t=1/3, kappa=.48.
    assert sum(F(25, 18) ** j / factorial(j) for j in range(9)) > 4
    t = F(1, 3)
    assert F(12, 25) * F(25, 18) == 1 - t
    count = 0
    for m in range(1, 201):
        b = 12 * (m + 1) // 25
        for k in range(1, b + 1):
            # Compare to the binomial majorant times the (k-1)st
            # term in the exponential. The common m factor cancels.
            assert comb(b, k) <= t**k * (1 + 1 / t) ** b
            count += 1
    return count


def moment(p, sign, v):
    # Compress the degree-six Taylor expansion to rows and columns
    # h_0,...,h_3. The basis here is still of height one.
    width, n = 6, 4
    w = [1] + [(p - 1) * p ** (i - 1) for i in range(1, n)]
    matrix = [[F() for _ in range(n)] for _ in range(n)]
    for j in range(n):
        radius = 2 * width + n
        f = {k: F(max(k, 0) == j) for k in range(-radius, radius + 1)}
        for d in range(width + 1):
            # At k=-width the value is constant farther to the left.
            x = f[-width] / p**width + sum(
                (p - 1) * f[k] / p ** (1 - k) for k in range(1 - width, 1)
            )
            if d == 1:
                assert x == (F(2, p) if j == 0 else F(p - 1, p) if j == 1 else 0)
            if d == 2 and j == 0:
                assert x == F(2, p) + F(2, p**2)
            for i in range(n):
                matrix[i][j] += (x if i == 0 else f[i]) * (v * sign) ** d / factorial(d)
            f = {k: f[k - 1] / p + f[k + 1] for k in range(-radius + 1, radius)}
            radius -= 1

    a = matrix[0][0]
    assert a > 0
    for i, j in product(range(n), repeat=2):
        assert w[i] * matrix[i][j] == w[j] * matrix[j][i]
    b = [x / a for x in matrix[0]]
    diag = [[matrix[i][j] / a - b[i] * b[j] / w[i] for j in range(n)] for i in range(n)]
    checks = 0
    for f in product((-1, 0, 1), repeat=n):
        direct = sum(
            w[i] * f[i] * matrix[i][j] * f[j] for i, j in product(range(n), repeat=2)
        )
        block = sum(
            w[i] * f[i] * diag[i][j] * f[j] for i, j in product(range(1, n), repeat=2)
        )
        assert direct == a * (sum(x * y for x, y in zip(b, f)) ** 2 + block)
        checks += 1
    return checks


if __name__ == "__main__":
    print("labels, additive energy, square bound", *profile())
    print("lowering norms and ordered comparisons", *lowerings())
    print("binomial tests", coefficients())
    print(
        "triangular identities",
        sum(
            moment(p, s, v)
            for p, s, v in product((2, 3, 5, 11, 37), (-1, 1), (F(1, 3), F(1)))
        ),
    )
