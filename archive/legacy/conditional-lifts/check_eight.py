"""Exact mean bounds for eight positions, three omissions and nonlinear branches."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, lcm

if not __debug__:
    raise RuntimeError("Assertions required.")


def ranks():
    """Means of the increasing ranks on the central section."""
    mass = sum((-1) ** j * comb(8, j) * (4 - j) ** 7 for j in range(4))
    P = [F(1)]
    for r in range(1, 9):
        value = F()
        for a in range(r + 1):
            for b in range(9 - r):
                u = max(4 - a - b, 0)
                v = r - a
                integral = u**7 if not v else F(u**8 - max(u - v, 0) ** 8, 8 * v)
                value += (-1) ** (a + b) * comb(r, a) * comb(8 - r, b) * integral
        P.append(value / mass)
    result = [
        sum(
            (-1) ** (r - j) * comb(r - 1, j - 1) * comb(8, r) * P[r]
            for r in range(j, 9)
        )
        for j in range(8, 0, -1)
    ]
    assert sorted(result) == result and sum(result) == 4
    scale = lcm(*(x.denominator for x in result))
    return scale, [int(x * scale) for x in result]


def canonical(s):
    rev = int(f"{s:06b}"[::-1], 2)
    return min(s, rev, 63 - s, 63 - rev)


def minima(x, scale):
    """Return cost*256 + least minimizing mask, in word order."""
    z = [scale * 256 * 4]
    previous = [(z[0], z[0], z[0])]
    for i in range(6):
        one, two, three = 1 << i, 2 << i, 4 << i
        larger = []
        for bit in range(2):
            p, q, r = x[i : i + 3]
            if bit:
                p, q, r = scale - p, scale - q, scale - r
            p, q, r = p * 256 + one, q * 256 + two, r * 256 + three
            for u, v, w in previous:
                j = min(u, p)
                k = min(v, j + q)
                larger.append((j, k, min(w, k + r)))
        previous = larger
    return [w for _, _, w in previous]


def main():
    scale, means = ranks()
    print("Rank means", means, "/", scale)
    singles = [s for s in range(64) if s == canonical(s)]
    pairs = [(s, t) for s in singles for t in range(s + 1, 64) if s <= canonical(t)]
    ordinary = [(s, t) for s, t in pairs if (s ^ t).bit_count() >= 2]
    groups = [(s, s) for s in singles] + [
        (s, t) for s, t in pairs if (s ^ t).bit_count() == 1
    ]
    cells = {}
    for at in combinations(range(8), 3):
        mask = sum(1 << i for i in at)
        gap = tuple(i - j for j, i in enumerate(at))
        cells[mask] = (at, gap, sum(1 << g for g in set(gap)))
    values = [0] * len(ordinary)
    base = [0] * len(groups)
    marked = [{m: [0, 0, 0] for m in cells} for _ in groups]
    for x in permutations(means):
        opt = minima(x, scale)
        costs = [v // 256 for v in opt]
        for i, (s, t) in enumerate(ordinary):
            values[i] += min(costs[s], costs[t])
        for i, (s, t) in enumerate(groups):
            base[i] += min(costs[s], costs[t])
            if costs[s] > costs[t]:
                continue
            m = opt[s] % 256
            at, gap, used = cells[m]
            if used & (s ^ t):
                continue
            row = marked[i][m]
            for j in range(3):
                d = x[at[j]]
                row[j] += scale - d if s >> gap[j] & 1 else d
    denom = factorial(8) * scale
    finals = [
        F(2 * b - sum(min(row) for row in dic.values()), 2 * denom)
        for b, dic in zip(base, marked)
    ]
    for label, scores in (
        ("single", finals[: len(singles)]),
        ("one differing gap", finals[len(singles) :]),
        ("at least two differing gaps", [F(v, denom) for v in values]),
    ):
        print(label, len(scores), "maximum", max(scores))
        assert max(scores) < F(631, 1000)


if __name__ == "__main__":
    main()
