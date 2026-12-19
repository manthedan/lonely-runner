"""Finite examples for sampling, the four lines and cell links."""

from itertools import combinations, product
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Enable assertions to run these checks.")


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def step(x, y):
    assert x != y
    return gcd(*sub(x, y))


def check_sampling():
    # Use a finite precomputed list of quadratics and restrict to lists of
    # three samples admitting at least one interpolant from the list.
    samples = [
        (a, b)
        for a, b in product(range(-4, 5), repeat=2)
        if a * b and (abs(a) == abs(b) or a * b in (-4, 6))
    ]
    targets = list(product(range(-2, 3), repeat=2))
    coefficients = [c for c in product((-1, 0, 1), repeat=6) if any(c)]

    def value(c, x, y):
        return c[0] + x * (c[1] + c[3] * x + c[4] * y) + y * (c[2] + c[5] * y)

    zero = {
        p: sum(1 << i for i, c in enumerate(coefficients) if value(c, *p) == 0)
        for p in samples
    }
    height = {c: max(abs(value(c, *p)) for p in targets) for c in coefficients}
    tests = forced = unfixed = curves = 0
    for a, b, c in combinations(samples, 3):
        mask = zero[a] & zero[b] & zero[c]
        if not mask:
            continue
        coefficients_used = coefficients[(mask & -mask).bit_length() - 1]
        curves += 1
        for p in targets:
            if p in (a, b, c):
                continue
            modulus = 1
            for sample in (a, b, c):
                t = step(p, sample)
                nxt = lcm(modulus, t)
                assert nxt == modulus * (t // gcd(modulus, t))
                modulus = nxt
            v = value(coefficients_used, *p)
            assert v % modulus == 0
            tests += 1
            if modulus > height[coefficients_used]:
                assert v == 0
                forced += 1
            unfixed += bool(v)
    assert forced and unfixed
    print(
        "sample triples, divisibilities, forced zeros, nonzero tests",
        curves,
        tests,
        forced,
        unfixed,
    )


def check_axes():
    trials = triples = 0
    for a, b in product(range(-9, 10), repeat=2):
        if not a * b:
            continue
        seen = set()
        for m, n in product(range(-20, 21), repeat=2):
            collinear = det((m, -n), (a, b - n)) == 0
            assert collinear == ((m - a) * (n - b) == a * b)
            trials += 1
            if collinear:
                assert (m - a) not in seen and a * b % (m - a) == 0
                seen.add(m - a)
                triples += 1
    print("nonparallel tests and collinear triples", trials, triples)


def check_links():
    intervals = list(combinations(range(-10, 11), 2))
    links = ties = 0
    for (a, b), (c, d) in product(intervals, repeat=2):
        if min(b, d) <= max(a, c) or b - a > d - c:
            continue
        if not (c < a < d or c < b < d):
            assert (a, b) == (c, d)
            assert 2 * c < a + b < 2 * d
            ties += 1
        links += 1

    tests = zeros = 0
    vectors = list(product(range(-3, 4), repeat=2))
    for j in vectors:
        if gcd(*j) != 1:
            continue
        w = next(w for w in vectors if det(j, w) == 1)
        for target_t, source_t in product(range(1, 6), repeat=2):
            # Include a fully collinear first set.
            for curvature in (0, 1):
                A = [
                    tuple(
                        (2 + i * target_t) * z + curvature * i * i * v
                        for z, v in zip(w, j)
                    )
                    for i in range(-3, 4)
                ]
                for x, y in combinations(A, 2):
                    assert det(sub(x, y), j) != 0
                    for z in A:
                        image = tuple(a + source_t * b for a, b in zip(z, j))
                        d1 = det(sub(y, x), sub(z, x))
                        d2 = det(sub(y, x), sub(image, x))
                        assert d1 % target_t == d2 % target_t == 0
                        assert d2 - d1 == source_t * det(sub(y, x), j) != 0
                        assert d1 or d2
                        zeros += d1 == 0
                        tests += 1
    print(
        "interval links, ties, paired triangle tests, initial zeros",
        links,
        ties,
        tests,
        zeros,
    )


def check_examples():
    counts = [0, 0]
    for size in range(2, 13):
        for i, shift in enumerate((0, 2 * size**2)):
            scale = lcm(*(shift + x for x in range(1, size + 1)))
            slopes = set()
            for a in range(1, size + 1):
                for b in range(1, size**2 + 1):
                    slope = b - shift * a
                    slopes.add(slope)
                    for x in range(1, size + 1):
                        y = a * x + b
                        assert y <= 2 * size**2
                        assert scale % (x + shift) == 0
                        u = scale // (x + shift)
                        v = u * y
                        assert v == slope * u + scale * a
                        counts[i] += 1
            assert len(slopes) == size ** (2 + i)
    print("integer incidences, distinct-slope incidences", *counts)


if __name__ == "__main__":
    check_sampling()
    check_axes()
    check_links()
    check_examples()
