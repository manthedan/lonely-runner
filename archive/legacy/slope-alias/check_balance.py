"""Finite exponent checks for averaging all three congruence counts."""

from itertools import combinations_with_replacement


def comparison(d, theta):
    # All exponents are in units of 1/(2d theta), at the limiting improvement.
    unit = 2 * d * theta
    tested = tight = 0
    branches = [0] * 4
    for y in range((unit + theta) // 4 + 1):
        n = unit - y
        for a in range(unit // 2 + 1):
            h = n - a
            for u in sorted({max(a, h), unit - a}):
                for B in range(unit + theta - 4 * y - a + 1):
                    e = unit + theta - 4 * y - a - B
                    for b4 in range(n + 1):
                        q4 = n - b4
                        outcomes = []
                        for b in range(min(B, b4) + 1):
                            q = n - b
                            D = max(0, e - q)
                            cap = u - q + max(0, h - q)
                            rank_two = min(h + u + d * D, d * e + cap) + 2 * cap
                            # Double the bounds from free.md to avoid half units.
                            twice_rank_one = 2 * (e + (d - 1) * D + u) + max(
                                -2 * q4, 2 * (h - q), u + 6 * (h - q)
                            )
                            twice_target = 2 * (e + 3 * u - n + 4 * b)
                            loss = twice_target - max(2 * rank_two, twice_rank_one)
                            assert twice_target - twice_rank_one >= (
                                min(4 * u - 2 * n + 8 * b + 2 * q4, n) - 2 * (d - 1) * D
                            )
                            assert twice_target - 2 * rank_two >= 2 * (
                                e - d * D if D else max(e, 2 * q - (d - 1) * e)
                            )
                            outcomes.append((b, loss, int(D > 0 and 2 * b >= n)))
                        for i, j, k in combinations_with_replacement(outcomes, 3):
                            total = i[0] + j[0] + k[0]
                            if total > 2 * B:
                                continue
                            # Take the smallest possible alpha_4 in the relaxed
                            # ranges, since it occurs only with a positive sign.
                            alpha = max(0, total + b4 - 2 * B)
                            triple_E = 3 * (2 * B + alpha) - 4 * total
                            assert triple_E >= 3 * b4 - total >= 0
                            gain = 18 * y + 2 * triple_E + i[1] + j[1] + k[1]
                            assert gain >= 6 * theta
                            tested += 1
                            tight += gain == 6 * theta
                            branches[i[2] + j[2] + k[2]] += 1
    return tested, tight, branches


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    tested = tight = 0
    branches = [0] * 4
    for d, step in [(2, 3), (3, 2), (4, 1), (5, 1), (6, 1)]:
        size, same, counts = comparison(d, step)
        tested += size
        tight += same
        branches = [a + b for a, b in zip(branches, counts)]
    assert tested == sum(branches) and min(branches[:3]) and not branches[3] and tight
    print("averaged exponent tests", tested, "tight", tight, "branches", *branches)


if __name__ == "__main__":
    main()
