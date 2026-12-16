"""Finite block-system tests, independent of the proof of the limiting costs."""

from itertools import combinations
from math import gcd


def blocked(parts, size):
    """Partition cycles into orbits of blocks of the given size."""
    if not parts:
        return True
    a, *rest = parts
    for mask in range(1 << len(rest)):
        take = [a] + [v for j, v in enumerate(rest) if mask >> j & 1]
        k, rem = divmod(sum(take), size)
        if rem or not all(v % k == 0 for v in take):
            continue
        left = tuple(v for j, v in enumerate(rest) if not mask >> j & 1)
        if blocked(left, size):
            return True
    return False


def partitions(total, length, X, smallest=1):
    if length == 1:
        if total >= smallest and total in X:
            yield (total,)
    else:
        for x in range(smallest, total // length + 1):
            if x in X:
                for tail in partitions(total - x, length - 1, X, x):
                    yield (x, *tail)


def test_cover(ell, n, a, X, blocks):
    assert n % ell == 0 and 0 not in X and {n - x for x in X} == X
    assert all(1 < u < n and n % u == 0 for u in blocks)
    residues = {x * pow(a, -1, ell) % ell for x in X}
    # Partial sums, including the initial zero, must give a clique of differences.
    bound = 5 if ell == 5 else 3
    for rest in combinations(range(1, ell), bound):
        assert any((y - x) % ell not in residues for x, y in combinations((0, *rest), 2))
    out = []
    for k in range(1, bound + 1, 2):
        count = 0
        for parts in partitions(n, k, X | {n}):
            if any(sum(t) not in X for r in range(2, k // 2 + 1) for t in combinations(parts, r)):
                continue
            assert any(blocked(parts, u) for u in blocks), (ell, n, parts)
            count += 1
        out.append(count)
    k0 = (ell - 2) // 3
    inside = range(k0 + 1, 2*k0 + 2)
    exceptions = sum(x * pow(a, -1, ell) % ell not in inside for x in X) // 2
    print("degree", n, "exceptions", exceptions, "counts", out)
    return sum(out)


def example(ell, g, choice):
    k = (ell - 2) // 3
    if choice == "one":
        n = ell * g
        extra = {g, n - g}
    elif choice == "two":
        n = 7 * ell * g
        offsets = {11: (2, 35), 17: (7, 75)}[ell]
        extra = {u * g % n for x in offsets for u in (x, -x)}
    else:
        assert choice == "many"
        n = ell * g * g
        extra = {x for x in range(g, n, g) if x % ell in (k, ell - k)}
    a = 1 if choice == "many" else min(extra) * pow(k, -1, ell) % ell
    S = {x for x in range(1, n) if x * pow(a, -1, ell) % ell in range(k + 1, 2*k + 2)}
    assert not (extra & S)
    X = S | extra
    u = a * (k + 1) % ell
    if choice == "many":
        holes = {x for x in S if x % ell == u and gcd(x, g) == 1 and x % g <= g // 2}
    elif choice == "one":
        holes = {x for x in S if x % ell == u and 2*x <= n - g
                 and gcd(x, g) == 1 and x % (ell - 1)}
    else:
        # Directly construct required edges on sizes. Left and right are
        # ordered by their actual reductions modulo g, without scaling.
        edges = {}
        for y in S:
            if y % ell != u or y % g > g // 2:
                continue
            for x in extra:
                if x % ell != a * k % ell:
                    continue
                z = (-x - y) % n
                if gcd(x, y, n) != 1:
                    continue
                t, v = (x, y) if x + y < n else (n - x, n - y)
                if v % ((n - t) // gcd(t, n)):
                    assert z in S and z % g > g // 2
                    edges.setdefault(y, set()).add(z)
        # Brute force a vertex cover on each pair of reductions.
        holes = set()
        for rem in range(1, g // 2 + 1):
            left = sorted(y for y in edges if y % g == rem)

            def cover(mask, left=left):
                h = set()
                for j, y in enumerate(left):
                    h.update({y} if mask >> j & 1 else edges[y])
                return h

            holes.update(min((cover(m) for m in range(1 << len(left))), key=len))
    X -= holes | {n - x for x in holes}
    primes = {p for p in range(2, n) if n % p == 0 and all(p % j for j in range(2, p))}
    blocks = primes.copy()
    if choice != "many":
        blocks.update(gcd(x, n) for x in extra)
    return test_cover(ell, n, a, X, blocks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    count = 0
    for ell in (5, 11, 17):
        for g in ((7, 11, 13) if ell == 5 else (7, 13, 19)):
            count += example(ell, g, "one")
            if ell != 5 or g == 7:
                count += example(ell, g, "many")
        if ell != 5:
            for g in (7, 7*13):
                count += example(ell, g, "two")
    print("Checked", count, "cycle partitions requiring transitive members.")
