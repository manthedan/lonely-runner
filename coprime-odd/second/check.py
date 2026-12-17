"""Exact arithmetic for the short rank calculation, moments and Fourier constants."""

from fractions import Fraction as Q

# Multiplicities of L(a,b), R(a,b), followed by box constraints.
# The latter are (index, multiplicity, upper endpoint).
CASES = [
    (1, 1, 1, 62,
     [(-1, 0, 12)], [(0, 0, 25)],
     [(-1, 14, 1), (1, 62, Q(1, 5)), (2, 37, Q(1, 5))], Q(1, 60)),
    (2, 3, 2, 93,
     [(-2, -1, 18), (-2, 0, 9), (-2, 1, 12), (-1, -1, 9)],
     [(-1, 1, 57), (0, 0, 36), (0, 1, 12)],
     [(3, 31, Q(1, 5))], Q(1, 310)),
    (4, 7, 7, 31,
     [(-7, -6, 6), (-7, -5, 6), (-7, -1, 1), (-6, -5, 6),
      (-6, -2, 5), (-6, -1, 3), (-6, 0, 5), (-6, 1, 6),
      (-5, -5, 6), (-5, -4, 6), (-5, -1, 1), (-4, -3, 3)],
     [(-4, 3, 23), (-3, 2, 31), (-2, 1, 22), (-1, 0, 26), (0, 1, 1)],
     [], Q(11, 186)),
]


def rank_sums():
    used = set()
    for lo, hi, k, scale, low, regular, boxes, margin in CASES:
        for t in range(lo, hi + 1):
            assert t not in used and 1 <= k <= 9 and t <= 2*k + 2
            used.add(t)
            row = dict.fromkeys(range(-k, 2*k + 2), 0)
            bound = 0
            for pairs, last, rhs in [(low, Q(31, 6), 2), (regular, 1, Q(7, 6))]:
                for a, b, weight in pairs:
                    c = 2 - a - b
                    assert a <= b <= c and b < t and weight >= 0
                    assert c >= t if pairs is low else c <= 2 or c < t
                    row[a] += weight
                    row[b] += weight
                    row[c] += weight * last
                    bound += weight * rhs
            for i, weight, rhs in boxes:
                assert rhs >= (1 if i < t else Q(1, 5)) and weight >= 0
                row[i] += weight
                bound += weight * rhs
            # Nonnegative prefix differences suffice on every decreasing nonnegative list.
            prefix = 0
            for i, value in row.items():
                prefix += value - scale * (Q(13, 31) if i == -k else 1)
                assert prefix >= 0
            assert k + Q(13, 31) - Q(bound, scale) == margin > 0
    assert used == set(range(1, 8))
    assert Q(13, 30) - Q(8, 45) - Q(13, 31)*Q(11, 18) == -Q(1, 1395)


def arithmetic():
    moment = Q(5, 3)
    for p, limit in [(7, "1.35"), (13, "1.07"), (19, "1.03")]:
        factor = 1 + (Q(p, p-1)**8 - 1) / p
        assert factor < Q(limit)
        moment *= Q(limit)
    assert moment < 4
    assert 1 + Q(5, 21) + 10 * Q(5, 26)**8 < 2
    assert 8 * (Q(6, 5)*Q(11, 30))**8 < Q(".012")
    assert Q(1, 6) + Q(".012") < Q(1, 5)
    d = Q(".212")
    assert 4 * (3*d)**8 + 8 * (6*d/5)**8 < Q(".108") < d
    assert Q(7, 6) + Q(21, 4) + Q(35, 2) < 24

    pi_low, pi_high = Q("3.1415926"), Q("3.1415927")
    assert (Q(".095") + (1+Q("1.43")/3)/58)/(1-(pi_high/29)**2/6) < Q(".121")
    assert 3 < Q("1.7321")**2
    assert Q("1.7321") / (4*pi_low*(1-(2*pi_high/29)**2/6)) < Q(".139")
    assert 1 / (3*pi_low*(1-(3*pi_high/29)**2/6)) < Q(".109")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rank_sums()
    arithmetic()
    print("All three rank sums, the block margin, the moment and Fourier bounds passed.")
