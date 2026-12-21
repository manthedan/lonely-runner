"""Exact finite checks for integer steps, reciprocal sums and field recovery."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def height(r):
    return max(abs(r.numerator), r.denominator)


def check_steps():
    singles = pairs = 0
    for d in range(1, 19):
        for c in {F(i, j) for i in range(-4, 5) if i for j in range(1, 5)}:
            values = {}
            for r in range(-23, 24):
                if r in (0, d) or gcd(r, d) != 1:
                    continue
                ratio = F(r, d - r) / c
                assert ratio.numerator % (abs(r) // gcd(r, c.numerator)) == 0
                values[r] = ratio
                singles += 1
            for x, y in combinations(values, 2):
                u, v = x * (d - y), y * (d - x)
                common = gcd(u, v)
                assert gcd(common, d) == 1 and (x - y) % common == 0
                a = values[x] / values[y]
                assert a == F(u, v)
                assert d <= 2 * height(a)
                if max(abs(x), abs(y)) <= 2 * min(abs(x), abs(y)):
                    assert max(abs(x), abs(y)) <= 8 * height(a)
                pairs += 1
    print("reduced numerators, cross ratios", singles, pairs)


def check_sumsets():
    choices = [s for size in range(2, 5) for s in combinations(range(5), size)]
    checks = powers = injective = 0
    for A, B in product(choices, repeat=2):
        diff = len({x - x1 for x in A for x1 in A}) * len(
            {y - y1 for y in B for y1 in B}
        )
        for c, gamma in [(F(-5, 2), F(1, 2)), (F(-2), F(-3)), (F(4, 3), F(-2, 3))]:
            counts = Counter(x + gamma * y for x in A for y in B)
            assert max(counts.values()) * len(counts) <= diff
            scale = gamma / c
            base = len({x - scale * y for x in A for y in A})
            assert base * len(B) <= len(counts) * len({x + c * y for x in A for y in B})
            checks += 1
            for k in (1, 2, 3):
                count = len({x - scale**k * y for x in A for y in A})
                assert count * len(A) ** (k - 1) <= base**k
                if height(scale) ** k > max(A) - min(A):
                    assert count == len(A) ** 2
                    injective += 1
                powers += 1
    print("sumset tests, powered dilations, injective", checks, powers, injective)


def valuation(n, p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def witness(values, denominator, edges):
    size = len(values)
    d = [1] * size
    h = dict.fromkeys(edges, 1)
    for p in (2, 3, 5, 7, 11, 13):
        exponents = [valuation(n, p) for n in values]
        i = max(range(size), key=exponents.__getitem__)
        trim = max(0, 2 * exponents[i] - sum(exponents))
        assert denominator % (p**trim) == 0
        d[i] *= p**trim
        exponents[i] -= trim
        tokens = [j for j, e in enumerate(exponents) for _ in range(2 * e)]
        half = len(tokens) // 2
        for j, k in zip(tokens[:half], tokens[half:]):
            assert j < k
            h[j, k] *= p
    for i, n in enumerate(values):
        assert n % d[i] == denominator % d[i] == 0
        assert (n // d[i]) ** 2 == prod(h[e] for e in h if i in e)
    return tuple(d), tuple(h[e] for e in edges)


def check_reciprocals():
    tuples = groups = 0
    for signs in ((1, 1, 1), (1, -1, -1, 1)):
        k = len(signs)
        edges = tuple(combinations(range(k), 2))
        records = defaultdict(set)
        for values in product(range(1, 15), repeat=k):
            s = sum(F(e, n) for e, n in zip(signs, values))
            d, h = witness(values, s.denominator, edges)
            records[s, d].add(h)
            tuples += 1
        for assignments in records.values():
            sizes = []
            for i in range(k):
                indices = [j for j, e in enumerate(edges) if i in e]
                sizes.append(len({tuple(x[j] for j in indices) for x in assignments}))
            assert len(assignments) ** 2 <= prod(sizes)
            groups += 1
    print("reciprocal tuples, edge projection bounds", tuples, groups)


# Low coefficient first. Empty tuple denotes zero.
def trim(v):
    v = list(v)
    while v and not v[-1]:
        v.pop()
    return tuple(v)


def times(p, q):
    a = [F(0)] * (len(p) + len(q))
    for i, b in enumerate(p):
        for j, d in enumerate(q):
            a[i + j] += b * d
    return trim(a)


def division(p, q):
    r = list(p)
    out = [F(0)] * max(0, len(p) - len(q) + 1)
    while len(r) >= len(q):
        j = len(r) - len(q)
        out[j] = v = r[-1] / q[-1]
        for i, coeff in enumerate(q):
            r[i + j] -= v * coeff
        r = list(trim(r))
    return trim(out), tuple(r)


def pgcd(p, q):
    while q:
        p, q = q, division(p, q)[1]
    return tuple(v / p[-1] for v in p)


def equation(first, second, ratios):
    terms = Counter(first)
    terms.subtract(second)
    indices = [n for n, v in terms.items() if v]
    out = [F(0)] * len(indices)
    for n in indices:
        summand = (F(terms[n]),)
        for m in indices:
            if m != n:
                summand = times(summand, (F(1), ratios[m]))
        for i, coeff in enumerate(summand):
            out[i] += coeff
    return trim(out)


def check_recovery():
    systems = equations = 0
    for S in [(1, 2, 3, 4), (-4, -3, -1, 2), (1, 2, 4, 8), (-7, 2, 5, 6, 10)]:
        for D in (-13, 3, 5, 11, 23):
            if D in S:
                continue
            for n0 in S:
                t = F(n0, D - n0)
                ratios = {n: F(n, D - n) / t for n in S}
                groups = defaultdict(list)
                for group in combinations_with_replacement(S, 4):
                    groups[sum(group)].append(group)
                divisor = ()
                for group in groups.values():
                    for left, right in combinations(group, 2):
                        poly = equation(left, right, ratios)
                        assert poly and sum(v * t**i for i, v in enumerate(poly)) == 0
                        divisor = pgcd(divisor, poly)
                        equations += 1
                assert divisor
                for root in [F(0)] + [-1 / r for r in ratios.values()]:
                    while True:
                        quotient, remainder = division(divisor, (-root, F(1)))
                        if remainder:
                            break
                        divisor = quotient
                assert len(divisor) >= 2
                assert -divisor[-2] / (len(divisor) - 1) == t
                assert divisor == prod_polynomial(t, len(divisor) - 1)
                systems += 1
    print("scalar recovery systems, polynomial identities", systems, equations)


def prod_polynomial(root, degree):
    p = (F(1),)
    for _ in range(degree):
        p = times(p, (-root, F(1)))
    return p


check_steps()
check_sumsets()
check_reciprocals()
check_recovery()
