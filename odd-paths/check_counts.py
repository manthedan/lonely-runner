"""Finite compression of transformed rows and integer exponent comparisons."""

from collections import Counter


def counts():
    totals = [0, 0, 0, 0]
    for X in (72, 105, 191, 301):
        for R in range(2, 12):
            for typ in range(3):
                factor = {
                    t: R + ((t + typ) * (7 + typ) + t * t) % R
                    for t in range(X)
                    if (t * t + 3 * t + typ) % 5 < 3
                }
                cells = Counter(t * r % X // R for t, r in factor.items())
                assert max(cells.values()) <= 4 * R**2
                h = (max(cells.values()) + 1) // 2
                keep = {z for z, c in cells.items() if c >= h}
                for Z in (1, 2, 4, 7):

                    def close(n, T, X=X):
                        return min(n % X, (-n) % X) <= T

                    B = Counter(
                        {
                            d: sum(close(d * t, 2 * R * Z) for t in factor)
                            for d in range(1, 2 * R * Z + 1)
                        }
                    )
                    lhs = rhs = 0
                    for d in range(1, Z + 1):
                        n = sum(close(d * z * R, R * Z) for z in keep)
                        assert h * n <= sum(B[d * r] for r in range(R, 2 * R))
                        lhs += (h * n) ** 2
                        rhs += R * sum(B[d * r] ** 2 for r in range(R, 2 * R))
                    assert lhs <= rhs
                    totals[0] += 1
                    totals[1] += len(keep)
                    totals[2] += lhs > 0
                    totals[3] += h > 1
    return totals


def lengths():
    even = odd = dense = 0
    for J in range(4, 31):
        n = 6 * J * (J + 1)
        cap = min(3 * n - 5 * n // J, 3 * n - 6 * n // (J + 1)) - n
        ss = {1, n // (J + 1) - 1, n // (J + 1), n // (J + 1) + 1, n // J - 1, n // J}
        for s in sorted(ss):
            for f in {0, 1, min(n // J - s, s)}:
                if f > s or s + f > n // J:
                    continue
                for b in {1, cap // 2, cap - 1, cap}:
                    k = 2
                    while 2 * (k - 1) * s + (k - 2) * f <= b:
                        k += 1
                    if (k + 1) * s - n - (k - 1) * f < 0 and (
                        2 * k - 1
                    ) * s - n - b - f < 0:
                        even += 1
                        continue
                    assert f == 0 and n % s == 0
                    assert 2 * n - 6 * s <= b <= 2 * n - 5 * s
                    dense += 1
                    k = n // s - 2
                    for e in range(1, s):
                        assert (
                            max(
                                b + e - 2 * k * s,
                                e + (k + 1) * s - n,
                                (2 * k + 1) * s - n - b,
                                b + 3 * e + 2 * s - 2 * n,
                            )
                            < 0
                        )
                        odd += 1
    return even, odd, dense


if __name__ == "__main__":
    print("Systems, retained clusters, nonzero and multiple", *counts())
    print("Even, odd and dense cases", *lengths())
