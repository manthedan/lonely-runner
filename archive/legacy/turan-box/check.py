"""Finite checks for the spectra of projected boxes and their averages."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def setup(m):
    size = 1 << ((m**6 - 1).bit_length())
    a = isqrt(2 * size * size)
    a += 1 - a % 2
    assert size >= m**6 and size < 2 * m**6 and gcd(a, size) == 1
    box = [size * i + a * j for i, j in product(range(m), repeat=2)]
    assert len(set(box)) == m**2
    dirs = {}
    for i, j in product(range(1 - m, m), repeat=2):
        w = size * i + a * j
        if w <= 0 or gcd(i, j) != 1:
            continue
        h = max(abs(i), abs(j))
        u = Fraction(m * w, size)
        assert Fraction(1, 4) <= u <= 3 * m * h
        assert w not in dirs
        dirs[w] = ((m - 1) // h, u)
    assert len(dirs) < 2 * m**2
    return size, box, dirs


def powers_two(x):
    n = 1
    while 2 * n <= x:
        n *= 2
    return n


def labels(m, dirs, comparable):
    # The large-prime selection is only illustrative at small sizes.
    primes = [5, 7]
    d_max = max(primes) + 1
    q = prod(primes)
    if comparable:
        q *= 1 << ((m * m - 1).bit_length())
    counts = Counter()
    res = {}
    for w, (r, u) in dirs.items():
        possible = [p for p in primes if w % p]
        colored = len(possible) * 2 >= len(primes)
        d = 1
        if colored and (not comparable or u >= 12 * d_max):
            d = min(possible, key=lambda p: counts[p])
            counts[d] += 1
        color = d
        if comparable:
            d *= powers_two(u / (12 * d))
            assert Fraction(1, 4) <= u / d <= 24
        assert q % d == 0
        v = q // d * w
        assert r * d < (2 * m * m) // 3
        if color != 1:
            assert v % color
        assert all(v % p == 0 for p in primes if p != color)
        res[w] = (v, d)
    assert len({v for v, _ in res.values()}) == len(res)
    return q, res


def check_box(m):
    n = 2 * m * m
    size, box, dirs = setup(m)
    freq = Counter(x - y for x in box for y in box)
    assert freq[0] == m * m
    for w, (r, _) in dirs.items():
        for k in range(1, 1 + r):
            assert 0 < freq[w * k] <= m * m
            assert freq[w * k] == freq[-w * k]
    assert 1 + 2 * sum(r for r, _ in dirs.values()) == len(freq)

    total = pairs = 0
    for comparable in (False, True):
        q, res = labels(m, dirs, comparable)
        for w, z in combinations(dirs, 2):
            v, other = res[w][0], res[z][0]
            assert gcd(w, z) <= 2 * m * m
            assert q * gcd(w, z) % gcd(v, other) == 0
            assert max(v, other) // gcd(v, other) >= size // (64 * m**3)
            pairs += 1
        values = [v for v, _ in res.values()]
        if comparable:
            assert max(values) <= 96 * min(values)
        harmonics = {v * i for v in values for i in range(1, n // 3)}
        assert all(abs(f * q) in harmonics for f in freq if f)
        assert 4 * m * m > 4 + 5 * (n // 3 - 1)
        total += len(freq) - 1
    return total, pairs


def check_scales(m):
    n = 2 * m * m
    _, box, dirs = setup(m)
    q, res = labels(m, dirs, False)
    removed = set(list(dirs)[::27])
    freq = Counter(x - y for x in box for y in box)
    support = {}
    kept = total = 0
    for h in (2, 4, 8):
        t = n // (12 * 8 * h)
        if not t:
            continue
        for w, (r, _) in dirs.items():
            v, d = res[w]
            coal = Counter()
            for k, a in product(range(1, r + 1), range(t, 2 * t)):
                value = q * w * k * a
                assert support.setdefault(value, w) == w
                weight = freq[k * w]
                total += 1
                if w in removed or k > h:
                    coal[k * a] += weight
                else:
                    assert 0 < k * a * d < n // 3
                    assert value == v * (k * a * d)
                    kept += 1
            crude = sum(2 * t * r * 2 * Fraction(1, ell) for ell in range(1, r + 1))
            assert sum(x * x for x in coal.values()) <= crude * m**4
    return total, kept, len(support)


def check_collisions():
    solutions = 0
    for r, t in product(range(1, 33), repeat=2):
        counts = Counter(a * k for a in range(t, 2 * t) for k in range(1, r + 1))
        lhs = sum(x * x for x in counts.values())
        rhs = sum(
            (r // max(u, v)) * (((2 * t - 1) // max(u, v)) - ((t - 1) // min(u, v)))
            for u, v in product(range(1, r + 1), repeat=2)
            if gcd(u, v) == 1 and (2 * t - 1) // max(u, v) > (t - 1) // min(u, v)
        )
        assert lhs == rhs
        solutions += lhs
    return solutions


if __name__ == "__main__":
    sums = [check_box(m) for m in (12, 16, 21)]
    print("Differences and direction pairs", tuple(map(sum, zip(*sums))))
    print("Dilation terms, retained and frequencies", check_scales(40))
    print("Coincidences within directions", check_collisions())
