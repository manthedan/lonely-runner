"""Exact finite checks for the mixed moment with moving prime powers."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, prod
from random import Random


def valuation(n, p):
    assert n
    e = 0
    while not n % p:
        n //= p
        e += 1
    return e


def wins(labels, w, n):
    return all(n * v % w for v in labels if v < w)


def digits():
    # Transformed numerator n'=q n-s M u, splitting the speed at h mod t.
    rng = Random(44210)
    checks = winners = monotone = 0
    for p, t in product((2, 3), (1, 2)):
        units = [u for u in range(1, 8) if u % p]
        q = p**t
        m = 5
        for seed in range(4):
            labels = sorted(
                u * p**h
                for u in units
                for h in range(5)
                if seed == 0 or rng.randrange(3)
            )
            for j in range(3):
                retained = set()
                for w in labels:
                    h = valuation(w, p)
                    u = w // p**h
                    mask = [
                        bool(a % q) and wins(labels, w, p ** min(j, h) * gcd(a, u))
                        for a in range(q * w)
                    ]
                    for a, flag in enumerate(mask):
                        if flag:
                            d = q * w // gcd(a, q * w)
                            assert h + 1 <= valuation(d, p) <= h + t
                            key = h % t, F(a, q * w)
                            assert key not in retained
                            retained.add(key)
                        for r in (2, 3, 5):
                            assert flag or not mask[r * a % (q * w)]
                            monotone += 1
                    for n in range(-50, 50):
                        if not n or valuation(n, p) != j:
                            continue
                        for s in range(1, q):
                            a = q * n - s * m * u
                            assert -a * pow(m * u, -1, q) % q == s
                            assert mask[a % (q * w)] == wins(labels, w, n)
                            checks += 1
                            winners += wins(labels, w, n)
    return checks, winners, monotone


def division():
    # Simultaneous buffers, deletion and division. Also test first-shell
    # replacement with fixed nonzero common powers at two primes.
    rng = Random(9333)
    trials = changes = reduced = 0
    for ex, ey, buffer in product((0, 1, 2), (0, 1, 2), (1, 2)):
        d = 2**ex * 3**ey
        speeds = sorted(
            2**i * 3**j * u
            for i, j, u in product(range(5), range(5), (1, 5, 7))
            if rng.randrange(3)
        )
        divided = [w // d for w in speeds if not w % d]
        tested = [
            w
            for w in speeds
            if (ex == 0 or not w % (2 ** (ex + buffer)))
            and (ey == 0 or not w % (3 ** (ey + buffer)))
        ]
        for w in tested:
            for n in range(-45, 90):
                before = wins(speeds, w, n)
                after = wins(divided, w // d, n)
                assert not before or after
                if before != after:
                    assert any(
                        e and not n % p ** (buffer + 1) for p, e in ((2, ex), (3, ey))
                    )
                    changes += 1
                trials += 1

        labels = [w // 6 for w in speeds if not w % (6 * d)]
        for w in speeds:
            if w % (6 * d) or gcd(w // (6 * d), 6) != 1:
                continue
            for n in range(1, 100):
                if gcd(n, 6) > 1:
                    continue
                for a in (1, 2, 3, 6, 72):
                    assert wins(speeds, w, n) == wins(labels, w // 6, n * a)
                    reduced += 1
    return trials, changes, reduced


def projected_coefficients():
    # 0 = constant on the ball, 1 = centered on the ball, 2 = first shell.
    # Integral translation averaging kills the centered mode.
    states = list(product((0, 1, 2), repeat=4))
    primes = (2, 3, 5, 7)
    count = zeros = weights = 0

    def bits(x, value):
        return sum(1 << i for i, a in enumerate(x) if a == value)

    def coefficients(data, u):
        out = {}
        for x, value in data.items():
            for d in range(16):
                if d & (bits(x, 2) & u) != d:
                    continue
                y = tuple(0 if d >> i & 1 else a for i, a in enumerate(x))
                key = d.bit_count(), y
                factor = prod((i + 2) * (-1) ** i for i in range(4) if d >> i & 1)
                out[key] = out.get(key, 0) + factor * value
        return out

    for seed in range(3):
        data = {x: ((n * 31 + seed * 101) % 113) - 55 for n, x in enumerate(states)}
        for u in range(16):
            base = coefficients(data, u)
            norm = 0
            for mask in range(16):
                filtered = {x: v for x, v in data.items() if bits(x, 1) == mask}
                actual = coefficients(filtered, u & ~mask)
                expected = {k: v for k, v in base.items() if bits(k[1], 1) == mask}
                assert actual == expected
                norm += sum(v * v for v in actual.values())
                count += len(actual)
                zeros += sum(v == 0 for v in actual.values())
            assert norm == sum(v * v for v in base.values())

    for scale, weight in product((1, 7, 11), (F(1, 9), F(1, 31))):
        first = sum(
            (scale * weight) ** d.bit_count()
            / prod(p for i, p in enumerate(primes) if d >> i & 1)
            for d in range(16)
        )
        assert first == prod(1 + scale * weight / p for p in primes)
        for x in states:
            second = sum(
                (weight / scale) ** d.bit_count()
                for d in range(16)
                if bits(x, 2) & d == d
            )
            assert second == (1 + weight / scale) ** bits(x, 2).bit_count()
            weights += 1
    return count, zeros, weights


def multiply(a, b):
    return [sum(a[j] * b[k - j] for j in range(k + 1)) for k in range(len(a))]


def invert(a):
    assert a[0] == 1
    result = [F(1)]
    for k in range(1, len(a)):
        result.append(-sum(a[j] * result[k - j] for j in range(1, k + 1)))
    return result


def triangular():
    # Compress the exponential after taking powers in the full space.
    # The two local basis functions here are the unnormalized indicators.
    checks = 0
    order = 10
    for p, sign in product((2, 3, 5, 7, 13, 31), (-1, 1)):
        mat = {(i, j): [] for i, j in product((0, 1), repeat=2)}
        for k in range(order + 1):
            for (i, j), entries in mat.items():
                total = F(0)
                for r in range(k + 1):
                    shift = 2 * r - k
                    if i == 0:
                        ball = min(F(1), F(p) ** shift)
                        value = ball if j == 0 else min(F(1), p * ball) - ball
                    else:
                        value = int(shift >= 1) if j == 0 else int(shift == 0)
                    total += F(comb(k, r) * sign**k, p**r * factorial(k)) * value
                entries.append(total)
        a = mat[0, 0]
        assert a[1] == F(2 * sign, p)
        assert a[2] - a[1] ** 2 / 2 == F(p - 1, p**2)
        b = multiply(mat[0, 1], invert(a))
        assert b[1] == F(sign * (p - 1), p)
        c = [v / (p - 1) for v in b]
        assert multiply(a, c) == mat[1, 0]
        # Reflected factor times diagonal times upper factor, with each
        # upper and lower factor truncated before multiplication.
        diag = [u - v for u, v in zip(multiply(mat[1, 1], invert(a)), multiply(b, c))]
        for limit in range(order + 1):
            bc = multiply(b[: limit + 1], c[: limit + 1])
            rebuilt = multiply(a[: limit + 1], [d + e for d, e in zip(diag, bc)])
            assert rebuilt == mat[1, 1][: limit + 1]
            checks += len(rebuilt)
    return checks


if __name__ == "__main__":
    print("Digits", *digits())
    print("Division", *division())
    print("Projected coefficients", *projected_coefficients())
    print("Taylor entries", triangular())
