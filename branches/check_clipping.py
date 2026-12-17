"""Exact central-slice counts for two omitted positions. Use python3 -IB."""

from fractions import Fraction as F
from itertools import product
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
BETA = (8 + A + B) / 5
C = F(66, 23)
E = F(374, 127)


def central(k):
    return sum(
        (-1) ** j * comb(k, j) * (F(k, 2) - j) ** (k - 1) for j in range(k // 2 + 1)
    ) / factorial(k - 1)


def check_clipping(k):
    d = 160
    constants = {
        7: (
            8900296670665,
            3586606202358372,
            576095161483666,
            "000111",
            F(77842, 27577),
            A,
        ),
        8: (
            1344173387700257,
            635219431692567568,
            76470199109661295,
            "0000111",
            F(296633, 108417),
            B,
        ),
    }
    n, w, m, word, preliminary, cutoff = constants[k]
    m0 = central(k - 1) / ((k - 1) * central(k))
    w0 = F(k, 2) - 1 / (2 * central(k))
    assert (k - (2 + F(1, k - 1)) * m0) / (w0 - m0) == preliminary < cutoff
    assert n == central_count(k, d)
    assert 2 * w == k * d * n - (d + 1) ** k + n
    assert w > m > (d + 1) * sum(j ** (k - 2) for j in range(1, d + 1))
    assert F(2 * k * d * n - 5 * m, 2 * (w - m)) == cutoff
    totals = clipped(k, d)
    assert max(totals.values()) == m
    assert totals[tuple(map(int, word))] == m
    print(
        k, "rows, width", d, "word", word, "maximum", m, "threshold", cutoff, flush=True
    )


if __name__ == "__main__":
    print("Direct clipping examples", small_checks(), flush=True)
    for k in (7, 8):
        check_clipping(k)
    print("Height bound", BETA)
