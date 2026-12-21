"""Clipping estimates with a forced repeated gap for seven and eight positions."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, islice, permutations, product
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Assertions required.")

SCALE = 10**7
BITS = 40
MOD = (1 << BITS) - 1
GUARD = 1 << (BITS - 1)
BATCH = 1500
assert 3 * SCALE * BATCH < MOD


def mass(k, xi):
    return sum(
        (-1) ** a * comb(k, a) * max(xi - a, F()) ** (k - 1) for a in range(k + 1)
    )


def moments(k, xi):
    """Integrals for r specified coordinates exceeding the same threshold."""
    out = [F(1)]
    for r in range(1, k + 1):
        v = F()
        for a in range(r + 1):
            for b in range(k - r + 1):
                A, B = xi - a - b, r - a
                if A > 0:
                    integral = (
                        F(A**k - max(A - B, 0) ** k, k * B) if B else F(A ** (k - 1))
                    )
                    v += (-1) ** (a + b) * comb(r, a) * comb(k - r, b) * integral
        out.append(v / mass(k, xi))
    assert out[1] == F(xi, k)
    return out


def order(m, ps):
    """Increasing order among m of the k coordinates."""
    return [
        sum(
            (-1) ** (r - j) * comb(r - 1, j - 1) * comb(m, r) * ps[r]
            for r in range(j, m + 1)
        )
        for j in range(m, 0, -1)
    ]


def joint_ranks(k, split):
    if not split:
        return [(1, order(k, moments(k, F(k, 2))))]
    out = []
    for n in range(1, k):
        ps = moments(k, F(n))
        means = [x / 2 for x in order(n, ps)] + [(1 + x) / 2 for x in order(k - n, ps)]
        assert means == sorted(means) and sum(means) == F(k, 2)
        weight = comb(k, n) * mass(k, n)
        out.append((weight, means))
    assert sum(w for w, _ in out) == 2 ** (k - 1) * mass(k, F(k, 2))
    assert all(
        a + b == 1
        for (_, x), (_, y) in zip(out, reversed(out))
        for a, b in zip(x, reversed(y))
    )
    return out


@cache
def tail(t):
    if t[0] >= 0:
        return 1 if t[-1] > 0 else 0
    if t[-1] <= 0:
        return 0
    a, b = t[0], t[-1]
    return F(b * tail(t[1:]) - a * tail(t[:-1]), b - a)


def density(t):
    t = tuple(sorted(t))
    if t[0] >= 0 or t[-1] <= 0:
        return 0
    return F((len(t) - 1) * (tail(t[1:]) - tail(t[:-1])), t[-1] - t[0])


def signed_ranks(k):
    total = 0
    for signs in product((-1, 1), repeat=k):
        knots = tuple(sum(signs[i:]) for i in range(k + 1))
        w = density(knots)
        if not w:
            continue
        gaps = [density(knots + (u,)) / (w * (k + 1)) for u in knots]
        assert sum(gaps) == 1
        x = tuple((1 + sgn * sum(gaps[: i + 1])) / 2 for i, sgn in enumerate(signs))
        assert sum(x) == F(k, 2)
        total += w
        yield w, x
    assert total == 2 ** (k - 1) * mass(k, F(k, 2)) / factorial(k - 1)


def accumulate(k, h, cells, means, totals, both):
    unit = ((1 << (BITS * len(cells))) - 1) // MOD
    guard = unit * GUARD
    columns = []
    for i in range(k):
        z = int.from_bytes(
            b"".join(means[p[i]].to_bytes(BITS // 8, "little") for p in cells), "little"
        )
        columns.append((z, SCALE * unit - z))

    def minimum(a, b):
        sel = (guard + a - b) & guard
        sel -= sel >> (BITS - 1)
        return a ^ ((a ^ b) & sel)

    # Prune a word prefix if none of its continuations is requested.
    w = k + 1 - h
    needed = {
        (g, s % (1 << g)) for pair in totals for s in pair for g in range(1, w + 1)
    }

    def visit(g, word, last):
        different = g != w - 1 and not (both and g == 0)
        for bit in (0, 1):
            s = word + (bit << g)
            if (g + 1, s) not in needed:
                continue
            current = [0]
            for j in range(h):
                if different and j >= len(last):
                    break
                x = (last if different else current)[j] + columns[g + j][bit]
                current.append(minimum(x, last[j + 1]) if j + 1 < len(last) else x)
            if g + 1 == w:
                costs[s] = current[h]
            else:
                visit(g + 1, s, current)

    costs = [None] * (1 << w)
    visit(0, 0, [0])
    for s, t in totals:
        totals[s, t] += minimum(costs[s], costs[t]) % MOD


def clipping(k, both=False):
    h = 3
    w = k + 1 - h
    words = range(1 << (w - 1))
    score = {
        (s, t): 0
        for s, t in combinations(words, 2)
        if (s ^ t).bit_count() >= 2 and (not both or (s, t) == (1, 7))
    }
    grids = signed_ranks(k) if k == 7 else joint_ranks(k, True)
    mass_total = 0
    for weight, means in grids:
        rank = [round(SCALE * x) for x in means]
        it = permutations(range(k))
        sums = dict.fromkeys(score, 0)
        while cells := list(islice(it, BATCH)):
            accumulate(k, h, cells, rank, sums, both)
        for pair in score:
            score[pair] += weight * sums[pair]
        mass_total += weight

    def final(v):
        return F(v, mass_total * factorial(k) * SCALE) + F(h, 2 * SCALE)

    best = max(score, key=score.get)
    print(k, "both ends" if both else "last gap", len(score), best, final(score[best]))
    return {key: final(v) for key, v in score.items()}


def main():
    M7 = F(92720237, 118681920)
    M8 = F(90810695595467, 129884160000000)
    seven = clipping(7)
    assert [pair for pair, x in seven.items() if x > M7] == [(1, 7)]
    assert max(clipping(7, True).values()) == F(130042051990171, 169545600000000) < M7
    assert max(clipping(8).values()) == F(2706502448714623, 3896524800000000) < M8
    # Any further word outside the exceptional pair must be within one bit of both.
    extras = [
        s for s in range(16) if (s ^ 1).bit_count() <= 1 and (s ^ 7).bit_count() <= 1
    ]
    assert extras == [3, 5]
    assert all(s & 1 for s in extras)


if __name__ == "__main__":
    main()
