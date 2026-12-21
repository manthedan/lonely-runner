"""Exact central-slice clipping estimates for two and three omitted positions."""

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


def words(k, a, h):
    # word is a 1 bits, then b = k+1-h-a 0 bits
    indices = range(k)
    for left in combinations(indices, a):
        y = [i for i in indices if i not in left]
        for mid in permutations(y, h - 1):
            yield left, mid, tuple(i for i in y if i not in mid)


def monotone(k, a, h):
    scale = SCALE
    total = weight = 0
    orders = list(words(k, a, h))
    for w, xx in signed_ranks(k):
        x = [round(scale * t) for t in xx]
        cost = {}

        def opt(j, inds, x=x, cost=cost):
            key = (j, inds)
            if key not in cost:
                y = sorted(x[i] for i in inds)
                cost[key] = sum(y[:j]) if j >= 0 else -j * scale - sum(y[j:])
            return cost[key]

        val = 0
        for l, m, r in orders:
            v = opt(h, m + r)
            for j in range(1, h):
                v = min(v, opt(-j, l + m[: j - 1]) + opt(h - j, m[j:] + r))
            val += min(v, opt(-h, l + m))
        total += w * val
        weight += w
    return total / (weight * len(orders) * scale) + F(h, 2 * scale)


def canonical(s, t, w):
    def rev(x):
        return int(f"{x:0{w}b}"[::-1], 2)

    full = (1 << w) - 1
    return (s, t) == min(
        tuple(sorted((f(s), f(t))))
        for f in (lambda x: x, rev, lambda x: full - x, lambda x: full - rev(x))
    )


def accumulate(k, h, cells, means, totals, distinct):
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
        different = distinct and not (k == 8 and g == w - 1)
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
        totals[s, t] += (minimum(costs[s], costs[t]) if distinct else costs[s]) % MOD


def clipping(k, h, mode, distinct=False, retain=None):
    w = k + 1 - h
    words = range(1 << w)
    if distinct:
        score = {
            (s, t): 0
            for s, t in combinations(words, 2)
            if (s ^ t).bit_count() >= 2
            and (s + t <= len(words) - 1 if k == 8 else canonical(s, t, w))
        }
    else:
        score = {
            (s, s): 0
            for s in words
            if canonical(s, s, w) and (retain is None or s in retain)
        }
    grids = signed_ranks(k) if mode == "signed" else joint_ranks(k, mode == "split")
    mass_total = 0
    for weight, means in grids:
        rank = [round(SCALE * x) for x in means]
        it = permutations(range(k))
        sums = dict.fromkeys(score, 0)
        while cells := list(islice(it, BATCH)):
            accumulate(k, h, cells, rank, sums, distinct)
        for pair in score:
            score[pair] += weight * sums[pair]
        mass_total += weight

    def final(v):
        return F(v, mass_total * factorial(k) * SCALE) + F(h, 2 * SCALE)

    best = max(score, key=score.get)
    print(
        k,
        h,
        mode,
        "pairs" if distinct else "single",
        len(score),
        best,
        final(score[best]),
        flush=True,
    )
    return {key: final(v) for key, v in score.items()}


def main():
    for k, M in (
        (6, F(29695004953, 63360000000)),
        (7, F(1924897644547, 4709600000000)),
        (8, F(40104870516717, 108236800000000)),
    ):
        assert max(clipping(k, 2, "split" if k == 8 else "signed").values()) == M
    for k, M in ((8, F(7063228433, 10080000000)), (9, F(5078021051, 8064000000))):
        assert max(clipping(k, 3, "plain", True).values()) == M
        singles = clipping(k, 3, "plain")
        bad = {s for (s, _), v in singles.items() if v > M}
        assert bad == ({3, 7, 14, 30} if k == 8 else {7, 30})
        assert max(clipping(k, 3, "split", retain=bad - {7}).values()) < M
        val = monotone(k, 3, 3)
        assert val < M
        print(k, 3, "signed, word 7", val, flush=True)


if __name__ == "__main__":
    main()
