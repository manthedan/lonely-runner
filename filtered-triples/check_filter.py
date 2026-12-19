"""Finite arithmetic for pair deletion and distinct prime choices."""

from itertools import permutations, product
from math import comb, gcd, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def centered():
    """Recover the Poisson central moments by formal polynomial expansion."""
    # S[n][j] is the coefficient of (x)_j in x**n.
    s = [[1]]
    for _ in range(8):
        row = s[-1]
        s.append([0] + [row[i - 1] + i * row[i] for i in range(1, len(row))] + [1])
    for n, want in [
        (1, [0, 0]),
        (2, [0, 1, 0]),
        (8, [0, 1, 119, 490, 105, 0, 0, 0, 0]),
    ]:
        result = [0] * (n + 1)
        for k in range(n + 1):
            for j, term in enumerate(s[k]):
                result[n - k + j] += (-1) ** (n - k) * comb(n, k) * term
        assert result == want
    print(f"eighth centered polynomial, low to high: {result}")


def falling(n, k):
    return prod(range(n - k + 1, n + 1)) if n >= k else 0


def direct(masks):
    return [
        (a, b, c)
        for a, b, c in permutations(range(5), 3)
        if masks[0] >> a & masks[1] >> b & masks[2] >> c & 1
    ]


def extended(mask, anchors, stop):
    out = [0] * stop
    for a, b, c in anchors:
        left = (mask & ~(1 << a | 1 << b | 1 << c)).bit_count()
        assert 1 <= mask.bit_count() - left <= 3
        for j in range(stop):
            out[j] += falling(left, j)
    return out


def reverse(masks, size, stop):
    """Choose the two singleton slots first, leaving every other slot free."""
    out = [0] * stop
    for b, c in permutations(range(size), 2):
        if masks[1] >> b & masks[2] >> c & 1:
            left = (masks[0] & ~(1 << b | 1 << c)).bit_count()
            for j in range(stop):
                out[j] += falling(left, j + 1)
    return out


def exhaustive():
    n = accepted = 0
    for masks in product(range(32), repeat=3):
        anchors = direct(masks)
        lengths = [mask.bit_count() for mask in masks]
        assert len(anchors) <= prod(lengths)
        if min(lengths) >= 3:
            assert len(anchors) >= prod(x - 2 for x in lengths) > 0
            accepted += 1
        assert extended(masks[0], anchors, 4) == reverse(masks, 5, 4)
        n += 1
    print(f"tested {n} prime-set triples, {accepted} pass")


def simultaneous():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    u = prod(primes[:11])
    q = 100 * u + 1
    m = [1 + i * u for i in [0, 37, 78]]
    v = [q * a + u for a in m]
    # Three different centers at a common hit t = 1/q with N = 50.
    assert all(50 * abs(x - q * a) < q for x, a in zip(v, m))
    masks = []
    for i, j in ((1, 2), (2, 0), (0, 1)):
        d = abs(v[i] * m[j] - v[j] * m[i]) // gcd(v[i], v[j])
        assert d > 0 and d % u == 0
        masks.append(sum(1 << k for k, p in enumerate(primes) if d % p == 0))
    anchors = [
        (a, b, c)
        for a, b, c in permutations(range(len(primes)), 3)
        if masks[0] >> a & masks[1] >> b & masks[2] >> c & 1
    ]
    answer = extended(masks[0], anchors, 9)
    assert answer == reverse(masks, len(primes), 9)
    assert answer[-1] > 0
    print(f"arithmetic triple, one to nine slots at first position: {answer}")


if __name__ == "__main__":
    centered()
    exhaustive()
    simultaneous()
