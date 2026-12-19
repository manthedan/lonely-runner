"""Exact scalar and finite Fourier checks for the sampling inequalities."""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product


def moment_checks():
    laws = 0
    sharp = 0
    for sample in combinations_with_replacement(range(9), 6):
        laws += 1
        p = Q(sample.count(0), len(sample))
        mu = Q(sum(sample), len(sample))
        b = Q(sum(x * (x - 1) for x in sample), len(sample))
        for lam in (Q(1, 2), Q(1), Q(4)):
            value = sum(1 / (lam + x) for x in sample) / len(sample)
            j = int(b / (mu - 1)) if p == 0 and mu > 1 else 3
            assert j >= 2
            denom = (lam + 1) * (lam + j) * (lam + j + 1)
            top = (lam + j) * (lam + j + 1) - (mu - 1) * (lam + 2 * j + 1) + b
            assert value <= (top + j * (j + 1) * p / lam) / denom
            if p == 0 and mu > 1:
                high = (b - j * (mu - 1)) / j
                low = (mu - 1 - j * high) / (j - 1)
                single = 1 - high - low
                assert min(high, low, single) >= 0
                exact = single / (lam + 1) + low / (lam + j) + high / (lam + j + 1)
                assert exact == top / denom
                sharp += 1
    print("Integer laws", laws, "sharp mixtures", sharp)


def quadratic_value(matrix, target):
    n = len(target)
    rows = [list(map(Q, row)) + [Q(b)] for row, b in zip(matrix, target)]
    for i in range(n):
        assert rows[i][i] > 0
        denom = rows[i][i]
        rows[i] = [x / denom for x in rows[i]]
        for j in range(n):
            if i != j:
                mul = rows[j][i]
                rows[j] = [a - mul * b for a, b in zip(rows[j], rows[i])]
    return sum(row[-1] * b for row, b in zip(rows, target))


def fourier_checks():
    # The real Fourier coordinates at the four quarter-period times.
    vectors = ((1, 1, 1, 1), (1, 0, -1, 0), (0, 1, 0, -1), (1, -1, 1, -1))
    tests = 0
    for values in product(range(4), repeat=4):
        for size in (3, 4):
            for cells in combinations(range(4), size):
                old = 0
                for count in (1, 3, 4):
                    if count > size:
                        continue
                    a = vectors[:count]
                    target = [sum(v[j] for j in cells) for v in a]
                    gram = [
                        [sum((1 + values[j]) * v[j] * w[j] for j in cells) for v in a]
                        for w in a
                    ]
                    score = quadratic_value(gram, target) / size
                    exact = sum(Q(1, 1 + values[j]) for j in cells) / size
                    assert old <= score <= exact
                    if count == size:
                        assert score == exact
                    old = score
                    tests += 1
    print("Fourier matrices", tests)


def kernel_checks():
    tested = 0
    for m in range(1, 51):

        def phi(k, m=m):
            return max(m - abs(k), 0)

        for k in range(-2 * m, 2 * m + 1):
            convolution = sum(phi(k - j) * phi(j) for j in range(-m, m + 1))
            assert 8 * convolution >= m * m * phi(k)
            tested += 1
    print("Kernel coefficients", tested)


if __name__ == "__main__":
    moment_checks()
    fourier_checks()
    kernel_checks()
