"""Exact arithmetic and finite periodic tests for the core gap argument."""

from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def constants():
    gamma = F(1, 10**9)
    d, tau = F("0.000051"), F("0.01")
    assert gamma + tau**2 / 2 < d
    assert d + d / tau < tau
    assert 4 * d < F("0.015") ** 2
    j = -2 * tau + 4 * tau + 2 * F("0.015") + 7 * d + 2 * d / tau
    assert j < F("0.061")

    d, tau = gamma, F(1, 10**5)
    assert d + d / tau < F("0.439")
    for k in range(1, 20):
        beta = (k + 5) * tau
        assert beta**2 >= 2 * k * d
        j = k**2 * tau + k * beta + k * (k + 5) * d / 2 + k * d / tau
        assert j <= (2 * k**2 + 16 * k) * tau
    # Sine values from the regular pentagon, with 2.23 < sqrt(5) < 2.24.
    assert F("2.23") ** 2 < 5 < F("2.24") ** 2
    pi = F(22, 7)
    assert 6 * pi / 5 < 4
    assert (5 + F("2.23")) / 8 > (3 * pi / 5 * F(1, 2)) ** 2
    assert (5 - F("2.24")) / 8 > (6 * pi / 5 * F(3, 20)) ** 2

    m = 10
    weight = [0] * (2 * m)
    for i in range(2 * m):
        for j in range(i + 1, 2 * m):
            # Both within-block and between-block products occur with
            # coefficient one after taking real parts and dividing by two.
            weight[j - i] += 1
    # Check cross and within products separately.
    cross = [0] * (2 * m)
    for i in range(m):
        for j in range(m, 2 * m):
            cross[j - i] += 1
    for k in range(1, 2 * m):
        assert cross[k] == min(k, 2 * m - k)
        assert weight[k] == 2 * m - k
        assert weight[k] - cross[k] == 2 * max(m - k, 0)
    # The two within products together give twice the within-block
    # count, while the cross terms occur once.
    sums = []
    for t in (4, 8):
        errors = [0] + [
            tau * (3 * k + 10 + t * (2 * k**2 + 16 * k)) for k in range(1, 2 * m)
        ]
        sums.append(
            sum(weight[k] * (errors[k] + errors[k - 1]) for k in range(1, 2 * m))
        )
    assert sums == [F("3.6214"), F("7.1326")]
    assert m + sums[0] < (m**2 - m * (m - 1) * F(4, 5)) * F(1, 2)
    assert m + sums[1] < (m**2 + m * (m - 1) * F(1, 5)) * F(3, 20)
    assert 2 * F(4, 5) ** 2 - 1 > F(1, 5)
    print("19 gap estimates, two error sums", *sums)


def periodic(period=7):
    tested = overlapping = 0
    for a in product(range(4), repeat=period):
        if not any(a):
            continue
        tested += 1
        # All endpoints are integers. Record the covered unit cells.
        cells = [{(c + j) % period for j in range(-r, r)} for c, r in enumerate(a)]
        keep = [
            c
            for c, r in enumerate(a)
            if r and not any(cells[c] < other for other in cells)
        ]
        n = len(keep)
        covered = set.union(*cells)
        assert set.union(*(cells[i] for i in keep)) == covered
        original = 2 * sum(a) - len(covered)
        total = 2 * sum(a[i] for i in keep)
        excess = total - len(covered)
        assert 0 <= excess <= original
        overlapping += excess > 0
        for lag in range(1, 20):
            signed = negative = 0
            for index, center in enumerate(keep):
                turns, j = divmod(index + lag, n)
                right = keep[j]
                distance = turns * period + right - center
                assert distance > abs(a[right] - a[center])
                gap = distance - a[center] - a[right]
                signed += gap
                negative += max(0, -gap)
            assert signed == lag * period - total
            assert negative <= excess
            if lag == 1:
                assert negative == excess
    print(tested, "periodic lists,", overlapping, "with surviving overlap")


if __name__ == "__main__":
    constants()
    periodic()
