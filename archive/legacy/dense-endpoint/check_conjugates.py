"""Integer replay for four omitted positions in ten slots."""

from fractions import Fraction
from itertools import combinations, islice, permutations
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")

K = 10
HALF = 5
SCALE = 2048
LANE = 24
GUARD = 1 << (LANE - 1)
LOW = (1 << 10) - 1
MOD = (1 << LANE) - 1
BATCH = 2000
assert BATCH * 4 * SCALE < MOD
SPECIAL = [(3, 7), (7, 15), (14, 30), (30, 62)]


def slice_ranks():
    volume = sum((-1) ** a * comb(K, a) * (HALF - a) ** 9 for a in range(HALF))
    moments = []
    for r in range(K + 1):
        v = Fraction(0)
        for a in range(r + 1):
            for b in range(K - r + 1):
                A, B = HALF - a - b, r - a
                if A <= 0:
                    continue
                integral = Fraction(A**10 - max(0, A - B) ** 10, 10 * B) if B else A**9
                v += (-1) ** (a + b) * comb(r, a) * comb(K - r, b) * integral
        moments.append(v / volume)
    expected = [
        sum(
            (-1) ** (r - j) * comb(r - 1, j - 1) * comb(K, r) * moments[r]
            for r in range(j, K + 1)
        )
        for j in range(K, 0, -1)
    ]
    assert expected == sorted(expected)
    assert all(u + v == 1 for u, v in zip(expected, reversed(expected)))
    for j in (0, 8):
        expected[j] = expected[j + 1] = (expected[j] + expected[j + 1]) / 2
    table = [round(z * SCALE) for z in expected]
    assert all(abs(z * SCALE - v) <= Fraction(1, 2) for z, v in zip(expected, table))
    print("Rank means", table, "/", SCALE)
    return table, Fraction(volume, factorial(9))


def reverse(s):
    return int(f"{s:07b}"[::-1], 2)


def orbit_single(s):
    return min(s, 127 - s, reverse(s), 127 - reverse(s))


def orbit_pair(s, t):
    return min(
        tuple(sorted((f(s), f(t))))
        for f in (
            lambda x: x,
            lambda x: 127 - x,
            reverse,
            lambda x: 127 - reverse(x),
        )
    )


def rank_orderings():
    # Within each joined pair of ranks keep its two labels in increasing order.
    for p in permutations(range(K)):
        if p[0] < p[1] and p[8] < p[9]:
            x = [0] * K
            for r, i in enumerate(p):
                x[i] = r
            yield x


def clipping(points, table):
    length = len(points)
    unit = ((1 << (LANE * length)) - 1) // MOD
    high = GUARD * unit
    values = [[None] * 2 for _ in range(K)]
    for i in range(K):
        z = int.from_bytes(
            b"".join(table[p[i]].to_bytes(3, "little") for p in points), "little"
        )
        values[i][0] = (z << 10) + (unit << i)
        values[i][1] = ((SCALE * unit - z) << 10) + (unit << i)

    # Each lane stores 1024 times the cost plus the chosen subset bit mask.
    # Fields below GUARD cannot borrow across the higher bit in this comparison.
    def minimum(a, b):
        mask = (high + a - b) & high
        mask -= mask >> (LANE - 1)
        return a ^ ((a ^ b) & mask)

    costs = [None] * 128

    def visit(g, word, base):
        for bit in range(2):
            z = word + (bit << g)
            current = [0]
            for j in range(4):
                x = current[-1] + values[g + j][bit]
                current.append(minimum(x, base[j + 1]) if g else x)
            if g == 6:
                costs[z] = current[-1]
            else:
                visit(g + 1, z, current)

    visit(0, 0, None)
    return costs, minimum, unit


