"""Exact finite checks for allowing a power of log y in the mixed moment."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def local_factors():
    # Unnormalized local indicators of the integral ball and shells 1,...,5.
    # On these coordinates rZ acts by dilation divided by p.
    entries = cancellations = 0
    for p in (2, 3, 5, 7, 13, 37, 101):
        mass = [1] + [(p - 1) * p**j for j in range(5)]
        basis = [[int(i == j) for j in range(6)] for i in range(5)]

        def inner(x, y, mass=mass):
            return sum(w * u * v for w, u, v in zip(mass, x, y))

        def dilate(x, c, p=p):
            return [x[0] * c / p] + [a * c / p for a in x[:-1]]

        def add(x, y):
            return [a + b for a, b in zip(x, y)]

        z = [dilate(x, F(1)) for x in basis]
        for i, j in product(range(5), repeat=2):
            assert inner(z[i], z[j]) * p == inner(basis[i], basis[j])
            entries += 1

        # The orthogonal part on shell 1 of rZ h_0, and the remaining
        # integral mean-zero direction of rZ* h_0, have the same norm.
        positive = inner(z[0], z[0]) - inner(z[0], basis[0]) ** 2
        negative = F(1, p) * (1 - F(1, p)) ** 2 + (1 - F(1, p)) * F(1, p**2)
        assert positive == negative == F(p - 1, p * p)
        assert inner(z[0], basis[1]) == F(p - 1, p)
        for lam, phase in product((F(1, 11), F(1, 3), F(1)), (1, -1)):
            t = lam * phase
            yp = [add(x, dilate(x, t)) for x in basis]
            a0 = 1 + (2 * t + t**2) / p
            assert inner(yp[0], yp[0]) == a0
            # Row in (23) in unnormalized coordinates.
            row = t * (1 - F(1, p)) / a0
            for j in range(1, 5):
                assert inner(yp[0], yp[j]) == (row * a0 if j == 1 else 0)
                entries += 1
            # Compare the squares of the two coefficients before
            # cancellation. The one from J_E has a square root.
            c = 1 - F(1, p)
            assert (row / t) ** 2 == c**2 / a0**2
            assert abs(c**2 / a0**2 - c) <= F(40, p)
            cancellations += 1
            for weights in product((-1, 0, 1), repeat=4):
                vector = list(weights) + [0, 0]
                out = add(vector, dilate(vector, t))
                e0 = weights[0] + row * weights[1]
                rem = [x - e0 * y for x, y in zip(out, yp[0])]
                assert not inner(rem, yp[0])
                assert inner(out, out) == a0 * e0**2 + inner(rem, rem)
                entries += 1
    return entries, cancellations


def wins(speeds, w, n):
    return all(v * n % w for v in speeds if v < w)


def resetting():
    # Reset the p-components of n on a list with the same valuation
    # at all the chosen primes, retaining the election in the larger list.
    rng = Random(331614)
    checks = changed = retained = 0
    for primes in ((2,), (3,), (2, 3), (2, 5)):
        q = prod(primes)
        for k in product((0, 1, 2), repeat=len(primes)):
            part = prod(p**a for p, a in zip(primes, k))
            labels = [part * m for m in range(1, 12) if gcd(m, q) == 1]
            speeds = sorted(set(labels) | {rng.randrange(1, 150) for _ in range(12)})
            for reset in range(part):
                active = set()
                for w in labels:
                    m = w // part
                    inv = pow(m, -1, part)
                    for n in range(min(w, 45)):
                        lifted = n + m * ((reset - n) * inv % part)
                        old = wins(speeds, w, n)
                        fresh = wins(speeds, w, lifted)
                        unit = wins(speeds, w, gcd(n, m))
                        assert unit or not (old or fresh)
                        if old != fresh:
                            assert gcd(reset * n, q) != 1
                            changed += 1
                        if fresh:
                            center = F(n, w)
                            assert center not in active
                            active.add(center)
                            retained += 1
                        for c in (2, 3, 5):
                            new = n * c + m * ((reset - n * c) * inv % part)
                            assert fresh or not wins(speeds, w, new)
                        checks += 1
    return checks, changed, retained


def initial_shift():
    # Evaluate (37) on a finite approximation of the integral ball.
    # The radial data use only gcd with p^k.
    count = agreed = 0
    for p, k in product((2, 3, 5, 7), (0, 1, 2)):
        m = p**k
        for u in range(1, p):
            v = p + u
            unit = pow(v, -1, p * m)
            for ell in range(p):
                for n in range(p * m):
                    ap = n * pow(u, -1, p * m)
                    shift = ap - ell * unit
                    raw = {(n - u * ell * unit + p * u * c) % (p * m) for c in range(m)}
                    lifted = sorted(a // p for a in raw if a % p == 0)
                    if shift % p:
                        assert not lifted
                    else:
                        assert lifted == list(range(m))
                        agreed += 1
                    count += 1
    return count, agreed


def crt_weights():
    primes = (2, 3, 5, 7)
    q = prod(primes)
    checks = 0
    for use in product((False, True), repeat=4):
        for lam in (F(1, 2), F(1, 5), F(-1, 11)):
            den = prod(1 + lam / p for p in primes)
            weights = [
                (1 + lam)
                ** sum(bit and (13 * n - p - 3) % p == 0 for bit, p in zip(use, primes))
                / den
                for n in range(q)
            ]
            assert (
                sum(weights) / q
                == prod(1 + lam / p for flag, p in zip(use, primes) if flag) / den
            )
            assert (
                sum(x**2 for x in weights) / q
                == prod(
                    1 + (2 * lam + lam**2) / p for flag, p in zip(use, primes) if flag
                )
                / den**2
            )
            checks += len(weights)
    return checks


def weighted_rows():
    # The occurrence type may depend on the joint line pattern while
    # being independent of any one line's complete tuple of marks.
    checks = blocks = 0
    for r, n in ((2, 5), (3, 4), (4, 3)):
        records = []
        for bits in product((-1, 1), repeat=n * r):
            types = [prod(bits[i::n]) for i in range(n)]
            t = sum(1 << j for j, sign in enumerate(types) if sign > 0)
            rows = tuple(bits[j * n : (j + 1) * n] for j in range(r))
            records.append((t, rows))
        for j in range(r):
            cells = {}
            for t, rows in records:
                key = t, rows[j]
                cells[key] = cells.get(key, 0) + 1
                checks += 1
            assert len(cells) == 4**n and len(set(cells.values())) == 1
            blocks += len(cells)
    return checks, blocks


def interpolation():
    checks = 0
    for n in range(2, 28):
        nodes = [F(1) + F(j, n - 1) for j in range(n)]
        weights = [prod(y / (y - x) for y in nodes if y != x) for x in nodes]
        assert sum(abs(x) for x in weights) <= 11 ** (n - 1)
        assert prod(x / (8 - x) for x in nodes) <= F(1, 3) ** n
        for j in range(n):
            assert sum(c * x**j for c, x in zip(weights, nodes)) == int(j == 0)
            checks += 1
    return checks


if __name__ == "__main__":
    print("Local identities and row comparisons", *local_factors())
    print("Resets, changes and retained hits", *resetting())
    print("Shifts and matching digits", *initial_shift())
    print("CRT weights", crt_weights())
    print("Lines and conditional cells", *weighted_rows())
    print("Interpolation", interpolation())
