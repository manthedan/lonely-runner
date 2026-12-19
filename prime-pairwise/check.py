"""Exact diagnostics for conditional marks and the tuple graph."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product


def relative_square():
    # Enumerate the sample on one factor fiber. Integer centering uses the
    # fiber size as denominator. Test two different mark sets at each site.
    tests = pairs = 0
    for n in range(2, 9):
        for a in range(1, 1 << n):
            x = [n * ((a >> i) & 1) - a.bit_count() for i in range(n)]
            for b in range(1 << n):
                y = [n * ((b >> i) & 1) - b.bit_count() for i in range(n)]
                xy = sum(u * v for u, v in zip(x, y))
                square = sum(
                    x[i] * x[j] * y[i] * y[j] for i in range(n) for j in range(n)
                )
                assert square == xy**2
                ab = (a & b).bit_count()
                assert (not square) == (n * ab == a.bit_count() * b.bit_count())
                tests += 1
                pairs += square == 0
    print("relative square and independent pairs", tests, pairs)


def characters():
    # Nonzero binary characters are pairwise independent. They give sharp
    # Bessel for the unit-norm centered signs. Pair products repeat often.
    pairs = triples = rows = graphs = 0
    for k in range(2, 7):
        n = 1 << k
        table = [
            [1 - 2 * ((i & x).bit_count() % 2) for x in range(n)] for i in range(n)
        ]
        sums = [sum(row) for row in table]
        assert sums[0] == n and not any(sums[1:])
        for i, j in combinations(range(1, n), 2):
            p = i ^ j
            product_row = [x * y for x, y in zip(table[i], table[j])]
            assert product_row == table[p] and not sum(product_row)
            pairs += 1
            bessel = 0
            for u in range(1, n):
                val = sums[p ^ u]
                if k <= 4:
                    assert val == sum(x * y for x, y in zip(product_row, table[u]))
                bessel += val**2
                triples += 1
            assert bessel == n**2
            # Count disjoint ordered pairs with the same xor.
            good = [
                (u, p ^ u) for u in range(1, n) if u != p and not {u, p ^ u} & {i, j}
            ]
            assert len(good) == n - 4
            assert all(sums[p ^ u ^ v] == n and u != v for u, v in good)
            rows += 1
        # Graph of synthesis J on all ordered pairs. There are n-2
        # representations at each nonzero frequency, so JJ*=(n-2)I
        # on the nonconstant subspace. Project (0,h) onto the graph
        # and check orthogonality to every graph generator.
        coeffs = [(3 * i * i + 4 * i + 19) % 23 - 5 for i in range(n)]
        sol = [F(0)] * n
        for i, j in permutations(range(1, n), 2):
            p = i ^ j
            sol[p] += F(coeffs[p], n - 1)
        for i, j in permutations(range(1, n), 2):
            p = i ^ j
            assert F(coeffs[p], n - 1) + sol[p] - coeffs[p] == 0
            graphs += 1
        assert not sol[0]
    print(
        "orthogonal pairs, Bessel terms, fourth moment rows, graph",
        pairs,
        triples,
        rows,
        graphs,
    )


def ratios():
    def valuation(x, prime):
        s = 0
        while x % prime == 0:
            s += 1
            x //= prime
        return s

    trials = same = holes = 0
    for p in (2, 3, 5, 7, 11):
        for d, e in permutations(range(-33, 34), 2):
            if not d or not e:
                continue
            a, b, c = [valuation(v, p) for v in (d, e, e - d)]
            # r and r-1 are local units iff equal valuations.
            assert (a == b == c) == (b - a == 0 and c - a == 0)
            assert sorted((a, b, c))[1] == min(a, b, c)
            trials += 1
            same += a == b == c
        for depth in range(1, 4):
            size = p**depth
            # Count d in Z/p^k such that d*p^{-j} is integral.
            for pole in range(1, depth + 1):
                assert sum(d % p**pole == 0 for d in range(size)) == p ** (depth - pole)
                holes += size
    print("valuation comparisons, equal cases, pole tests", trials, same, holes)


def covering():
    # Last coordinate counts residual hits, 0 or 1. Every test trial covers.
    cells = [bits for bits in product((0, 1), repeat=4) if any(bits)]
    tests = passed = sharp = 0
    for n in range(1, 9):
        for sample in combinations_with_replacement(cells, n):
            cols = list(zip(*sample))
            weights = list(map(sum, cols))
            tests += 1
            if any(
                n * sum(x * y for x, y in zip(cols[i], cols[j]))
                != weights[i] * weights[j]
                for i, j in combinations(range(4), 2)
            ):
                continue
            passed += 1
            cost = sum(weights)
            assert cost >= n
            for s in weights[:3]:
                if s < n:
                    assert cost - s >= n
                    sharp += cost - s == n and s > 0
    assert sharp
    print(
        "covering laws, feasible laws, nontrivial equality tests", tests, passed, sharp
    )


if __name__ == "__main__":
    relative_square()
    characters()
    ratios()
    covering()
