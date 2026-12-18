"""Exact tests of rational-window overlaps and the path length gains."""

from collections import Counter
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def check_cells():
    # Scale YM = d. A window with offset <=2u is tested against
    # all closed cells of length 1/(10d), including both boundaries.
    bands = list(product(range(1, 24), (1, 2, 4, 8)))
    cases = hits = mixed = 0
    for d in (211, 721, 1621, 4451):
        size = 10 * d
        windows = {}
        for q, u in bands:
            pieces = []
            for a in range(q):
                if gcd(a, q) != 1:
                    continue
                c, r = divmod(a * size, q)
                lower = c - 20 * u - int(r == 0)
                upper = c + 20 * u
                assert (lower + 1) * q >= a * size - 20 * u * q > lower * q
                assert upper * q <= a * size + 20 * u * q < (upper + 1) * q
                pieces.append((a, lower, upper))
            windows[q, u] = pieces
        for (q, u), (s, t) in product(bands, repeat=2):
            pairs = total = 0
            for a, i, j in windows[q, u]:
                for b, l, r in windows[s, t]:
                    delta = abs(a * s - b * q)
                    if not delta:
                        continue
                    delta = min(delta, q * s - delta)
                    if size * delta > (20 * (u + t) + 1) * q * s:
                        continue
                    overlap = sum(
                        max(0, min(j, r + shift) - max(i, l + shift) + 1)
                        for shift in (-size, 0, size)
                    )
                    if overlap:
                        assert size <= (20 * (u + t) + 1) * q * s
                        assert size <= 41 * q * u * s * t
                        assert overlap <= 42 * min(u, t)
                        pairs += 1
                        total += overlap
            # The reciprocal-lcm argument counts signed differences.
            assert size * pairs <= 2 * (20 * (u + t) + 1) * q * s
            assert d * total <= 345 * q * s * u * t
            cases += 1
            hits += total
            if u != t:
                mixed += total
    print("Band pairs", cases, "cell incidences", hits, "unequal offsets", mixed)


def check_choices(n=48):
    # Exponents are multiples of 1/n. Use c=1/2 for the rank estimate,
    # and c<1/2 as in the lemma for ambiguous cells. The nonnegative
    # exponents y, rho, sigma, k-k_0 can be set to
    # zero after cancellation, except when forcing a positive S at w=0.
    counts = Counter()
    for z in range(n // 2 + 1):
        for p in range(z, n - z + 1):
            for b in range(p - z + 1):
                for w in range(n - z - b + 1):
                    sigma = int(not w and p == b)
                    if not w:
                        j = max(4, (3 * p - 2 * b) // (p - b + sigma) + 1)
                    elif 2 * w > p:
                        j = 2
                    elif 3 * w > b:
                        j = 3
                    else:
                        j = max(4, b // w + 1)
                    e = (3 - j) * (p - b) + b
                    s = j * w - e + z + j * sigma
                    d = b + 2 * j * w - s
                    v = 6 * n - n // 2 - z
                    assert 2 * j * w + z + b <= 4 * n
                    assert s > 0 and s > 3 * j * w - v + b
                    assert d <= min(3 * n - 3 * z, 2 * n + p) - z
                    if j == 2:
                        assert d + b <= 2 * n + p - 3 * z
                    else:
                        assert d - b <= 2 * n - z
                    counts[min(j, 4)] += 1
                    if d < v - (3 * n - 3 * z):
                        continue
                    for c in range(n // 2):
                        v0 = 6 * n - c - z
                        if d < v0 - (3 * n - 3 * z):
                            continue
                        k = 3 * p - z
                        assert k >= 2 * p + n - c
                        if b <= c:
                            assert j == 2
                            assert 2 * (d + b + 2 * c) - v0 <= k - 3 * (n - 2 * c)
                            counts["small"] += 1
                        else:
                            assert 2 * (d + b) - v0 <= k - (n - 2 * c)
                            counts["large"] += 1
    print("Length tests for j=2, j=3 and j>=4", counts[2], counts[3], counts[4])
    print("Weighted exponents with b<=c and b>c", counts["small"], counts["large"])


if __name__ == "__main__":
    check_cells()
    check_choices()
