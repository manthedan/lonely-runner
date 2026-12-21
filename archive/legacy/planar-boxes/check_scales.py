"""Verify explicit exponent margins and all clipping cases with rationals."""

from fractions import Fraction as F
from itertools import product

sigma = F(1, 10**14)
rho = F(1, 10**10)  # exponent loss in T for r^{-1}
U = 10**6
M = 10**9  # lower exponent bound for X and Y
I = M - 1
local_gain = 500000


def parameter_checks():
    assert (1 - F(".9999")) / sigma > M
    assert F(".49") / sigma > M
    assert F(".49") * (1 + sigma / 2) < F(".5")
    assert I > 13 * U
    assert 2000 * rho < F(1, 10)
    assert 1 - rho > F(".5")
    assert 2 * rho + 2 - 9 * U < -10

    # Regular arcs at large denominators
    assert max(U - M, -I, -50 * U) + 3 * U <= -47 * U
    assert -47 * U + 2 * 3 * U < -40 * U
    assert 2 - 20 + 2 * 3 <= -12
    assert 2 + 9 + 3 * 50 + 2 <= 163
    assert 163 * U - M < -U
    assert 2 * U + 44000 + max(-9 * U, 2 * U - I, 3 * U - M) < -2 * U
    assert 25 * U - M < -2 * U

    # Intermediate region. The dual denominator is at least X/U^5.
    assert 2 * rho + 5 * U + max(5 * U - M, 1 - M) < -local_gain
    assert 2 * rho + 20000 - U < -local_gain
    assert 4 * rho + 4 - F(local_gain, 2) < -1

    # Off-diagonal and the three large parts
    assert 4 * 10000 - M < 0
    assert 63000 - 2 * U < -1
    assert 42000 - local_gain < -1
    assert 2 * 10000 < 21000 < M
    print("parameter margins pass")


def clipping_checks():
    powers = [10000, 1000, 100, 10, 1]
    counts = [0, 0, 0, 0]
    largest = -10
    for triple in product(range(6), repeat=3):
        # Four internal ranges between consecutive thresholds.
        gap = next(j for j in range(1, 5) if j not in triple)
        a, b = powers[gap - 1 : gap + 1]
        assert a == 10 * b
        d = 4 * b
        assert 4 <= d <= 4000
        assert max(-20000, d - 20000, 2 * d - M) < -d
        small = sum(j < gap for j in triple)
        counts[small] += 1
        if small >= 2:
            loss = 4 * rho + F(max(2 * d - a, -d), 2)
        elif small == 1:
            diagonal = 3 * rho + F(d + 2 * b - a, 2)
            off_diagonal = 2 * rho + F(2 * b - d, 4)
            loss = max(diagonal, off_diagonal)
        else:
            loss = 4 * rho + 3 * b - 10000
        assert loss < F(-1, 4)
        largest = max(largest, loss)
    print(f"clipping triples {sum(counts)}, by number of small parts {counts}")
    print(f"largest tested exponent {largest}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    parameter_checks()
    clipping_checks()
