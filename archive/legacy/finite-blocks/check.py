"""Exact finite diagnostics for local contraction and loss of coverage."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def norm(left, right):
    return sum(abs(left[v] - right[v]) for v in left.keys() | right.keys())


def tv_windows():
    """Convexity for integer mass tables and scaling with finite support."""
    comparisons = strict = separated = 0
    for p, k in ((2, 2), (3, 2), (5, 1)):
        n = p**k
        for span, offset in product(range(1, 5), range(-3, 4)):
            windows = [
                Counter(offset * i + j * (1 + (i % 3)) for j in range(span))
                for i in range(n)
            ]
            full = sum(windows, Counter())
            scaled = Counter({n * x: c for x, c in full.items()})
            for t in range(1, 2 * n + 1):

                def shift(counts, h=t):
                    return Counter({x + h: c for x, c in counts.items()})

                a = norm(full, shift(full))
                b = sum(norm(row, shift(row)) for row in windows)
                comparisons += 1
                strict += a < b
                assert a <= b
                # Multiplying both inputs by n compares the translated
                # distributions before and after contraction.
                assert norm(scaled, shift(scaled, n * t)) == a
                if t % n:
                    separated += 1
                    assert norm(scaled, shift(scaled)) == 2 * n * span
    assert strict > 0
    return comparisons, strict, separated


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def forms():
    """Surjectivity at W and extension of a map on a kernel."""
    restrictions = onto = adjusted = aligned = 0
    for p, r in ((2, 4), (3, 3), (5, 2)):
        vectors = list(product(range(p), repeat=r))
        for physical in vectors[1:]:
            kernel = [x for x in vectors if dot(physical, x) % p == 0]
            for drift in vectors:
                if dot(physical, drift) % p != 1:
                    continue
                for d in range(1, r):
                    # W is the first d coordinate forms.  All choices
                    # of physical form and drift in these bases are used.
                    images = {x[:d] for x in kernel}
                    restrictions += 1
                    surjective = len(images) == p**d
                    assert surjective == any(physical[d:])
                    if surjective:
                        onto += 1
                        pivot = next(j for j in range(d, r) if physical[j])
                        for x in vectors:
                            y = list(x)
                            y[pivot] -= dot(x, physical) * pow(physical[pivot], -1, p)
                            assert tuple(y[:d]) in images and dot(y, physical) % p == 0
                            adjusted += 1
                for row in vectors[1:]:
                    if any(dot(row, x) % p for x in kernel):
                        continue
                    scale = dot(row, drift) % p
                    assert scale and tuple(scale * x % p for x in physical) == row
                    aligned += 1
    return restrictions, onto, adjusted, aligned


def shifts():
    """Primitive local vectors produce many bounded real representatives."""
    directions = reps = disjoint = 0
    for prime, n in ((2, 3), (3, 2), (5, 1)):
        size = prime**n
        for b in product(range(size), repeat=2):
            if all(x % prime == 0 for x in b):
                continue
            residues = {tuple(j * x % size for x in b) for j in range(size)}
            assert len(residues) == size
            directions += 1
            for a in residues:
                assert all(0 <= Fraction(x, size) < 1 for x in a)
                assert (a[0] * b[1] - a[1] * b[0]) % size == 0
                reps += 1
            # Model the unchanged p-coordinate by the first slot.
            original = [(i, (i + 1) % size, (2 * i + 1) % size) for i in range(7)]
            output = {
                (i, (x + s) % size, (y + t) % size)
                for i, x, y in original
                for s, t in residues
            }
            assert len(output) == len(original) * size
            disjoint += len(output)
    return directions, reps, disjoint


def dilation():
    """Common denominator clearance and translated candidate counts."""
    choices = cleared = translated = 0
    for a, b in product(range(1, 9), repeat=2):
        scales = (Fraction(1), Fraction(a, b), Fraction(2 * b, 3 * a))
        for c in range(1, 10):
            for p in (29, 53, 97, 193, 389):
                if gcd(p, a * b * c) > 1:
                    continue
                v = Fraction(p, c)
                images = [s * v for s in scales]
                d = lcm(*(x.denominator for x in images))
                if p <= 2 * d:
                    continue
                q = Fraction(d * (p // d), p)
                assert Fraction(1, 2) <= q <= 1
                choices += 1
                for image in images:
                    assert (q * image).denominator == 1
                    cleared += 1
                    for j in range(1, 12):
                        candidates = {k * q * image for k in range(j)}
                        assert len(candidates) == j
                        assert all(x.denominator == 1 for x in candidates)
                        translated += len(candidates)
    return choices, cleared, translated


def weights():
    """Scaled integer form of the simultaneous two-complement bound."""
    scale = 2048
    comparisons = tight = 0
    for total in range(2 * scale - 32, 2 * scale + 1):
        for r, f in product(range(32), repeat=2):
            real = total - scale - 1 - r
            finite = total - scale - 1 - f
            for both in range(12):
                neither = total - real - finite + both
                assert neither >= 2 * scale + 2 - total >= 2
                tight += neither == 2
                comparisons += 1
    assert tight == 1
    return comparisons, tight


def main():
    for test in (tv_windows, forms, shifts, dilation, weights):
        print(test.__name__, *test())


if __name__ == "__main__":
    main()