def single_tables(table, words):
    dist = [table, [SCALE - u for u in table]]
    ans = {}
    for s in words:
        z = [None] * 1024
        for I in combinations(range(K), 4):
            mask = sum(1 << i for i in I)
            ds = [dist[(s >> (i - j)) & 1] for j, i in enumerate(I)]
            gaps = sum(1 << g for g in {i - j for j, i in enumerate(I)})
            z[mask] = (*I, *ds, [0, 0, 0, 0], gaps)
        ans[s] = z
    return ans


def accumulate(points, data, u, other=None, diff=0):
    raw = u.to_bytes(3 * len(points), "little")
    both = other is not None
    if both:
        raw2 = other.to_bytes(3 * len(points), "little")
    excess = 0
    for j, p in enumerate(points):
        i = 3 * j
        m = raw[i] + ((raw[i + 1] & 3) << 8)
        a, b, c, d, t0, t1, t2, t3, out, gaps = data[m]
        if both:
            m2 = raw2[i] + ((raw2[i + 1] & 3) << 8)
            c1 = (raw[i + 1] >> 2) + (raw[i + 2] << 6)
            c2 = (raw2[i + 1] >> 2) + (raw2[i + 2] << 6)
            if gaps & diff:
                a, b, c, d, t0, t1, t2, t3, out, gaps = data[m2]
                c1, c2 = c2, c1
            if gaps & diff or c1 * 7 > 8 * min(c1, c2):
                continue
            excess += c1 - min(c1, c2)
        out[0] += t0[p[a]]
        out[1] += t1[p[b]]
        out[2] += t2[p[c]]
        out[3] += t3[p[d]]
    return excess


def discounts(data):
    return sum(min(a[-2]) for a in data if a)


def evaluate(table):
    words = [s for s in range(128) if s == orbit_single(s)]
    pairs = [
        (s, t) for s, t in combinations(range(128), 2) if (s, t) == orbit_pair(s, t)
    ]
    print("Cases", len(words), len(pairs))
    odds = single_tables(table, words)
    extras = single_tables(table, [s for s, t in SPECIAL])
    sums = {pair: 0 for pair in pairs}
    excess = {s: 0 for s, t in SPECIAL}
    it = rank_orderings()
    n = 0
    while points := list(islice(it, BATCH)):
        n += len(points)
        costs, minimum, unit = clipping(points, table)
        cost_mask = unit * (MOD - LOW)
        for s in words:
            accumulate(points, odds[s], costs[s])
        for s, t in SPECIAL:
            excess[s] += accumulate(points, extras[s], costs[s], costs[t], s ^ t)
        for s, t in pairs:
            packed = minimum(costs[s], costs[t])
            sums[s, t] += ((packed & cost_mask) >> 10) % MOD
    assert n == factorial(K) // 4
    denom = 2 * n * SCALE
    one = max(
        (2 * sum(sum(a[-2]) for a in data if a) - discounts(data), s)
        for s, data in odds.items()
    )
    assert Fraction(one[0], denom) < Fraction(858, 1000)
    print("One", one, "denom", denom)
    high = []
    for s, t in pairs:
        if 2 * sums[s, t] * 1000 >= 858 * denom:
            high.append((s, t))
    print("Large pairs", high)
    assert all(z in SPECIAL for z in high)
    assert all((s ^ t).bit_count() == 1 for s, t in high)
    for s, t in high:
        val = 2 * (sums[s, t] + excess[s]) - discounts(extras[s])
        print("Refinement", s, t, val)
        assert Fraction(val, denom) < Fraction(858, 1000)
    print("Permutations", n)


if __name__ == "__main__":
    table, volume = slice_ranks()
    evaluate(table)
    M = Fraction(859, 1000)
    assert Fraction(858, 1000) + Fraction(2, SCALE) < M
    W = (10 - 1 / volume) / 2
    mu = Fraction(2708, 1000)
    delta = Fraction(2499, 10000)
    assert mu * W > 10 + (mu - 2 - delta) * M
    print("Threshold", mu, "delta", delta, "upper", M)
