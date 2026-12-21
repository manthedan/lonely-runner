"""Finite congruence, clipping and gap tests for Aligned Pairs."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def fiber(p, q, m, j):
    return list(product(range(m), range(j, p * p, p), range(q)))


def swap(x, p, q, m, j, k):
    # The middle source residue is known modulo p**2, the last modulo q.
    a, b, c = x
    assert b % p == j
    a1 = a * q * pow(p, -1, m) % m
    b1 = q * ((b - j) // p) % p
    c1 = k + q * (c * pow(p, -1, q) % q)
    return a1, c1, b1


def labels():
    moves = pairs = different = clips = 0
    for p, q, m, ell in ((2, 5, 3, 3), (3, 7, 4, 2), (5, 7, 2, 2)):
        assert (q - p) % m == 0 and m % ell == 0
        targets = [fiber(q, p, m, k) for k in range(q)]
        all_points = [v for block in targets for v in block]
        rank = {v: i for i, v in enumerate(all_points)}
        cap = len(all_points) ** 2

        def weight(x, y, ell=ell, rank=rank):
            if (x[0] - y[0]) % ell == 0:
                return 0
            return 1 + (3 * rank[x] + 5 * rank[y]) % 11

        full = sum(weight(v, w) for v in all_points for w in all_points)
        same = sum(weight(v, w) for block in targets for v in block for w in block)
        assert 0 < same < full and cap < full

        for lim in (cap, full + 1):
            factor = F(min(full, lim), full)
            clips += factor < 1
            source = 0
            for j in range(p):
                block = fiber(p, q, m, j)
                for k in range(q):
                    image = [swap(v, p, q, m, j, k) for v in block]
                    moves += len(image)
                    assert sorted(image) == targets[k]
                    for x, u in zip(block, image, strict=True):
                        assert x == swap(u, q, p, m, k, j)
                        assert x[0] == u[0]
                        root_sum = 0
                        for y, v in zip(block, image, strict=True):
                            if x == y:
                                continue
                            pairs += 1
                            if (x[0] - y[0]) % ell:
                                different += 1
                                root_sum += weight(u, v)
                        assert root_sum * factor <= lim
                        source += root_sum
            assert factor * F(source, q) == F(p, q) * factor * same
    print("Residues", moves, pairs, different, clips)


def gaps():
    lists = trials = count = finite = 0
    for p, q in ((2, 5), (3, 11), (5, 13)):
        t = F(q, p)
        src = [(i**3 + 7 * i, i % p) for i in range(-22, 23)]
        for j in range(p):
            for k in range(q):
                lists += 1
                target = [(s * t, k) for s, b in src if b == j]
                target += [(s * t + F(1, 2 * p), (k + 1) % q) for s, _ in src]
                target.sort()

                for s, b in src:
                    if b != j:
                        continue
                    gs = [u - s for u, a in src if u > s and a == j]
                    gt = [v - t * s for v, a in target if v > s * t and a == k]
                    assert [t * d for d in gs] == gt
                    for i in range(30):
                        trials += 1
                        if i >= len(gs):
                            continue
                        finite += 1
                        assert t * gs[i] == gt[i]
                        # Disjoint target ranges for [a,b]=[10,20] at C=2*5**j.
                        visits = sum(
                            10 * c <= gt[i] <= 40 * c for c in (2, 10, 50, 250)
                        )
                        assert visits <= 1
                        count += visits
    assert 0 < count < finite < trials
    print("Ordered gaps", lists, trials, finite, count)


def scales():
    weighted = rays = shifted = 0
    for p, q, V in product((2, 3, 5), (13, 17, 19), range(2, 8)):
        t = F(q, p)
        for inverse in (16, 24, 32):
            x = F(1, inverse)
            # x = exp(-lambda); take arbitrary positive rational c_r.
            for n in range(5):
                indices = tuple(range(2, 2 + n))
                bs, bt = F(1), F(1)
                for r in indices:
                    c = F(2 * r - 1, r + 7)
                    bs *= c * x
                    bt *= c * (x * t)
                    shifted += 1
                assert p**n / bs == q**n / bt
                assert F(p, q) * p**n / (bs * V) == q**n / (bt * V * t)
                weighted += 1

    for r, ell in product(range(2, 6), (2, 3, 5, 7)):
        v = list(product(range(ell), repeat=r))[1:]
        expected = F(ell ** (r - 1) - 1, ell**r - 1)
        for i in range(r):
            assert F(sum(a[i] == 0 for a in v), len(v)) == expected
            assert expected <= F(1, ell)
            rays += len(v)
    print("Weights", weighted, shifted, rays)


def shortest():
    tests = small = cutoff = lines = 0
    for p, q, ell in ((73, 79, 3), (113, 131, 3), (151, 163, 2), (313, 367, 2)):
        for b in (*range(p), None):

            def in_h(x, y, b=b, p=p):
                return ((x + b * y if b is not None else y) % p) == 0

            def points(r):
                return [
                    (x, y)
                    for x, y in product(range(-r, r + 1), repeat=2)
                    if (x, y) > (0, 0) and in_h(x, y)
                ]

            def norm(a):
                return a[0] ** 2 + a[1] ** 2

            # Enumerate all vectors up to twice sqrt(p), which includes
            # a shortest one by checking the returned length directly.
            bound = 2 * isqrt(p)
            a = min(points(bound), key=norm)
            assert norm(a) <= bound**2
            for inv in range(9, 14):
                # delta=1/inv, so R²=pq/inv².
                short = [
                    w
                    for w in points(isqrt(p * q) // inv)
                    if norm(w) * inv**2 < p * q and gcd(*w) == 1
                ]
                for c in (*range(ell), None):
                    tests += 1

                    allowed = [
                        (x, y)
                        for x, y in short
                        if (x + c * y if c is not None else y) % ell == 0
                    ]
                    dirs = {(x * pow(y, -1, q)) % q if y % q else q for x, y in allowed}
                    lines += len(dirs)
                    assert len(dirs) <= len(allowed)
                    if 4 * norm(a) < inv**2:
                        # Strictly below 1/(2 delta). No independent second vector.
                        small += 1
                        assert q * norm(a) < p * inv**2
                        assert all(x * a[1] == y * a[0] for x, y in allowed)
                        assert len(dirs) <= 1
                    else:
                        cutoff += len(dirs) > 1
    assert small and cutoff and lines
    print("Short lines", tests, small, cutoff, lines)


if __name__ == "__main__":
    labels()
    gaps()
    scales()
    shortest()
