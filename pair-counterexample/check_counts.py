"""Exact diagnostic cases for recurrence and rotation estimates."""

from itertools import product
from math import gcd


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    # Center distances in a common circle of integer period.
    period = 2**9 * 3 * 5 * 7
    tests = 0
    for i, j in product(range(5), repeat=2):
        ni, nj = (3, 4, 5, 6, 7)[i], (3, 4, 5, 6, 7)[j]
        a, b = period // (8 * 2**i), period // (8 * 2**j)
        overlap = same = 0
        for u in range(ni):
            for v in range(nj):
                delta = (u * (period // ni) - v * (period // nj)) % period
                delta = min(delta, period - delta)
                length = max(0, min(2 * a, 2 * b, a + b - delta))
                if delta == 0:
                    same += length
                else:
                    overlap += length
        assert same == gcd(ni, nj) * 2 * min(a, b)
        assert overlap * period <= 4 * ni * nj * a * b
        tests += 1
    print("recurrence grids", tests)

    intervals = prefixes = 0
    for period in (47, 59, 73):
        for numerator in range(1, period):
            for bound in (7, 13, 23):
                for q in range(1, bound + 1):
                    a = (q * numerator + period // 2) // period
                    if abs(q * numerator - a * period) * bound <= period:
                        break
                else:
                    raise AssertionError("Missing Dirichlet approximation")
                assert gcd(a, q) == 1
                for start in (0, 3, 18, 42):
                    for width in (2, 11, 27):
                        count = old = 0
                        for y in range(1, period + 1):
                            count += (numerator * y - start) % period < width
                            if y % q == 0:
                                assert (
                                    abs((count - old) * period - q * width)
                                    <= 4 * period
                                )
                                old = count
                                intervals += 1
                            error = abs(count * period - y * width)
                            assert error <= 4 * period * (1 + y // q) + q * width
                            prefixes += 1
    print("rotation tests", intervals, "complete blocks", prefixes, "prefixes")


if __name__ == "__main__":
    run()
