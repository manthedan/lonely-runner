"""Finite exact checks of slice sums, matching arcs and q=p² extraction."""

from itertools import combinations, pairwise, product
from math import comb, lcm
from random import Random


def slice_test():
    # Compute endpoints by intersecting the supporting half-spaces, separately
    # from the gap decomposition used in the proof. All widths are integers
    # after scaling by den times the least common multiple of the heights.
    den = 7
    pool = ((1, -1), (1, 0), (1, 1), (1, 2), (2, -1), (2, 1), (3, 1))
    trials = doubles = sharp = 0
    for n in (2, 3, 4):
        for columns in combinations(pool, n):
            scale = lcm(*(a for a, _ in columns))
            rays = sorted((scale * z // a, a) for a, z in columns)
            assert len({s for s, _ in rays}) == n
            for weights in product(range(1, den), repeat=n):
                heights = [a * b for (_, a), b in zip(rays, weights)]
                total = sum(heights)
                slopes = [s for s, a in rays]
                facets = []
                for s in slopes:
                    values = [(x - s) * t for x, t in zip(slopes, heights)]
                    facets.append(
                        (
                            s,
                            sum(min(0, x) for x in values),
                            sum(max(0, x) for x in values),
                        )
                    )
                gaps = [
                    (slopes[j] - slopes[j - 1], sum(heights[:j])) for j in range(1, n)
                ]
                widths = []
                for t in range(total + 1):
                    hi = min(s * t + v for s, _, v in facets)
                    lo = max(s * t + v for s, v, _ in facets)
                    w = sum(d * min(t, total - t, h, total - h) for d, h in gaps)
                    assert hi - lo == w
                    widths.append(w)
                for r in range(den):
                    row = widths[r::den]
                    bound = (sum(weights) - den) * scale
                    assert sum(row) >= bound
                    trials += 1
                    if len(row) == 2 and min(row) > 0:
                        doubles += 1
                        if sum(row) == bound:
                            sharp += 1
                            assert n == 2 and max(a for _, a in rays) == 1
                            assert slopes[1] - slopes[0] == scale
                            assert row == [scale * r, scale * (total - den - r)]
    assert 0 < sharp < doubles < trials
    print(f"Checked {trials} slice sums, {doubles} with two levels, {sharp} sharp")


def arc_test():
    # Open arcs with endpoints on an N-grid overlap iff some open grid cell is
    # shared. For each X family independently maximize every admissible Y arc.
    n = 6
    arcs = [
        sum(1 << ((j + k) % n) for k in range(length))
        for j in range(n)
        for length in range(1, n)
    ]
    trials = equalities = 0
    for m in (2, 3, 4):
        for xs in combinations(arcs, m):
            lengths = []
            for x in xs:
                other = 0
                for y in xs:
                    if x != y:
                        other |= y
                best = max(
                    (t.bit_count() for t in arcs if x & t and not other & t), default=0
                )
                if not best:
                    break
                lengths.append(x.bit_count() + best)
            else:
                assert sum(lengths) <= 2 * n
                trials += 1
                equalities += sum(lengths) == 2 * n
    assert equalities and trials >= equalities
    print(f"Checked {trials} matching arc families, {equalities} sharp maxima")


def steps(n, k):
    if n == 1:
        yield (k,)
        return
    for j in range(1, k - n + 2):
        for rest in steps(n - 1, k - j):
            yield (j,) + rest


def low_digits():
    trials = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29):
        q = p * p
        for a, b, c in steps(3, 2 * (p + 1)):
            if max(a, b, c) >= p + 1:
                continue
            # X^i Y^j (X+Y)^k after normalizing the three directions.
            i, j, k = ((p - 1) * x for x in (a, b, c))
            assert (i % p) + (j % p) + (k % p) == p - 2
            assert comb(k, q - 1 - i) % p == 0
            trials += 1
    print(f"Checked {trials} three-direction plane coefficients")


def coefficient_test():
    rng = Random(621)
    trials = triples = nonzero = 0
    for p, count in ((3, 20), (5, 3)):
        q = p * p
        for _ in range(count):
            n = rng.randint(7, 10)
            base = (q - 1) * 4
            while True:
                gaps = [0] + sorted(rng.sample(range(1, base), n - 1)) + [base]
                exps = [y - x for x, y in pairwise(gaps)]
                if max(exps) < q:
                    break
            pool = list(product((-1, 0, 1), repeat=3))
            pool.remove((0, 0, 0))
            columns = rng.sample(pool, n)
            # Laurent coefficients grouped by their residue modulo q. Record
            # total weight and the three weighted floor quotients, carrying
            # whenever a residue moves across a multiple of q.
            laurent = {(0, 0, 0): (1, 0, 0, 0)}
            ordinary = {(0, 0): 1}
            for (a, b, c), exp in zip(columns, exps):
                for _ in range(exp):
                    new = {}
                    for (x, y, z), (w, i, j, k) in laurent.items():
                        dx, u = divmod(x + a, q)
                        dy, v = divmod(y + b, q)
                        dz, t = divmod(z + c, q)
                        new[u, v, t] = (w, i + w * dx, j + w * dy, k + w * dz)
                    for key, (w, i, j, k) in laurent.items():
                        A, B, C, D = new.get(key, (0, 0, 0, 0))
                        new[key] = (A - w, B - i, C - j, D - k)
                    laurent = {
                        key: tuple(t % p for t in row)
                        for key, row in new.items()
                        if any(t % p for t in row)
                    }
                    # Ordinary homogeneous product, dropping the z exponent.
                    new = {}
                    for (i, j), w in ordinary.items():
                        for key, mul in (((i + 1, j), a), ((i, j + 1), b), ((i, j), c)):
                            new[key] = (new.get(key, 0) + w * mul) % p
                    ordinary = {key: w for key, w in new.items() if w}
            matrix = []
            for i, j in ((2 * q - 1, q - 1), (q - 1, 2 * q - 1), (q - 1, q - 1)):
                matrix.append(
                    [ordinary.get(t, 0) for t in ((i - 1, j), (i, j - 1), (i, j))]
                )
            nonzero += any(any(row) for row in matrix)
            zero = (0, 0, 0, 0)
            bias = laurent.get((0, 0, 0), zero)[1:]
            for residue in product(range(q), repeat=3):
                w, *vals = laurent.get(residue, zero)
                assert w == 0
                # Shift u is minus this residue, so floor quotients are exact.
                assert vals == [
                    (v - sum(s * t for s, t in zip(row, residue))) % p
                    for v, row in zip(bias, matrix)
                ]
                triples += 1
            trials += 1
    assert nonzero
    print(
        f"Checked {trials} prime-square products, {nonzero} nonzero matrices, {triples} shifts"
    )


if __name__ == "__main__":
    slice_test()
    arc_test()
    low_digits()
    coefficient_test()
