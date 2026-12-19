"""Verify exact lift, support and period identities by direct enumeration."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise, product
from math import gcd, lcm

N = 24
DEN = 12


def reduced(speed, Q):
    g = gcd(speed, Q)
    return speed // g, Q // g


def pair_checks():
    count = 0
    for Q, v, w in product(range(1, 61), range(1, 37), range(1, 37)):
        av, bv = reduced(v, Q)
        aw, bw = reduced(w, Q)
        g = gcd(av, aw)
        A, B = av // g, aw // g
        H = max(v, w) // gcd(v, w)
        effective = max(B * bv, A * bw)
        assert gcd(A * bw, B * bv) == gcd(bv, bw)
        assert effective == gcd(bv, bw) * H
        assert (v * w // gcd(v, w) ** 2) % (A * B) == 0
        left, right = F(bv, N * av), F(bw, N * aw)
        assert max(left, right) == F(effective, N * lcm(av, aw))
        assert g * min(left, right) / (bv * bw) == F(1, N * effective)
        count += 1
    return count


def chosen_weights(speeds):
    # Assign each reduced denominator to a unique speed in the given list.
    owner = {}
    weights = {}
    for v in speeds:
        for m in range(v):
            d = gcd(m, v)
            if owner.setdefault(v // d, v) == v:
                weights[v, m] = 1 + (5 * d + v) % DEN
            else:
                weights[v, m] = 0
    return weights


def ranges(v):
    # Original interval in units of 1/(4Nv), before projection.
    return -(1 + v % 3), 3 + v % 2


def run(speeds, Q):
    assert len(set(speeds)) == len(speeds) <= N
    weights = chosen_weights(speeds)
    gamma = {}
    centers = defaultdict(int)
    band_totals = defaultdict(int)
    cap = DEN * sum(any(k % reduced(v, Q)[1] == 0 for v in speeds) for k in range(Q))
    common = gcd(*(reduced(v, Q)[1] for v in speeds))
    period = 4 * N * lcm(*speeds)
    cuts = {0, period}
    wraps = 0
    for v in speeds:
        a, b = reduced(v, Q)
        width = period // (4 * N * v)
        lower, upper = ranges(v)
        if (upper - lower) * width * Q > period:
            wraps += 1
        marks = defaultdict(int)
        for m in range(v):
            marks[b * m % a] += weights[v, m]
        for h in range(a):
            z = F(h, a)
            direct = 0
            for k in range(Q):
                if (h + a * k) % b == 0:
                    direct += weights[v, ((h + a * k) // b) % v]
                    assert (z.denominator * k + z.numerator) % b == 0
            assert direct == marks[h] == marks[gcd(h, a) % a]
            # All projected weights are in units of 1/(Q * DEN).
            gamma[v, h] = direct
            centers[z] += direct
            band_totals[v.bit_length() - 1, z] += direct
            for edge in (lower, upper):
                cuts.add((h * (period // a) + edge * width * Q) % period)

    assert max(centers.values()) <= cap <= DEN * Q // common
    for (index, z), value in band_totals.items():
        assert value == band_totals[index, F(1, z.denominator) % 1]
    J = sum(
        F(value**2, 2 * N * 2**index * Q * DEN**2)
        for (index, z), value in band_totals.items()
    )
    assert J <= F(len(speeds) * max(band_totals.values()), N * Q * DEN)

    # s = num / den at each endpoint and one point in every open cell.
    den = 2 * period
    cuts = sorted(cuts)
    points = [2 * cut for cut in cuts]
    points += [a + b for a, b in pairwise(cuts)]
    tests = 0
    for v in speeds:
        a, b = reduced(v, Q)
        lower, upper = ranges(v)
        width = den * Q // (4 * N * v)
        for num in points:
            raw = 0
            for k in range(Q):
                m, offset = divmod(v * (num + k * den) + den * Q // 2, den * Q)
                if lower * width * v <= offset - den * Q // 2 <= upper * width * v:
                    raw += weights[v, m % v]
            first = -((upper * width - num) * a // den)
            last = (num - lower * width) * a // den
            projected = sum(gamma[v, h % a] for h in range(first, last + 1))
            assert raw == projected
            tests += 1
    return len(gamma), len(centers), wraps, tests


def main():
    lists = [(1, 2, 3, 4), (2, 4, 6, 8, 10, 12), (3, 9, 6, 15), (6, 10, 15, 21)]
    cases = [
        run(order, Q)
        for speeds in lists
        for order in (speeds, speeds[::-1])
        for Q in (*range(1, 25), 35, 42, 60, 105, 180, 504)
    ]
    gamma, centers, wraps, tests = map(sum, zip(*cases))
    print("pairs and moduli", pair_checks())
    print("lists and moduli", len(cases))
    print("projected marks", gamma)
    print("support caps", centers)
    print("rows longer than a period", wraps)
    print("open-cell and endpoint comparisons", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This audit requires assertions.")
    main()
