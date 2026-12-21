"""Optional exact checks for the prime-degree normal covering papers."""
from itertools import combinations_with_replacement
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def triples(n, X):
    return {a for a in combinations_with_replacement(sorted(X), 3) if sum(a) == n}


def projective(q, d):
    R = [(q**i - 1) // (q - 1) for i in range(d + 1)]
    n = R[d]
    return n, [(R[i], R[d-i], n - R[i] - R[d-i]) for i in range(1, d // 2 + 1)]


def signed(n, x):
    x %= n
    return min(x, n - x)


def disjoint(n, types):
    used = set()
    for parts in types:
        pairs = {signed(n, a) for a in parts}
        assert not pairs.intersection(used)
        used |= pairs


def small(p, types, bound):
    # Omit any symmetric set. Require every surviving three-part partition
    # to be on the list, without imposing a cost per transitive group.
    half = (p - 1) // 2
    forbidden = set()
    for a in triples(p, range(1, p)) - set(types):
        mask = 0
        for t in a:
            mask |= 1 << (signed(p, t) - 1)
        forbidden.add(mask)
    best = max(mask.bit_count() for mask in range(1 << half)
               if all(mask & f != f for f in forbidden))
    assert half - best + 1 == bound


def exceptional():
    small(11, [(1, 5, 5), (2, 3, 6), (1, 2, 8)], 4)
    small(17, [(1, 1, 15), (1, 8, 8), (2, 3, 12), (2, 5, 10)], 5)
    X = {i for i in range(1, 17) if signed(17, i) in (1, 2, 5, 8)}
    assert {5 * x % 17 for x in X} == set(range(5, 13))
    assert triples(17, X) == {(1, 1, 15), (1, 8, 8)}
    disjoint(23, [(1, 11, 11), (2, 7, 14), (3, 5, 15)])

    # Arithmetic in F_2[T]/(T^4+T+1), in the power basis.
    def mul(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & 16:
                x ^= 19
        return z

    def lengths(f):
        points = set(range(17))
        result = []
        while points:
            v = start = min(points)
            k = 0
            while v in points:
                points.remove(v)
                v = f(v) if v < 16 else 16
                k += 1
            assert v == start
            result.append(k)
        return sorted(result)

    assert lengths(lambda z: mul(2, z)) == [1, 1, 15]
    assert lengths(lambda z: mul(z, z) ^ 8) == [1, 8, 8]


def pattern(p, m, holes, b, requirements):
    X = set(range(m, p - m + 1))
    for h in holes:
        X.remove(m + h)
        X.remove(p - m - h)
    assert 4 * m > p
    assert (p - 1 - len(X)) // 2 + b == (p + 1) // 3
    part_types = triples(p, {x for x in X if x <= p - 2 * m})
    assert part_types == {tuple(sorted((t, t, p - 2*t))) for t in requirements}
    if len(requirements) == 2:
        assert {signed(p, pow(m, -1, p) * t) for t in requirements} == {1, (p - 1)//2}


def patterns():
    count = 0
    for p in range(109, 2001, 2):
        if any(p % n == 0 for n in range(3, isqrt(p) + 1, 2)):
            continue
        k = p // 3
        if p % 3 == 1:
            pattern(p, k, (), 1, (k,))
            count += 1
        else:
            pattern(p, k + 1, (), 1, ())
            pattern(p, k, (1,), 1, (k,))
            pattern(p, k, (2,), 1, (k+1,))
            pattern(p, k, (), 2, (k, k+1))
            pattern(p, k - 1, (1, 2), 1, (k-1,))
            pattern(p, k - 1, (1, 3), 1, (k-1,))
            count += 6
    return count


if __name__ == "__main__":
    exceptional()
    tested = 0
    for q in range(2, 257):
        for d in range(2, 33):
            n, types = projective(q, d)
            if n >= 13 and n % 2:
                disjoint(n, types)
                tested += 1
    print("Small cases passed, including explicit degree-17 permutations.")
    print("Checked", tested, "projective parameter pairs and", patterns(), "normalized patterns.")
