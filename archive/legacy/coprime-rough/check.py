"""Exact certificate for the two conditional triple bounds and prime sums.

Run with python3 -IB check.py.
"""
from fractions import Fraction as F
from math import isqrt

# Each table consists of the nonzero range of the x and y weights
# (indexed from 1), then the penalty (indexed from 0). They are in
# units of 1/100000. Missing entries at the end of each row are zero.
EARLY = (
    (0, 0, 0, 22273, 30796, 15071, 14234, 34434),
    (0, 13762, 26407, 16745, 15908, 15071, 23265, 7345),
    (100000,) * 9 + (94996, 89992, 84646, 74599, 64553, 54506,
                    44459, 34412, 24365, 14318, 7590, 3524),
)
LATE = (
    (0,) * 14 + (131250,),
    (31154, 41719, 36030, 31304),
    (100000,) * 18 + (83747, 67493, 46905, 26316, 12501),
)
LIMITS = (
    (F('8.64'), F('41.5'), F('9.8')),
    (F('5.12'), F(102), F(71)),
)


def verify_table(table, bounds):
    def weights(row, length):
        assert len(row) <= length and min(row) >= 0
        return [F(v, 100000) for v in row + (0,) * (length - len(row))]

    a, b, r = (weights(row, n) for row, n in zip(table, (23, 23, 25)))
    assert r[23] == r[24] == 0 and r == sorted(r, reverse=True)

    def gains(weight):
        def score(i):
            return sum(
                w * F(24 * (i - j), i * (24 - j))
                for j, w in enumerate(weight, 1) if i > j
            )

        return list(map(score, range(25)))

    x, y = gains(a), gains(b)
    for i in range(25):
        for j in range(25 - i):
            for k in range(25 - i - j):
                assert x[i] + y[j] + y[k] + r[i + j + k] >= 1

    X, Y, D = bounds
    xcost = ycost = F(0)
    for j, (a_j, b_j) in enumerate(zip(a, b), 1):
        t = F(24 - j, j)
        xcost += a_j * min(F(3, 2) * (t + F(3, 4))**2 / t,
                           F(5, 2) + 7 * t / 3)
        ycost += 2 * b_j * 3 * (t + F(3, 8))**2 / t
    dcost = sum((r[i] - r[i + 1]) * 24**2 / ((24 - i) * (23 - i))
                for i in range(23))
    assert xcost <= X and ycost <= Y and dcost <= D
    print("Checked triple costs", *(str(v) for v in (xcost, ycost, dcost)))


def primes(n):
    sieve = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for j in range(p*p, n + 1, p):
                sieve[j] = 0
    return [p for p in range(29, n + 1) if sieve[p]]


def verify_iteration(type_three):
    n, scale = 100000, 10**14
    ps = [p for p in primes(n) if not type_three or p % 3 == 1]
    s = F(sum((scale + p*p - 1) // (p*p) for p in ps), scale) + F(1, n)
    if type_three:
        M, L, target = F('0.0042'), F(1, 6), F(3, 10**8)
        assert ps[0] == 31
    else:
        M, L, target = F('0.00845'), F('0.078'), F(1, 10**7)
        assert ps[0] == 29
    assert s < M
    factor = F(ps[0], ps[0] - 1)
    Z = (None, None, F(1), F('2.4'), F(7), F(44), F(520), F(5350),
         F(32000), F(57000))
    for j in range(2, 9):
        X, Y, D = LIMITS[int(j >= 4)]
        R = Y + F(45, 2) * D * L
        u, v = Z[j], Z[j + 1]
        assert 2 * v <= ps[0] * u
        tail = M * v + sum((u * p - v) / (p*p) for p in ps[:j - 1])
        assert factor * (X * tail + R * M) < u
        error = F(4100, 10**16) if not type_three else F(0)
        assert factor * (X * tail + R * M) + Z[9] * F(45, 2) * D * error < u
        if j == 2:
            base = factor * (X + R) * M**2 / Z[9]
            assert base < target
            if not type_three:
                assert base + M * F(45, 2) * D * error < F(9, 10**8)
    print("Checked seven iterations, prime sum below", M, "target", target)


def verify_local():
    # Strict lower and upper bounds via the exponential series.
    def bounds(x):
        low = term = F(1)
        for j in range(1, 41):
            term *= x / j
            low += term
        assert x < 41
        return low, low + term * x / (41 - x)

    assert bounds(F(49, 28))[1] < 7
    assert 350 * F(29, 28) * F("0.00845") < F("3.1")
    assert bounds(F("3.1"))[1] < 24
    eta = F(4, 5)
    assert 8 * 24 * F(20, 9) * F(50, 49) * eta**49 < F(1, 100)
    assert F(81, 100) * 5 > F(400, 99)
    assert 24 * F(81, 100)**50 < F("0.001")
    assert 5 * eta + 2 * (1 - F("0.81") - F("0.001")) > F(400, 99)
    assert 48 * F("0.9")**50 < F(4, 15)
    assert F(2, 99) + F(1, 5) < F(4, 15)
    assert F("1.004") * F(50, 644) < F("0.078")
    assert 251 * 16 < 4100
    assert F(9, 10) < (1 - F(1, 10000))**2
    h = F(1, 500)
    assert 3 * eta > F(200, 99) + F(100, 99) * h
    assert 8 * eta > F(600, 99) + F(100, 99) * h
    assert (2 + h) / 99 + 2 - 3 * eta < -h
    assert 48 * eta**49 < F("0.001")
    assert F(1011, 989) < F(21, 20)
    print("Checked local and near-equality bounds")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so assertions are active.")
    verify_table(EARLY, LIMITS[0])
    verify_table(LATE, LIMITS[1])
    verify_iteration(False)
    verify_iteration(True)
    verify_local()
