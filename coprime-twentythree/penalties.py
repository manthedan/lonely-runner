"""Two exceptions at twenty-three. No external dependencies."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def supported(d, R):
    """Largest divisor of d with all prime factors dividing R."""
    return gcd(d, R ** d.bit_length())


@cache
def vertex_cover(rows):
    """Verify a matching lower bound and a covering upper bound of equal size."""
    n = len(rows)
    occupied = {}

    def augment(i, used):
        for j in range(n):
            if not rows[i] >> j & 1 or j in used:
                continue
            used.add(j)
            if j not in occupied or augment(occupied[j], used):
                occupied[j] = i
                return True
        return False

    for i in range(n):
        augment(i, set())
    assert len(occupied) == len(set(occupied.values()))
    assert all(rows[i] >> j & 1 for j, i in occupied.items())

    left = set(range(n)) - set(occupied.values())
    right = set()
    while True:
        previous = len(left)
        right.update(j for i in left for j in range(n) if rows[i] >> j & 1)
        left.update(occupied[j] for j in right if j in occupied)
        if len(left) == previous:
            break
    # Take the untouched left vertices together with the touched right ones.
    assert all(i not in left or j in right
               for i, row in enumerate(rows) for j in range(n) if row >> j & 1)
    assert n - len(left) + len(right) == len(occupied)
    return len(occupied)


def classes(modulus, conditions):
    """Count masks of simultaneous missing edges, using independent prime powers."""
    masks = {(1 << len(conditions)) - 1: 1}
    rem = modulus
    for p in (2, 3, 5, 11, 17):
        if rem % p:
            continue
        q = 1
        while rem % p == 0:
            q *= p
            rem //= p
        local = Counter()
        for u in range(q):
            mask = sum(1 << i for i, (v, t) in enumerate(conditions)
                       if v and (u + t) % gcd(q, v) == 0)
            local[mask] += 1
        new = Counter()
        for a, x in masks.items():
            for b, y in local.items():
                new[a & b] += x*y
        masks = new
    assert rem == 1 and modulus > 1 and sum(masks.values()) == modulus
    return masks


def cost(ell, R, pair):
    M = 7 * ell
    A = pair[0] % ell
    k = (ell - 2) // 3
    u = A * (k + 1) * pow(k, -1, ell) % ell
    H = 1
    for a in pair:
        s = gcd(a, M)
        assert supported(s, R) == 1
        H = lcm(H, s, (M-a)//s, a//s)
    modulus = supported(H, R)
    assert gcd(modulus, ell) == 1
    total = 0
    pattern_count = 0
    for residue in range(ell):
        L = (u - residue) % ell
        B = (u - 1 + residue) % ell
        conditions = []
        edges = []
        for t in range(L, M, ell):
            for a in pair:
                s = gcd(a, M)
                v, shift = ((M-a)//s, t) if t < M-a else (a//s, t-M)
                conditions.append((v if modulus % v == 0 else 0, shift))
                z = (-a - 1 - t) % M
                assert z % ell == B
                edges.append((t // ell, z // ell))
        assert len(set(edges)) == 14
        for absent, multiplicity in classes(modulus, conditions).items():
            rows = [0] * 7
            for i, (left, right) in enumerate(edges):
                if not absent >> i & 1:
                    rows[left] |= 1 << right
            pattern_count += 1
            total += multiplicity * vertex_cover(tuple(rows))
    return Fraction(total, 7 * ell * modulus), ell * modulus, pattern_count


def check(ell, R, q, expected):
    M = 7 * ell
    assert q == next(u for u in range(8, 14) if gcd(u, R) == 1)
    assert (M - 2) * (ell - 1) > M * (ell - 2)
    result = {}
    count = patterns = 0
    for a, b in combinations(range(1, M), 2):
        if a % ell == 0 or (b - a) % ell or gcd(a, b, M) > 1:
            continue
        if any(gcd(x, M) == 1 and supported(x * (M - x), R) != x * (M - x)
               for x in (a, b)):
            continue
        if (a, b) > (M - b, M - a):
            continue
        k, period, z = cost(ell, R, (a, b))
        print("ell =", ell, "pair", (a, b), "period", period, "cost", k)
        result[a, b] = str(k)
        count += period
        patterns += z
    assert result == expected, result
    opt = min(map(Fraction, result.values()))
    print("Minimum", opt, "from", count, "graphs in", patterns, "classes")
    assert 1 - opt > max(Fraction(2, ell * q), Fraction(1, M))
    return count


if __name__ == "__main__":
    count = check(23, 5610, 13, {
        (1, 70): "803/805",
        (8, 77): "5284/5313",
        (11, 80): "1241/1242",
        (11, 126): "1028/1035",
        (17, 40): "1167907/1168860",
        (17, 63): "482/483",
        (21, 136): "135903/136850",
        (28, 51): "300011/301070",
        (33, 56): "84607/85008",
        (33, 125): "318491/318780",
        (35, 81): "12371/12420",
        (36, 105): "60041/60375",
        (40, 63): "83177/83490",
    })
    print("Checked", count, "graphs with", vertex_cover.cache_info().currsize, "distinct matrices")
