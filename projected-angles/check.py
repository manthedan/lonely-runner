"""Exact diagnostics for prime paths after step projection."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def split(ds):
    d = lcm(*ds)
    tail = d
    coords = [1] * 3
    for p in range(2, max(ds) + 1):
        if tail % p:
            continue
        q = 1
        while tail % p == 0:
            tail //= p
            q *= p
        owner = next(i for i, h in enumerate(ds) if h % q == 0)
        coords[owner] *= q
    assert tail == 1 and prod(coords) == d
    return d, coords


def steps():
    times = triples = repeated = 0
    for ds in product(range(1, 13), repeat=3):
        d, coords = split(ds)
        triples += 1
        repeated += any(gcd(ds[i], ds[i - 1]) > 1 for i in range(3))
        assert len({tuple(j % h for h in coords) for j in range(d)}) == d
        for j in range(d):
            for i in range(3):
                jj = (j + d // coords[i]) % d
                assert all((jj - j) % coords[k] == 0 for k in range(3) if k != i)
                assert (jj - j) * ds[i] % d == 0
                times += 1
    print("Steps", triples, repeated, times)


def densities():
    cases = 0
    for masks in product(range(16), repeat=3):
        events = [set() for _ in range(3)]
        for x in product(range(2), repeat=3):
            for i in range(3):
                if masks[i] >> (2 * x[i - 2] + x[i - 1]) & 1:
                    events[i].add(x)
        assert len(set.intersection(*events)) ** 2 * 8 <= prod(map(len, events))
        cases += 1
    print("Conditional densities", cases)


def lifting():
    changed = permuted = tested = 0
    for q in range(1, 21):
        for a in range(q):
            if gcd(q, a) > 1:
                continue
            for d in range(1, 43):
                for j in range(d):
                    g = gcd(a + j * q, q * d)
                    assert d % g == 0
                    assert Fraction(a + j * q, q * d).denominator == q * d // g
                    tested += 1
                    changed += g > 1
                for p in (2, 3, 5, 7, 11):
                    if d % p == 0:
                        continue
                    jj = {((p * (a + j * q)) // q) % d for j in range(d)}
                    assert len(jj) == d
                    permuted += 1
    print("Lifted fractions", tested, changed, permuted)


def paths():
    # A discrete model with exactly ell prime choices per good lift.
    primes = (5, 7, 11, 13, 17)
    paths = choices = weighted = 0
    for d in (2, 3, 4, 6, 8, 9, 12, 16, 18, 24):
        for cells, short in ((110, 10), (121, 11), (70, 7), (85, 5)):
            for ell in range(1, 5):
                bins = defaultdict(set)
                weights = {}
                for x in range(cells):
                    good = [j for j in range(d) if (x + j) % 3]
                    scores = defaultdict(int)
                    for j in good:
                        rotate = (j * x + x + j**2) % len(primes)
                        for step in range(ell):
                            p = primes[(rotate + step) % len(primes)]
                            s = p * (x + cells * j) % (cells * d)
                            base = s % cells
                            assert base == p * x % cells
                            b = base * short // cells
                            bins[b].add(s // cells)
                            scores[p, b] += 1
                            choices += 1

                    assert sum(scores.values()) == ell * len(good)
                    assert max(scores.values()) <= len(good)
                    for (p, b), score in scores.items():
                        weights[x, p, b] = (
                            Fraction(score, len(good)),
                            Fraction(len(good), d),
                        )
                    paths += 1
                for (_, _, b), (w, density) in weights.items():
                    assert w * density <= Fraction(len(bins[b]), d)
                    weighted += 1
    print("Left vertices, selected primes, edge checks", paths, choices, weighted)


if __name__ == "__main__":
    steps()
    densities()
    lifting()
    paths()
