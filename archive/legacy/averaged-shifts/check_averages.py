"""Finite diagnostics for the averaged-shift argument. Use python3 -IB."""

from collections import defaultdict
from itertools import pairwise, product
from math import comb, gcd, lcm

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def monomials(degree, count):
    if count == 1:
        yield (degree,)
        return
    for i in range(degree + 1):
        for alpha in monomials(degree - i, count - 1):
            yield (i,) + alpha


def nonsingular(matrix, p=1009):
    """A full-rank result modulo p proves full rational rank."""
    n = len(matrix)
    for j in range(n):
        pivot = next(i for i in range(j, n) if matrix[i][j] % p)
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        inv = pow(matrix[j][j], -1, p)
        for i in range(j + 1, n):
            a = matrix[i][j] * inv % p
            for h in range(j, n):
                matrix[i][h] = (matrix[i][h] - a * matrix[j][h]) % p
    return n


def coefficient_checks():
    ranks = first = higher = 0
    for dim, degree in product(range(2, 5), range(1, 6)):
        indices = list(monomials(degree, dim))
        # Coefficients of powers of linear forms, after removing a
        # nonzero multinomial coefficient from each column.
        matrix = []
        for a in indices:
            row = []
            for b in indices:
                term = 1
                for x, y in zip((1,) + a[1:], b):
                    term *= x**y
                row.append(term)
            matrix.append(row)
        ranks += nonsingular(matrix)
        for retained, omitted in product(range(3), range(1, 4)):
            n = dim + retained + omitted
            base = n - omitted
            image = set()
            for a, j in product(monomials(degree, n), range(base, n)):
                if not a[0]:
                    continue
                # d/dt after X_0 -> X_0 + t X_j, evaluated at t=0.
                b = list(a)
                b[0] -= 1
                b[j] += 1
                image.add((tuple(b), int(any(a[base:]))))
            target = {
                (a, int(sum(a[base:]) > 1))
                for a in monomials(degree, n)
                if any(a[base:])
            }
            assert image == target
            first += sum(1 for _, flag in image if not flag)
            higher += sum(flag for _, flag in image)
    print(
        "coefficient ranks",
        ranks,
        "one omitted variable",
        first,
        "higher multiplicity",
        higher,
    )


def window_checks():
    substitutions = reverse = spacing = 0
    n = 11
    h1 = 91
    g = 5
    # 3 h2 = 8 g + 2 h1,  2 h3 = -5 g + h1.
    h2, h3 = 74, 33
    steps = [2 * g, 3 * g, 6 * g]
    for step in steps:
        for j, a, b, c, s in product(
            range(-2 * n, 2 * n + 1), *[range(-2, 3)] * 3, (1, 2)
        ):
            num = step * j + h1 * a + h2 * b + h3 * c
            if num <= 0 or num % s:
                continue
            jj = 6 * (step // g) * j + 16 * b - 15 * c
            kk = 6 * a + 4 * b + 3 * c
            assert num // s * (6 * s) == g * jj + h1 * kk
            substitutions += 1
        for j, a, s in product(range(-2 * n, 2 * n + 1), range(-2, 3), (1, 2)):
            num = g * j + h1 * a
            if num <= 0 or num % s:
                continue
            d = step // g
            assert num // s * (s * d) == step * j + h1 * a * d
            reverse += 1
    for g1, g2, r, s, h, j in product(
        steps, range(7, 31), range(1, 4), range(1, 4), (0, h1, h2, h3), (-19, 0, 43)
    ):

        def window(step, offset, den):
            return {
                (step * i + offset) // den
                for i in range(-2 * n, 2 * n + 1)
                if (step * i + offset) % den == 0
            }

        overlap = sorted(window(g1, h, r) & window(g2, j, s))
        for u, v in pairwise(overlap):
            assert (v - u) * r * s % lcm(g1, g2) == 0
        assert len(overlap) <= 1 + 4 * n * max(r, s) * gcd(g1, g2) // max(g1, g2)
        spacing += 1
    print(
        "window substitutions",
        substitutions,
        "reverse",
        reverse,
        "intersection bounds",
        spacing,
    )


def bin_checks():
    J, k, period = 4, 3, 17
    bins = [(s * (2 * i + 1), s * (2 * i + 2)) for i, s in product(range(J), (-1, 1))]
    distances = range(8)
    mass = 16**k

    def event(t):
        return int(t % period in (0, 2, 3, 4, 7, 11, 15))

    def count(t):
        return (t % period) ** 2 % 7

    total = collisions = 0
    direct = defaultdict(int)
    factored = defaultdict(int)
    for b in product(distances, repeat=k):
        if len({x // 2 for x in b}) < k:
            collisions += 2**k
            continue
        order = sorted(range(k), key=lambda i: b[i] // 2)
        for h in product(*(bins[x] for x in b)):
            for t in range(period):
                total += 1
                for j in order:
                    if event(t + h[j]):
                        direct[(b, j)] += count(t + h[j])
                        break
        for jj, j in enumerate(order):
            for u in range(period):
                for h in bins[b[j]]:
                    term = (2 ** (k - jj - 1)) * count(u) * event(u)
                    for i in order[:jj]:
                        term *= sum(1 - event(u - h + r) for r in bins[b[i]])
                    factored[(b, j)] += term
    assert direct == factored
    assert collisions * J <= mass * comb(k, 2)
    assert total == (mass - collisions) * period

    # Twice the half-width is a, and the expansion factor is c/4.
    cases = 0
    for a, c, r, sign, subtract in product(
        range(1, 21), range(4, 9), range(-20, 21), (-1, 1), (False, True)
    ):
        boundary = 0
        for pair in bins:
            valid = [
                2 * abs(h) <= a
                and -a * c <= 8 * sign * r <= -8 * sign * h
                and (not subtract or abs(r) > abs(h))
                for h in pair
            ]
            whole = (
                2 * max(map(abs, pair)) <= a
                and -a * c <= 8 * sign * r
                and sign * r <= min(-sign * h for h in pair)
                and (not subtract or abs(r) > max(map(abs, pair)))
            )
            assert whole == all(valid)
            boundary += any(valid) and not whole
            cases += 1
        assert boundary <= 2
    print(
        "ordered sample tests",
        total,
        "collisions",
        collisions,
        "moving end tests",
        cases,
    )


if __name__ == "__main__":
    coefficient_checks()
    window_checks()
    bin_checks()
