"""Exact checks for the displacement transfer and slope assignment."""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("enable assertions")


def valuation(x, p, cap):
    for j in range(cap):
        if x % p:
            return j
        x //= p
    return cap


def local():
    classes = increments = 0
    for p in (2, 3, 5, 7):
        for h in range(1, 5):
            modulus = p**h
            if modulus > 350:
                continue
            for e in range(h + 1):
                q = p**e
                records = {}
                for shift in range(modulus):
                    dist = Counter()
                    for n in range(modulus):
                        dist[n % q, valuation(n, p, h), valuation(n - shift, p, h)] += 1
                    key = shift % q, valuation(shift, p, h)
                    assert records.setdefault(key, dist) == dist
                    if e:
                        # Represent the character at p^e by grouping the p
                        # coefficients over each class modulo p^(e-1).
                        # Subtracting a common coefficient leaves it unchanged.
                        by_class = defaultdict(lambda p=p: [0] * p)
                        for (residue, u, v), count in dist.items():
                            digit, base = divmod(residue, q // p)
                            by_class[base, u, v][digit] += count
                        norm = sum(
                            sum(abs(a - sorted(row)[p // 2]) for a in row)
                            for row in by_class.values()
                        )
                        assert norm * q <= 8 * modulus
                    classes += 1
                for j in range(e + 1, h + 1):
                    prev, curr = records[0, j - 1], records[0, j]
                    variation = sum(
                        abs(prev[k] - curr[k]) for k in prev.keys() | curr.keys()
                    )
                    assert variation * p**j <= 4 * modulus
                    increments += 1
    print("local classes and valuation increments", classes, increments)


def bezout(a, b):
    # a eta - b alpha = 1
    alpha = (-pow(b, -1, a)) % a if a > 1 else 0
    eta = (1 + b * alpha) // a
    assert a * eta - b * alpha == 1
    return alpha, eta


def displacements():
    pairs = phases = 0
    for v in range(1, 19):
        for w in range(1, 19):
            if v == w:
                continue
            g, L = gcd(v, w), lcm(v, w)
            a, b = v // g, w // g
            alpha, eta = bezout(a, b)
            marked = set()
            for d in range(-(L // 2), L - L // 2):
                for k in range(g):
                    m, n = (alpha * d + a * k) % v, (eta * d + b * k) % w
                    assert (m, n) not in marked
                    marked.add((m, n))
                    assert (a * n - b * m - d) % L == 0
                    for f in (-3, -1, 1, 4):
                        for ell in (-5, 0, 7):
                            xiL = ell - f * alpha * b
                            left = f * k * (L // g) - xiL * d
                            right = (f + ell) * m * b - ell * n * a
                            assert (left - right) % L == 0
                            assert xiL == -(f + ell) * b * alpha + ell * a * eta
                            phases += 1
                    pairs += 1
            assert len(marked) == v * w
    print("center pairs and signed phase identities", pairs, phases)


def walks():
    balanced = unbalanced = 0
    for v in range(2, 11):
        for w in range(v + 1, 12):
            for x in range(w + 1, 13):
                labels = (v, w, x)
                for a in (-3, -1, 1, 2):
                    for b in (-2, -1, 1, 3):
                        for c in (-3, -2, -1, 1, 2, 3):
                            slopes = (a, b, c)
                            shift = [
                                labels[(i + 1) % 3] - slopes[i] * labels[i]
                                for i in range(3)
                            ]
                            product = a * b * c
                            if product == 1:
                                height = lcm(v, w, x)
                                T = (height, a * height, b * a * height)
                                u = tuple(z // y for z, y in zip(T, labels))
                                for i in range(3):
                                    j = (i + 1) % 3
                                    assert (
                                        labels[j] * u[j] == slopes[i] * labels[i] * u[i]
                                    )
                                balanced += 1
                            else:
                                recovered = Fraction(
                                    shift[2] + c * shift[1] + c * b * shift[0],
                                    1 - product,
                                )
                                assert recovered == v
                                unbalanced += 1
    print("balanced and unbalanced walks", balanced, unbalanced)


if __name__ == "__main__":
    local()
    displacements()
    walks()
