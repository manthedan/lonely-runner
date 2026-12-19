"""Check the scale identity in rational models and bounds on a Gram matrix."""

from fractions import Fraction as F
from itertools import product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def minus(x, y):
    return [a - b for a, b in zip(x, y, strict=True)]


def comparison(root):
    # Use a square block size to keep every coefficient rational. P averages
    # the first block, R swaps its constant unit vector and the last basis
    # vector, U swaps the first and last basis vectors.
    size = root**2

    def proj(x):
        return [F(sum(x[:-1]), size)] * size + [x[-1]]

    def rot(x):
        old = F(sum(x[:-1]), root)
        return [v + (x[-1] - old) / root for v in x[:-1]] + [old]

    def scale(x):
        return [x[-1], *x[1:-1], x[0]]

    cases = changed = mixed = 0
    for a, b, c, d in product(range(-1, 2), repeat=4):
        x = [a, b] + [c] * (size - 2) + [d]
        inner = [a] + [0] * size
        assert rot(rot(x)) == x
        assert proj(proj(x)) == proj(x)
        assert [root * y for y in rot(proj(inner))] == scale(inner)
        assert dot(rot(x), rot(x)) == dot(x, x)
        for alpha, beta in product((0, F(1, 2), 1), repeat=2):

            def cov(z, alpha=alpha, beta=beta):
                return [
                    beta * t + (alpha - beta) * u
                    for t, u in zip(z, proj(z), strict=True)
                ]

            assert rot(cov(x)) == cov(rot(x))
            assert proj(cov(x)) == cov(proj(x))
            if scale(cov(x)) != cov(scale(x)):
                changed += 1
            out = scale(inner)
            outer = [size * y for y in proj(inner)]
            err = [root * y for y in rot(minus(x, inner))]
            cross = dot(err, cov(out))
            lhs = dot(cov(out), out)
            assert lhs == dot(cov(inner), outer)
            assert lhs == dot(cov(x), outer) - cross
            # Replacing the output by the full vector costs its norm error.
            replacing = dot(err, cov(scale(x))) - cross
            assert replacing**2 <= dot(err, err) * dot(minus(x, inner), minus(x, inner))
            assert dot(cov(x), cov(x)) <= dot(cov(x), x)
            cases += 1
            mixed += cross != 0
    return cases, changed, mixed


def gram():
    # W_n = 2^n on an interval of length 4^-n starting at 0.
    checks = 0
    for length in range(1, 36):
        for n in range(length):
            mass = sum(F(2 ** (n + m), 4 ** max(n, m)) for m in range(length))
            assert mass < 3
            checks += 1
    return checks


if __name__ == "__main__":
    totals = [comparison(root) for root in (2, 3)]
    print(
        "comparisons, noncommuting tests, nonzero cross terms",
        *map(sum, zip(*totals, strict=True)),
    )
    print("Gram rows", gram())
