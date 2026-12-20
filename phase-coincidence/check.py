"""Exact finite diagnostics for Coinciding returns. Python 3.10+."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod


def subsets(items):
    for n in range(len(items) + 1):
        yield from combinations(items, n)


@cache
def augment(rows, col):
    row = list(map(Fraction, col))
    for pivot, r in rows:
        k = row[pivot]
        row = [x - k * y for x, y in zip(row, r)]
    if not any(row):
        return rows
    j = next(i for i, x in enumerate(row) if x)
    new = tuple(x / row[j] for x in row)
    return tuple(sorted(rows + ((j, new),)))


def ranks():
    cases = transitions = spaces = 0
    for k, stages in [(3, 5), (4, 4), (5, 3)]:
        cols = tuple(tuple(x - b[0] for x in b[1:]) for b in product((0, 1), repeat=k))
        bases = set()
        for seq in product(cols, repeat=stages):
            basis = ()
            rank_sum = pivot_sum = 0
            for j, col in enumerate(seq[::-1]):
                old = len(basis)
                basis = augment(basis, col)
                assert len(basis) in [old, old + 1]
                pivot_sum += (stages - 1 - j) * (len(basis) - old)
                if j < stages - 1:
                    rank_sum += len(basis)
                transitions += 1
                bases.add(basis)
            assert rank_sum == pivot_sum
            cases += 1
        for basis in bases:
            matches = sum(augment(basis, x) == basis for x in cols)
            assert matches <= 2 ** (1 + len(basis))
            spaces += 1
    return cases, transitions, spaces


def products():
    ps = (2, 3, 5, 7, 11, 13)
    tested = mass = 0
    for inds in subsets(tuple(range(6))):
        for repeated in [False, True]:
            vals = [
                prod(ps[i // 2 if repeated else i] for i in s) for s in subsets(inds)
            ]
            # Maximum in [t,2t) versus collisions with one chosen subset.
            peak = max(sum(t <= w < 2 * t for w in vals) for t in vals)
            for k in range(2, 6):
                total = sum(
                    sum(t < 2 * w and w < 2 * t for w in vals) ** (k - 1) for t in vals
                )
                assert total >= peak**k
                tested += 1
                mass += total
    for k in range(1, 5):
        lhs = sum(Fraction(1, prod(s)) for s in combinations(ps, k))
        rhs = sum(
            Fraction(1, prod(s)) for s in product(ps, repeat=k) if len(set(s)) == k
        )
        assert lhs * factorial(k) == rhs
    return tested, mass


def valuation(n, p):
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def modules():
    # An enlargement at place ell uses first coordinate, index ell.
    ps = (2, 3, 5, 7)
    arrays = checks = shared = collided = 0
    for ls in (ps, (3, 2, 7, 5), (2, 3, 3, 7), (3, 3, 7, 7)):
        place = dict(zip(ps, ls))
        choices = [s for s in subsets(ps) if len({place[t] for t in s}) == len(s)]
        for left, right in product(choices, repeat=2):
            d, q = prod(left), prod(right)
            arrays += 1
            for p in ps:
                ell = place[p]
                if any(t != p and place[t] == ell for t in left + right):
                    collided += 1
                    continue

                source = valuation(d, ell)
                target = valuation(q, ell)

                def exponent(factors, place=place, ell=ell):
                    return valuation(prod(factors), ell) - sum(
                        place[u] == ell for u in factors
                    )

                b = exponent(set(left) | {p}) - int(p not in left) * valuation(p, ell)
                bprime = exponent(set(right) | {p}) - int(p not in right) * valuation(
                    p, ell
                )
                join = set(left) | set(right) | {p}
                assert exponent(join) == b + valuation(prod(join - set(left)), ell)
                assert exponent(join) == bprime + valuation(
                    prod(join - set(right)), ell
                )
                assert bprime == b + target - source
                shared += int(p in left and p in right)
                for a in range(ell**2):
                    # First coordinate of w' is (a+ell^2)/q.
                    if valuation(a + ell**2, ell) - target + exponent(right) < 0:
                        continue
                    x = a + ell**2
                    allowed = valuation(x, ell) - source + b >= 0
                    assert allowed == (valuation(x, ell) - target + bprime >= 0)
                    if p in right:
                        assert allowed
                    checks += 1
    return arrays, checks, shared, collided


def sieve():
    ps = (2, 3, 5, 7, 11)
    size = prod(ps)
    exact = Counter(tuple(p for p in ps if n % p == 0) for n in range(size))
    cases = 0
    for f in subsets(ps):
        rest = tuple(p for p in ps if p not in f)
        estimate = 0
        for j in range(len(rest) + 1):
            estimate += (-1) ** j * sum(
                size // (prod(f) * prod(g)) for g in combinations(rest, j)
            )
            assert estimate == sum(
                count * sum((-1) ** i * comb(len(h) - len(f), i) for i in range(j + 1))
                for h, count in exact.items()
                if set(f) <= set(h)
            )
            assert (-1) ** j * (estimate - exact[f]) >= 0
            cases += 1
        assert estimate == exact[f] == prod(p - 1 for p in rest)
    return cases, size


if __name__ == "__main__":
    print("pivots", *ranks())
    print("products", *products())
    print("modules", *modules())
    print("sieve", *sieve())
