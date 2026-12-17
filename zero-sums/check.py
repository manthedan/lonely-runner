"""Replay the elementary estimates and several exact small cases."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, factorial, gcd, prod


def count(n, d, holes):
    """Append a generator, updating the allowed values for the remaining sums."""

    @cache
    def rec(a, r):
        if r == 1:
            return a.bit_count()
        out = 0
        rest = a
        while rest:
            bit = rest & -rest
            rest ^= bit
            j = bit.bit_length() - 1
            out += rec(a & ((a >> j) | (a << (n - j))), r - 1)
        return out

    ans = rec((1 << n) - 1 - sum(1 << (x % n) for x in holes), d)
    rec.cache_clear()
    return ans


def small():
    for d, expected in [
        (4, (500, 960, 5250, 3840)),
        (8, (23976, 644976, 11623668, 14561280)),
    ]:
        m, n = d // 2, 4 * d
        assert count(n, d, (0, m, -m)) == count(n, d, (0, 3 * m, -3 * m)) == expected[0]
        assert (
            count(n, d, (0, d, 2 * d)) == count(n, d, (0, 2 * d, 3 * d)) == expected[1]
        )
        assert count(n, d, (0, d)) == expected[2]
        assert count(n, d, (0, 2 * d)) == expected[3]
    best = Counter(count(16, 4, holes) for holes in combinations(range(16), 3))
    assert min(best) == 500 and best[500] == 2
    print("Small cube counts and all 560 triples of omissions at order 16 passed.")


def literal_order_64():
    """Enumerate sorted lists. Count permutations by dividing by repeat factorials."""
    n = 64
    candidates = (1 << n) - 1 - sum(1 << x for x in (0, 8, 56))

    def visit(legal, r, last, freq, weight):
        if r == 0:
            return 1, weight
        size = total = 0
        bits = legal & -(1 << max(0, last))
        while bits:
            bit = bits & -bits
            j = bit.bit_length() - 1
            new = legal & ((legal >> j) | (legal << (n - j)))
            mult = freq + 1 if j == last else 1
            a, b = visit(new, r - 1, j, mult, weight // mult)
            size += a
            total += b
            bits -= bit
        return size, total

    assert visit(candidates, 16, -1, 0, factorial(16)) == (2944, 67096144)
    for d, expected in [(8, 23976), (16, 67096144)]:
        correction = d * (d - 1) * (5 * d - 4)
        assert correction % 12 == 0
        assert d * (d + 1) * (comb(3 * d // 2 - 1, d) + correction // 12) == expected
    print("Order 64 and the three-omission formula passed.")


def estimates():
    for w, neg, pos, lower in [
        ((1, 2, 3, 4, 7, 11, 16, 11, 7, 4, 3, 2, 1), 6, (65, 65), F(256, 27)),
        ((1, 2, 4, 10, 18, 12, 8, 5, 3, 1), 4, (28, 60), F(27, 4)),
    ]:
        total = sum(w)
        assert (
            sum(v * (neg - i) for i, v in enumerate(w) if i < neg),
            sum(v * (i - neg) for i, v in enumerate(w) if i > neg),
        ) == pos
        assert total == (72 if neg == 6 else 64)
        assert F(total**total, prod(x**x for x in w)) > lower**total
    assert F(7**7, 4**4 * 3**3) > F(27, 4) ** 2  # g(7/4) versus g(3/2)
    assert F(7**7, 2**2 * 5**5) > F(27, 4) ** 2  # g(7/2) versus g(3)
    assert F(27, 4) < 8 and F(27, 4) < 4**2
    for q in (2, 4, 8, 16, 32, 64):
        z = [F(i, q) for i in range(1, q, 2)]
        assert sum(x < F(7, 16) for x in z) <= (q // 2) * (
            F(7, 16) if q >= 16 else F(1, 2)
        )
        assert sum(x < F(1, 4) or x > F(7, 8) for x in z) <= 3 * q / 16
        assert sum(x < F(1, 4) for x in z) <= q / 8
    bad = []
    for i, j in combinations(range(1, 8), 2):
        if not any(min(u * i % 8, u * j % 8) >= 4 for u in (1, 3, 5, 7)):
            bad.append((i, j))
    assert bad == [(1, 5), (1, 7), (2, 6), (3, 5), (3, 7)]
    print("Entropy comparisons and rotation bounds passed.")


def zero_free(a, mods):
    return all(
        any(sum(v[i] for v in sub) % m for i, m in enumerate(mods))
        for r in range(1, len(a) + 1)
        for sub in combinations(a, r)
    )


def representations():
    # Compare one fixed projection on C_e x C_t with the corresponding
    # summand in (1), by enumerating actual zero-sum-free tuples.
    for e, t, d in [(6, 1, 3), (4, 2, 3), (6, 3, 3), (4, 2, 4), (6, 2, 3)]:
        labels = tuple(product(range(e), range(t)))
        literal = sum(
            1
            for a in product(labels, repeat=d)
            if sum(v[0] for v in a) <= e and zero_free(a, (e, t))
        )
        rhs = 0
        for r in range(min(t, d)):
            k = d - r
            for y in product(range(t), repeat=r):
                if not zero_free([(v,) for v in y], (t,)):
                    continue
                subs = {sum(u) % t for j in range(r + 1) for u in combinations(y, j)}
                rhs += comb(d, r) * (
                    t**k * comb(e - 1, k)
                    + t ** (k - 1) * (t - len(subs)) * comb(e - 1, k - 1)
                )
        assert literal == rhs
    for n in range(3, 14):
        phi = sum(gcd(i, n) == 1 for i in range(1, n))
        for d in range(n // 2 + 1, n):
            assert count(n, d, (0,)) == phi * comb(n - 1, d)
    print("Projection multiplicities and long cyclic tuple checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    small()
    literal_order_64()
    estimates()
    representations()
