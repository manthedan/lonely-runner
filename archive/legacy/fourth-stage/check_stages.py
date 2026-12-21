"""A fourth-stage arithmetic replay. Use python3 -IB."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def central_count(k, d):
    m = k * d // 2
    return sum(
        (-1) ** i * comb(k, i) * comb(m - i * (d + 1) + k - 1, k - 1)
        for i in range(m // (d + 1) + 1)
    )


def representative(s):
    rev = s[::-1]
    return min(s, rev, tuple(1 - b for b in s), tuple(1 - b for b in rev))


def clipped(k, d):
    """Return the sum of clipped orders for one word in each symmetry orbit.

    A state at minimum r is a polynomial counting prefixes by exponent sum.
    To speed up its convolutions, evaluate it in a power-of-two base exceeding
    the total number of all exponent vectors. The digits of each sum and
    product are then exactly its coefficients, with no carries. Exponents
    above k*d/2 can be discarded since subsequent increments are nonnegative.
    """
    target = k * d // 2
    bits = ((d + 1) ** k).bit_length() + 1
    mask = (1 << bits) - 1
    trunc = (1 << (bits * (target + 1))) - 1
    totals = {s: 0 for s in product((0, 1), repeat=k - 1) if s == representative(s)}
    prefixes = {s[:i] for s in totals for i in range(1, k)}

    def append(s, dp, t):
        # suffix[r] sums the states whose old minimum is at least r.
        suffix = [0] * (d + 2)
        for r in range(d, -1, -1):
            suffix[r] = suffix[r + 1] + dp[r]
        # Reuse this prefix across the two possible next bits. At the last
        # position choose the previous bit as a dummy and discard the minimum.
        for bit in (0, 1) if len(s) < k - 1 else (s[-1],):
            word = s + (bit,)
            if len(word) < k and word not in prefixes:
                continue
            nxt = [0] * (d + 1)
            for r in range(d + 1):
                # A strict drop to r fixes the new exponent. The test uses
                # the old bit, with the old minimum at least t-old_distance.
                old_distance = r if bit == s[-1] else d - r
                lower = max(r + 1, t - old_distance)
                exponent = r if not bit else d - r
                value = suffix[lower] << (bits * exponent) if lower <= d else 0

                # Alternatively the old minimum was r already. The allowed
                # new distances (using the new bit) form the interval [l,h].
                if bit == s[-1]:
                    l, h = max(r, t - r), d
                else:
                    l, h = r, min(d, d - t + r)
                if l <= h and dp[r]:
                    first = l if not bit else d - h
                    # Convolve with z^first (1+z+...+z^(h-l)) at z=2^bits.
                    length = bits * (h - l + 1)
                    run = ((dp[r] << length) - dp[r]) // mask
                    value += run << (bits * first)
                nxt[r] = value & trunc
            if len(word) < k:
                append(word, nxt, t)
            else:
                totals[s] += (sum(nxt) >> (bits * target)) & mask

    for t in range(1, 2 * d + 1):
        # Every representative starts at zero, so the first distance is e_1.
        append((0,), [1 << (bits * r) for r in range(d + 1)], t)
    return totals


def small_checks():
    tested = 0
    for k, d in ((4, 2), (4, 4), (5, 2), (5, 4), (6, 2), (7, 2), (8, 2)):
        totals = clipped(k, d)
        mon = [e for e in product(range(d + 1), repeat=k) if 2 * sum(e) == k * d]
        assert len(mon) == central_count(k, d)
        for s in product((0, 1), repeat=k - 1):
            count = sum(
                min(
                    abs(e[i] - d * s[i]) + abs(e[j] - d * s[j - 1])
                    for i in range(k)
                    for j in range(i + 1, k)
                )
                for e in mon
            )
            assert totals[representative(s)] == count
            tested += 1
    return tested


if not __debug__:
    raise RuntimeError("Enable assertions")


A = F(8528094367435635, 3010511040874706)
B = F(1019577625654783815, 372499488388604182)


def central(k):
    return sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    ) / factorial(k - 1)


def sliding(n, k, support):
    sets = [frozenset(slots[i] for i in support) for slots in combinations(range(n), k)]
    entire = frozenset().union(*sets)
    assert len(entire) >= len(support) + n - k
    for missing in entire:
        solved = missing if missing in sets[0] else min(sets[0])
        known = set(sets[0] - {solved})
        assert missing not in known
        assert len(known) == len(support) - 1
        while True:
            new = set(known)
            for slots in sets:
                if len(slots - known) == 1:
                    new.update(slots)
            if new == known:
                break
            known = new
        assert known == entire
    return len(entire)


def initial(k, n, targets):
    checks = 0
    for s in range(2, k + 1):
        for slots in combinations(range(k), s):
            count = sliding(n, k, slots)
            consecutive = slots[-1] - slots[0] == s - 1
            rank_three = consecutive and s >= 5
            if rank_three:
                # With any three pivots omitted in the central window,
                # recover them all and then slide to its two ends.
                assert count >= s + 1
                checks += len(list(combinations(range(s + 1), 3)))
            r = s - 2 - rank_three
            assert count >= targets.get(r, 0)
            checks += 1
    return checks


def exterior(n, k, slots, missing):
    interval = set(slots) | {i + 1 for i in slots}
    outside = set(range(k)) - set(slots)
    a = k - len(slots)
    assert len(interval) == len(slots) + 1 and len(outside) == a
    cases = 0
    for h0 in range(1, a + 1):
        for active in combinations(outside, h0):
            omit = min(interval) if h0 < a else min(set(range(n)) - interval)
            extended = [i for i in range(n) if i != omit]
            extra = {extended[j] for j in active} - interval
            assert 1 <= len(extra) < a
            pivot = missing if missing in extra else min(extra)
            recorded = extra - {pivot}
            assert missing not in recorded
            count = len(extra | interval)
            cost = len(slots) - 2 + len(recorded)
            assert (count, cost) in ((7, 3), (8, 4))
            cases += 1
    return cases


def later(k):
    n = k + 1
    tests = 0
    for s in range(2, k - 1):
        for slots in combinations(range(k), s):
            count = sliding(n, k, slots)
            consecutive = slots[-1] - slots[0] == s - 1
            if s >= 5 and consecutive:
                for missing in range(n):
                    tests += exterior(n, k, slots, missing)
                assert s - 3 <= 2 or s + 1 >= 7
            elif s == 6:
                assert count >= 8
            elif s == 5:
                assert count >= 7
            tests += 1

        # A success only on k+1 positions permits direct additions to
        # the support so that k-2 known slopes recover all the others.
        for slots in combinations(range(n), s):
            for i in range(n):
                extra = sorted(set(range(n)) - set(slots) - {i})[: k - 2 - s]
                assert i not in extra and len(slots) + len(extra) == k - 2
                assert s - 2 + len(extra) == k - 4
                tests += 1
    return tests


def main():
    d = 160
    n = central_count(6, d)
    w = (6 * d * n - (d + 1) ** 6 + n) // 2
    m = max(clipped(6, d).values())
    assert (n, w, m) == (59497632593, 19880475308456, 4428487292708)
    c6 = F(12 * d * n - 5 * m, 2 * (w - m))
    assert c6 == F(23023254528755, 7725994007874)
    assert central(5) == F(115, 192) and central(6) == F(11, 20)
    m0 = central(5) / (5 * central(6))
    w0 = 3 - 1 / (2 * central(6))
    assert (6 - F(11, 5) * m0) / (w0 - m0) < F("2.948") < c6
    c7, c8 = A, B
    b = (5 + c6 + c7 + c8) / 5
    mu = b - F(1, 2**13)
    rho7 = F(82418, 29689)
    rho6 = F(66, 23)
    sig6 = F(374, 127)
    assert F(2416, 893) < mu < b < F("2.71") < c8 < rho7 < c7 < rho6 < sig6 < c6 < 3
    costs = [
        9 + c7 - 4 * mu + (3 - c7) * (1 - mu / rho7),
        9 + c7 - 4 * mu + (2 - c7) * (1 - mu / rho7),
        3 * (3 - mu) + 2 * (1 - mu / rho6),
        3 * (3 - mu) + (1 - mu / sig6),
        3 * (3 - mu),
    ]
    assert all(c < F(limit, 1000) for c, limit in zip(costs, [998, 978, 982, 951, 871]))
    assert 5 / (c6 + c7 + c8 - 5) < F("1.409")
    assert b + F(1, 2) > rho7 * F(9, 8)
    assert c8 < F(11, 4)
    for k, cap in ((6, m), (7, 576095161483666), (8, 76470199109661295)):
        if k >= 7:
            assert (d + 1) ** (k - 6) * sum(j**5 for j in range(1, d + 1)) < cap
        rows = central_count(k, d)
        twice_w = k * d * rows - (d + 1) ** k + rows
        assert twice_w > k * d * rows // 2 + cap
    print("Direct clipping examples", small_checks())
    counts = [initial(8, 9, {5: 9, 4: 8, 3: 7}), initial(7, 8, {4: 8})]
    counts.extend(later(k) for k in (8, 7, 6))
    print("Six-row threshold", c6)
    print("Height bound", b, float(b))
    print("Support and pivot checks", counts)
    print(
        "Upper bounds on shorter schedule costs, thousandths",
        [int(c * 1000) + 1 for c in costs],
    )


if __name__ == "__main__":
    main()
