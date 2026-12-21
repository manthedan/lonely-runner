"""Exhaustive tests of the center credit and prime-power accounting."""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm


def family(V):
    return [s for n in range(len(V) + 1) for s in combinations(V, n)]


def centers(V):
    return {Fraction(n, v) for v in V for n in range(v)}


def main():
    tested = restricted = prime = newly = 0
    for V in [
        (1, 2, 3, 4, 6, 8),
        (2, 4, 6, 9, 12, 18),
        (3, 6, 7, 14, 21, 42),
        (4, 5, 8, 10, 15, 20),
    ]:
        # All lengths in units of 2/(N*lcm(V)).
        L = lcm(*V)
        points = sorted(centers(V))
        sizes = {v: L // v for v in V}
        subs = family(V)
        widths = {
            S: tuple(
                max((sizes[v] for v in S if v % z.denominator == 0), default=0)
                for z in points
            )
            for S in subs
        }
        for a, d in [(1, 1), (4, 3), (2, 1), (7, 1)]:

            def charge(A, T, widths=widths, a=a, d=d):
                return sum(
                    m
                    for m, n in zip(widths[A], widths[T], strict=True)
                    if a * n < d * m
                )

            for S in subs:
                C = charge(V, S)
                assert d * sum(widths[V]) <= d * C + a * sum(widths[S])
                assert a * C <= a * (sum(widths[V]) - sum(widths[S])) + d * sum(
                    widths[V]
                )
                assert C <= charge(V, S[:-1])
                tested += 1
                for A in subs:
                    T = tuple(v for v in S if v in A)
                    omitted = tuple(v for v in V if v not in A)
                    cross = sum(
                        min(x, y)
                        for x, y in zip(widths[A], widths[omitted], strict=True)
                    )
                    drop = charge(A, T) - C
                    assert d * drop <= a * cross
                    newly += drop > 0
                    restricted += 1
            for G, p in [(2, 2), (4, 2), (8, 2), (3, 3), (9, 3), (5, 5), (25, 5)]:
                S = tuple(v for v in V if v % G == 0)
                for D in [p, G]:
                    W = tuple(v for v in V if G // gcd(G, v) >= D)
                    wins = sum(
                        x for x, y in zip(widths[V], widths[W], strict=True) if x == y
                    )
                    assert D * d * (wins - charge(V, S)) <= a * sum(widths[S])
                    prime += 1
    assert newly > 0
    print(tested, "charges and", prime, "prime-power bounds")
    print(restricted, "restrictions including", newly, "strict charge increases")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
