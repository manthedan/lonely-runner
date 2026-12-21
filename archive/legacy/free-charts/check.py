"""Finite tests for the changes of coordinates. Run with assertions."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, gcd, prod


def anchor(chart, a):
    n = len(chart)
    return tuple((chart[(i + a) % n] - chart[a]) % n for i in range(n))


def inverse(chart):
    return tuple(chart.index(i) for i in range(len(chart)))


def origins():
    maps = changes = compositions = nonlinear = 0
    for n in range(2, 9):
        universe = set()
        start = changes
        for tail in permutations(range(1, n)):
            chart = (0, *tail)
            inv = inverse(chart)
            maps += 1
            nonlinear += any(chart[i] != i * chart[1] % n for i in range(n))
            for b in range(n):
                after = anchor(chart, inv[b])
                assert inverse(after) == anchor(inv, b)
                assert (after, b) not in universe
                universe.add((after, b))
                changes += 1
                for c in range(n):
                    assert anchor(after, after.index(c)) == anchor(
                        chart, inv[(b + c) % n]
                    )
                    compositions += 1
        # A fixed output shift permutes all charts fixing zero.
        assert len(universe) == changes - start == factorial(n)
    return maps, nonlinear, changes, compositions


def local_tests():
    tests = proper = distortions = nonzero = 0
    for n in range(2, 16):
        for k in range(1, n):
            if n % k:
                continue
            step = n // k
            cell = set(range(0, n, step))
            for image in combinations(range(n), k):
                # Every law is uniform on a k-set. Total variations below
                # are in units of 1/(2 k^2). Compare averaging twice to once.
                once = [k * int(z in image) for z in range(n)]
                uniform = [k * int(z in cell) for z in range(n)]
                twice = [sum((z - h) % n in image for h in cell) for z in range(n)]
                d = sum(abs(a - b) for a, b in zip(once, uniform))
                assert d == 2 * k * len(set(image) - cell)
                gap = sum(abs(a - b) for a, b in zip(once, twice))
                assert gap <= 2 * d
                tests += 1
                proper += k > 1
                distortions += d > 0
                nonzero += gap > 0
    return tests, proper, distortions, nonzero


def exchanges():
    # a=p*z and b=q*z are the two restricted outside coordinates.
    pairs = residues = fractions = inverse_scales = 0
    for p, q in permutations([5, 7, 11, 13, 17, 19, 23, 29], 2):
        for r in [
            Fraction(1),
            Fraction(2),
            Fraction(1, 3),
            Fraction(3, 2),
            Fraction(4, 9),
        ]:
            d = r * q / p
            # Two time variables, one outside variable, unchanged test places.
            assert d**2 * Fraction(p, q) * (d ** (-2) * Fraction(q, p)) == 1
            assert d * r ** (-1) / q == Fraction(1, p)
            pairs += 1
            for m in range(2, 26):
                if gcd(p * q, m) > 1:
                    continue
                v = q * pow(p, -1, m) % m
                for z in range(m):
                    a, b = p * z, q * z
                    assert (pow(v, -1, m) * b - a) % m == 0
                    residues += 1
                    if z > 0:
                        assert d * a == r * b
                        fractions += 1
                        inverse_scales += d < 1
    return pairs, residues, fractions, inverse_scales


def insertions():
    families = tests = growth = 0
    for k in range(1, 4):
        for primes in combinations([2, 3, 5, 7, 11, 13], 2 * k):
            p, q = primes[:k], primes[k:]
            lcm = prod(p)
            weights = [lcm // a for a in p]
            target = sum(weights)
            for a, w in [(p, [lcm] * k), (q, [b * c for b, c in zip(q, weights)])]:
                n = prod(a)
                scores = [sum(m for r, m in zip(a, w) if i % r == 0) for i in range(n)]
                assert sum(scores) == n * target
                variance = sum((m - target) ** 2 for m in scores)
                assert variance == sum(
                    n * m**2 * (r - 1) // (r * r) for r, m in zip(a, w)
                )
                assert variance <= n * target * max(w)
                families += 1
                tests += n
                growth += max(w) > lcm
    return families, tests, growth


def boxes():
    cases = partial = clean = counts = 0
    # product subset images, on three local groups of different sizes
    for sizes in [(2, 3, 5), (3, 4, 5), (4, 5, 7)]:
        for step in [1, 2]:
            inputs = [range(0, n, step) for n in sizes]
            for limits in product(*(range(1, n + 1) for n in sizes)):
                for shift in range(5):
                    images = [
                        [(shift - x) % n for x in cell]
                        for n, cell in zip(sizes, inputs)
                    ]
                    local = [
                        sum(x < b for x in image) for b, image in zip(limits, images)
                    ]
                    hits = sum(
                        all(x < b for x, b in zip(y, limits)) for y in product(*images)
                    )
                    assert hits == prod(local)
                    assert hits <= prod(map(len, inputs))
                    cases += 1
                    counts += prod(map(len, inputs))
                    partial += 0 < hits < prod(map(len, inputs))
                    clean += hits == prod(map(len, inputs))
    return cases, partial, clean, counts


if __name__ == "__main__":
    for run in [origins, local_tests, exchanges, insertions, boxes]:
        print(run.__name__, run())
