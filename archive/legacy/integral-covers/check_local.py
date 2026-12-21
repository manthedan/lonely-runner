"""Boundary tests in Z[sqrt(2)] at split and inert primes, plus two-generator CRT."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def conjugate(x):
    return x[0], -x[1]


def multiply(x, y):
    return x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def tests(x, y, mode):
    if mode == 0:
        return multiply(x, x), multiply(y, y)
    common = add(x, multiply((0, -1), y))
    return multiply(common, x), multiply(common, y)


def ordered_label(x):
    # The four blocks are y00,y10,y01=-y10,y11=-2*y00.
    # Reconstruction J recovers w_ij=x_i*bar(x_j) by 4w=2y00+sqrt(2)y10.
    y00, y10 = [], []
    for u, v in product(x, repeat=2):
        a, b = multiply(u, conjugate(v))
        y00.append(2 * a)
        y10.append(4 * b)
    g = gcd(*y00, *y10)
    return tuple((2 * a // g, b // g) for a, b in zip(y00, y10, strict=True))


def has_bad_place(values, p, roots):
    if roots:
        return any(all((a + b * t) % p == 0 for a, b in values) for t in roots)
    return all(a % p == b % p == 0 for a, b in values)


def norm_coefficients(values):
    # Norm(sum_i T_i (a_i+sqrt(2)b_i)).
    diagonal = [a * a - 2 * b * b for a, b in values]
    cross = [
        2 * (a * c - 2 * b * d)
        for i, (a, b) in enumerate(values)
        for c, d in values[:i]
    ]
    return diagonal, cross


def check_places():
    split = inert = bad = cross_needed = 0
    coords = tuple(product(range(-2, 3), repeat=2))
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    roots = {p: [t for t in range(p) if (t * t - 2) % p == 0] for p in primes}
    for x, y in product(coords, repeat=2):
        if not any(x + y):
            continue
        w = ordered_label((x, y))
        for mode in (0, 1):
            original = tests(x, y, mode)
            restored = tests(w[0], w[2], mode) + tests(w[1], w[3], mode)
            diagonal, cross = norm_coefficients(restored)
            for p in primes:
                if has_bad_place((x, y), p, roots[p]):
                    continue
                expected = has_bad_place(original, p, roots[p])
                actual = all(a % p == 0 for a in diagonal + cross)
                assert expected == actual
                bad += actual
                cross_needed += not actual and all(a % p == 0 for a in diagonal)
                if roots[p]:
                    split += 1
                else:
                    inert += 1
    assert bad and cross_needed
    print(f"{split} split and {inert} inert tests, {bad} failures of a unit test")
    print(f"{cross_needed} instances requiring cross coefficients")


def check_ideal():
    # In Z[sqrt(-5)], I=(2,1+sqrt(-5)) has index 2 and is nonprincipal.
    # Its square lies in (2), so ((1+sqrt(-5))s+2t)^2/2 has integral coefficients.
    def square(x, y):
        return x * x - 5 * y * y, 2 * x * y

    assert square(1, 1) == (-4, 2)
    assert not any(x * x + 5 * y * y == 2 for x, y in product(range(-2, 3), repeat=2))
    count = 0
    for x, y in product(range(-50, 51), repeat=2):
        valid = all(a % 2 == 0 for a in square(x, y))
        assert valid == (x % 2 == y % 2)
        if valid:
            s = x % 2
            t = (x - s) // 2, (y - s) // 2
            assert (s + 2 * t[0], s + 2 * t[1]) == (x, y)
            count += 1
    print(f"{count} admissible parameters in a nonprincipal ideal")


if __name__ == "__main__":
    check_places()
    check_ideal()
