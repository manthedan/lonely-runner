"""Finite arithmetic checks for the signed progression argument."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(mat):
    if not mat:
        return 1
    return sum(
        (-1) ** i * x * det([row[:i] + row[i + 1 :] for row in mat[1:]])
        for i, x in enumerate(mat[0])
    )


def gram(vectors):
    return [[dot(a, b) for a in vectors] for b in vectors]


def rank_reduction():
    total = 0
    for d in range(2, 6):
        for seed in range(30):
            sizes = tuple(2 + (seed * seed + 3 * i) % 7 for i in range(d))
            z = tuple((seed**2 + i * seed + 1) % 8 - 4 for i in range(d - 1)) + (1,)
            steps = tuple(1 + (3 * seed + i * i) % 13 for i in range(d - 1))
            n = steps + (-dot(z[:-1], steps),)
            assert dot(n, z) == 0
            v = tuple(F(zi, m) for zi, m in zip(z, sizes, strict=True))
            norm = dot(v, v)
            projected = []
            for i in range(d):
                w = tuple(
                    F(j == i, sizes[i]) - v[i] * v[j] / (sizes[i] * norm)
                    for j in range(d)
                )
                assert dot(w, v) == 0
                assert (
                    dot(w, tuple(a * b for a, b in zip(n, sizes, strict=True))) == n[i]
                )
                projected.append(w)
            assert det(gram(projected[:-1])) * norm * prod(sizes) ** 2 == 1
            assert all(dot(z, row) == 0 for row in gram(projected))
            total += 1
    return total


def coefficient_counts():
    count = 0
    for d in range(2, 5):
        sizes = (2, 3, 2, 2)[:d]
        vectors = list(product(*(range(-m, m + 1) for m in sizes)))
        for steps in [(1, 17, 311, 7001), (1, 11, 14, 179), (1, 31, 67, 1741)]:
            n = steps[:d]
            by_value = {}
            for b in vectors:
                by_value.setdefault(dot(b, n), []).append(b)
            for u, v in product(range(1, 6), repeat=2):
                if gcd(u, v) > 1:
                    continue
                solutions = Counter()
                by_class = Counter()
                for a in vectors:
                    value = v * dot(a, n)
                    if value % u:
                        continue
                    for b in by_value.get(value // u, []):
                        k = tuple(v * x - u * y for x, y in zip(a, b, strict=True))
                        assert dot(k, n) == 0
                        solutions[k] += 1
                        by_class[
                            (k, tuple(x % u for x in a), tuple(y % v for y in b))
                        ] += 1
                assert len(solutions) == len(by_class)
                assert max(solutions.values()) <= prod(
                    (2 * m) // max(u, v) + 1 for m in sizes
                )
                # If d-1 independent kernel vectors occur, the cofactor bound applies.
                for rows in combinations(list(solutions)[:12], d - 1):
                    if det(gram(rows)) == 0:
                        continue
                    cof = tuple(
                        (-1) ** i * det([r[:i] + r[i + 1 :] for r in rows])
                        for i in range(d)
                    )
                    assert all(cof[i] == cof[0] * n[i] for i in range(d))
                    assert cof[0] != 0
                count += sum(solutions.values())
    return count


def fejer(j):
    return Counter(a - b for a, b in product(range(j), repeat=2))


def multiply(f, g):
    out = Counter()
    for a, x in f.items():
        for b, y in g.items():
            out[a + b] += x * y
    return out


def stretch(f, n):
    return Counter({n * a: b for a, b in f.items()})


def squared(j):
    return multiply(fejer(j), fejer(j))


def basic_kernels():
    count = 0
    for j in range(1, 41):
        f = squared(j)
        assert F(f[0], j**4) == F(2 * j * j + 1, 3 * j**3)
        for a in range(-3 * j, 3 * j + 1):
            assert max(0, f[0] - abs(a) * j * j) <= f[a] <= f[0]
            count += 1
        for p in (2, 3, 5, 7):
            assert multiply(stretch(fejer(j), p), fejer(p)) == fejer(j * p)
    return count


def spectral_weights(sizes, n):
    poly = Counter({0: 1})
    for j, m in zip(sizes, n, strict=True):
        poly = multiply(poly, stretch(squared(j), m))
    assert poly[0] == prod(squared(j)[0] for j in sizes)
    return poly


def kernel_test():
    sums = 0
    for sizes in ((3, 4), (4, 3, 4)):
        d = len(sizes)
        n = (1, 503, 503**2)[:d]
        w = spectral_weights(sizes, n)
        support = Counter(
            dot(n, v) for v in product(*(range(-2 * j, 2 * j + 1) for j in sizes))
        )
        assert max(support.values()) == 1
        vectors = [b for b in product(range(-2, 3), repeat=d) if dot(n, b) > 0]
        for p in (1, 2, 3):
            new = tuple(p * j for j in sizes)
            wp = spectral_weights(new, n)
            for r in (5, 7, 11):
                q = p * r
                fq = fejer(q)
                for b in vectors:
                    v = dot(n, b)

                    def overlap(weights, step, fq=fq, v=v):
                        return sum(
                            count * weights[-h * v // step]
                            for h, count in fq.items()
                            if (h * v) % step == 0
                        )

                    actual = overlap(w, q)
                    large = sum(
                        support[-h * v // q]
                        for h in fq
                        if h and q // gcd(h, q) > 3 and h * v % q == 0
                    )
                    small = (p - 1) * int(gcd(*b) % p == 0)
                    assert actual <= q * w[0] * (1 + small + large)
                    if p > 1:
                        lower = F(0)
                        for j in range(1 - p, p):
                            term = prod(
                                squared(m)[-j * x] for m, x in zip(new, b, strict=True)
                            )
                            lower += fq[j * r] * term
                        assert overlap(wp, r) >= lower
                        assert lower >= q * p * wp[0] * max(
                            0,
                            1
                            - sum(
                                F(3 * abs(x), 2 * m)
                                for x, m in zip(b, sizes, strict=True)
                            ),
                        )
                        # W_q-W'_q has nonnegative integral against F_q(vt).
                        assert actual * p ** (4 * d) >= overlap(wp, r)
                    sums += 1
        # Compare direct convolution with the ordered pair bound.
        for q, r in product(range(1, 11), repeat=2):
            pair = sum(
                count * w[-x * q // r] for x, count in w.items() if x * q % r == 0
            )
            mult = sum(
                count * support[-x * q // r]
                for x, count in support.items()
                if x * q % r == 0
            )
            assert pair <= mult * w[0] ** 2
            sums += 1
    return sums


def parameters():
    count = 0
    for d in range(2, 101):
        for factor in (4, 10, 100, 1000):
            delta = F(1, d * factor)
            tau = delta / (20 * d)
            theta = tau / 5
            eps = theta**3 / 256
            sigma = tau * eps / 1000
            gamma = 5 * tau
            xi = sigma / (100 * d * d)
            assert (2 * d + 4) * tau < delta
            assert (d - 1) * gamma + sigma < delta
            assert 40 * sigma < tau * eps
            assert gamma / (1 + sigma) > 4 * tau
            assert 5 * sigma < tau
            assert 16 * d * d + 1 < 100 * d * d
            assert (1000 * d * d + 4 * d + 2) * xi < 1
            assert 100 * d * d - 16 * d * d - 1 > 10 * d + 2
            assert 16 * d * d + 14 * d + 5 < 30 * d * d
            assert (1 + 20 * d) < 30 * d
            assert (100 * d * d - 1) * xi < delta
            count += 1
    return count


def sieve():
    from math import comb, factorial

    total = 0
    for ns in product(range(13), repeat=3):
        u = []
        errors = []
        for i, n in enumerate(ns):
            m = 2 + 2 * i
            u.append(sum((-1) ** j * comb(n, j) for j in range(m + 1)))
            errors.append(comb(n, m + 1))
        lower = prod(u) - sum(
            a * prod(u[:i] + u[i + 1 :]) for i, a in enumerate(errors)
        )
        assert lower <= int(sum(ns) == 0) <= prod(u)
        total += 1
    q = F(101, 100)
    assert 3 * q**3 / factorial(3) / (1 - q * q / 20) < F(2, 3)
    return total


if __name__ == "__main__":
    print("Parameter choices checked", parameters())
    print("Projected determinant checks", rank_reduction())
    print("Reduced-ratio solutions", coefficient_counts())
    print("Fejer coefficient checks", basic_kernels())
    print("Return tests and second moments", kernel_test())
    print("Sieve block counts checked", sieve())
