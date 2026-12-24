#!/usr/bin/env python3
"""Wave 66B. Standalone integer search and rational certificates."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def edge(n, c, p, q):
    # Time p/(Nq). Strict inequality includes neither boundary.
    period = n * q
    return tuple(v for v in range(1, n*c)
                 if (v*p + q - 1) % period < 2*q - 1)


def endpoint_edges(n, c):
    # The minus endpoints are reflections of plus endpoints.
    result = set()
    for v in range(1, n*c):
        for k in range(v):
            e = edge(n, c, k*n + 1, v)
            if len(e) > 3*c - 2:
                m = gcd(k, v)
                d = v // m
                check(m >= 3*c and e == tuple(range(d, v, d)),
                      ("large occurrence", n, c, k, v, e))
                small = edge(n, c, (k//m)*2*c*n + 1, 2*c*d)
                check(small == tuple(range(d, 2*c*d, d)),
                      ("compression", n, c, k, v))
            result.add(e)
    return result


def minimal(edges):
    # All strict supersets are redundant for both optimizations.
    kept = []
    for e in sorted(edges, key=lambda a: (len(a), a)):
        s = frozenset(e)
        if not any(f <= s for f in kept):
            kept.append(s)
    return [tuple(sorted(f)) for f in kept]


def small_edges(n, c):
    result = {tuple(range(n, c*n, n))}
    for d in range(1, n):
        if (c+1)*d >= c*n or any(
                gcd(v, d) == 1 and v <= (c+1)*(n-d)
                for v in range(c*n-d, c*n)):
            result.add(tuple(range(d, (c+1)*d, d)))
    if c == 2:
        result.update((r, 2*n-r) for r in range(1, n) if gcd(r, 2*n) == 1)
    return result


def structure(n, c, edges, clutter):
    check({e for e in edges if len(e) <= c} == small_edges(n, c),
          ("short rows", n, c))
    check(max(map(len, clutter)) <= 3*c-2, ("rank", n, c))
    check(all(e and e[0] <= n for e in edges), ("upper cover", n, c))
    # Uniform fractional barrier, scaled by C+1.
    extra = {d for d in range(1, n) if c*d <= n or (c+1)*d >= c*n
             or (c == 2 and d % 2)}
    check(all(len(e) + len(extra.intersection(e)) + 2*(n in e) >= c+1
              for e in edges), ("fractional cover", n, c))
    for k in range(1, c*n):
        if 2*k > (2*c-1)*(n+1)+2 and n >= 8*c:
            expected = tuple(range(1, c)) + tuple(range(k-2*c+1, k))
            check(edge(n, c, n+1, k) == expected and expected in clutter,
                  ("sharp window", n, c, k))


def fractional_certificate(edges, clutter):
    x = (394, 412, 283, 414, 287, 407, 297, 373, 329, 557, 317, 271, 256,
         263, 83, 251, 182, 261, 202, 302, 207, 458, 311, 411, 279, 763,
         92, 160, 119, 160, 131, 182, 244, 160, 101, 337, 92, 121)
    # Zero-based indices in the full minimal list sorted by (size, tuple).
    y = {0: 1019, 3: 735, 5: 822, 6: 1019, 7: 942, 8: 563, 10: 160,
         17: 48, 26: 423, 27: 140, 28: 343, 32: 197, 36: 502, 37: 77,
         40: 255, 41: 29, 43: 69, 46: 440, 52: 207, 54: 77, 62: 267,
         64: 29, 70: 34, 71: 374, 76: 242, 79: 5, 80: 37, 85: 65,
         94: 77, 101: 166, 123: 259, 129: 8, 132: 243, 147: 53, 148: 543}
    check(len(x) == 38 and min(x) >= 0 and min(y.values()) >= 0, "LP signs")
    check(all(sum(x[v-1] for v in e) >= 1019 for e in edges), "primal")
    load = Counter()
    for i, weight in y.items():
        e = clutter[i]
        check(e in edges and len(e) <= 5, "dual support")
        for v in e:
            load[v] += weight
    check(max(load.values()) <= 1019, "dual")
    check(sum(x) == sum(y.values()) == 10469, "objective")
    check(Fraction(sum(x), 1019) < 12, "strict gap")
    check(Counter(map(len, clutter)) == {2: 1, 3: 7, 4: 53, 5: 115, 6: 17, 7: 2},
          "clutter histogram")
    check(edge(13, 3, 3*13, 104) == (1, 2, 33, 34, 35, 36, 37)
          and (1, 2, 33, 34, 35, 36, 37) in clutter, "size seven")


def small_cover_exists(n, c, clutter):
    cap = 2*c-1
    rows = sorted((e for e in clutter if len(e) <= cap), key=lambda e: -sum(e))
    # Vertex masks index speeds. Row masks index constraints.
    vertices = [sum(1 << v for v in e) for e in rows]
    incident = [0] * (n*c)
    by_size = [0] * (cap+1)
    for i, e in enumerate(rows):
        by_size[len(e)] |= 1 << i
        for v in e:
            incident[v] |= 1 << i

    # For each possible residual row, keep rows avoiding all its live vertices.
    disjoint = {}
    for e in rows:
        for s in range(2, len(e)+1):
            for sub in combinations(e, s):
                touching = mask = 0
                for v in sub:
                    touching |= incident[v]
                    mask |= 1 << v
                disjoint[mask] = ~touching

    def visit(left, forbidden, budget, sizes):
        # sizes[j] partitions the rows by size after forbidden vertices vanish.
        # Inclusion deletes rows, so only exclusions change this partition.
        if left & sizes[0]:
            return False
        while left & sizes[1]:
            units = left & sizes[1]
            i = (units & -units).bit_length() - 1
            v = (vertices[i] & ~forbidden).bit_length() - 1
            left &= ~incident[v]
            budget -= 1
            if budget < 0:
                return False
        if not left:
            return True
        if budget == 0:
            return False

        available = left
        packed = first = 0
        for size in range(2, cap+1):
            candidates = available & sizes[size]
            while candidates:
                i = (candidates & -candidates).bit_length() - 1
                residual = vertices[i] & ~forbidden
                if not first:
                    first = residual
                packed += 1
                if packed > budget:
                    return False
                available &= disjoint[residual]
                candidates &= available
            if not available:
                break

        # Branching order only. Both choices are checked before returning False.
        best = -1
        while first:
            bit = first & -first
            v = bit.bit_length() - 1
            hit = left & incident[v]
            score = (hit.bit_count() + 10*(hit & sizes[2]).bit_count()
                     + 4*(hit & sizes[3]).bit_count())
            if score > best:
                best, pivot = score, v
            first -= bit
        hit = incident[pivot]
        if visit(left & ~hit, forbidden, budget-1, sizes):
            return True
        smaller = [(a & ~hit) | (b & hit)
                   for a, b in zip(sizes, sizes[1:] + [0])]
        return visit(left, forbidden | (1 << pivot), budget, smaller)

    return visit((1 << len(rows))-1, 0, n-1, by_size)


def main():
    for c, last in ((3, 30), (4, 17), (2, 16), (5, 10)):
        for n in range(2, last+1):
            edges = endpoint_edges(n, c)
            clutter = minimal(edges)
            structure(n, c, edges, clutter)
            if (n, c) == (13, 3):
                fractional_certificate(edges, clutter)
                print("C=3 N=13 full and capped LP optimum 10469/1019")
            if c in (3, 4):
                check(not small_cover_exists(n, c, clutter), ("small cover", n, c))
        if c in (3, 4):
            print(f"C={c} N=2..{last} cap={2*c-1} and full tau=N")
    print("Structural checks passed")


if __name__ == "__main__":
    main()
