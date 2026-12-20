"""Exact finite tests of the independent-copy argument."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def local(x, p):
    t = 0
    while x.numerator % p == 0:
        x /= p
        t += 1
    while x.denominator % p == 0:
        x *= p
        t -= 1
    return t, x.numerator * pow(x.denominator, -1, p) % p


def multiplier(b):
    primes = (2, 3, 5)
    net = prod(Q(p) ** (-local(x, p)[0]) for x, p in zip(b, primes))
    if local(net * b[1], 3)[1] == 2:
        net = -net
    ans = tuple(x * net for x in b)
    assert all(local(x, p)[0] == 0 for x, p in zip(ans, primes))
    assert local(ans[1], 3)[1] == 1
    return ans


def normalize():
    choices = (Q(-6), Q(-3, 2), Q(1), Q(3, 5), Q(5, 2))
    models = list(product(choices, repeat=3))
    norm = {b: multiplier(b) for b in models}
    for b, t in product(models, choices):
        assert multiplier(tuple(t * x for x in b)) == norm[b]
    n = 0
    for a, b in product(models, repeat=2):
        both = multiplier(tuple(x * y for x, y in zip(a, b)))
        assert both == tuple(x * y for x, y in zip(norm[a], norm[b]))
        if both == norm[a] == norm[b]:
            assert both == (1, 1, 1)
            n += 1
    print(
        "multipliers, rescalings, products, constant cases",
        len(models),
        len(models) * len(choices),
        len(models) ** 2,
        n,
    )


def copies():
    """Centered conditional sums and duplicate sample identity (11)–(12)."""
    tests = vanish = hidden = 0
    for codes in product(range(4), repeat=5):
        # Each atom encodes eligibility for the observation test
        # and a centered sign.  A common reference gives two strata.
        values = [(1 if c % 2 else -1) * (c // 2) for c in codes]
        for cut in range(1, 5):
            strata = (values[:cut], values[cut:])
            duplicate = sum(
                Q(sum(x * y for x, y in product(a, repeat=2)), len(a)) for a in strata
            )
            expected = sum(len(a) * Q(sum(a), len(a)) ** 2 for a in strata)
            assert expected == duplicate
            assert (duplicate == 0) == all(sum(a) == 0 for a in strata)
            hidden += sum(values) == 0 and duplicate > 0
            tests += 1
            vanish += duplicate == 0
    assert hidden
    print("conditional masks, vanishing, hidden cancellations", tests, vanish, hidden)


def observations():
    """Candidates and hidden translates in a finite cyclic quotient."""
    totals = [0, 0, 0]
    for d in (3, 4, 5, 6):
        for shift in range(d):
            for ages in product(range(3), repeat=d):
                for level in (1, 2):
                    sites = {i for i, x in enumerate(ages) if x >= level}
                    events = {(z - i) % d for i in sites for z in range(2)}
                    changed = {(z - (i + shift)) % d for i in sites for z in range(2)}
                    assert len(events) == len(changed)
                    counts = [sum((i + t) % d < 2 for i in sites) for t in range(d)]
                    assert sum(counts) == 2 * len(sites)
                    assert len(events) == sum(n > 0 for n in counts)
                    totals[0] += 1
                    totals[1] += len(events)
                    totals[2] += sum(counts)
    print("site tests, meetings, sites", *totals)


def short():
    """A short vector yields J sites in an enlarged region."""
    trials = events = sharp = 0
    for d in range(2, 13):
        for width in range(1, d + 1):
            for step in range(1, d):
                for j in range(1, d // step + 2):
                    large = width + (j - 1) * step
                    if large > d:
                        continue
                    # Translates of the graph n -> (n, step*n) in
                    # (Z/d)^2, first coordinate unrestricted.
                    hits = 0
                    for t in range(d):
                        ys = [(t + step * n) % d for n in range(d)]
                        if min(ys) < width:
                            assert sum(y < large for y in ys) >= j
                            hits += 1
                    assert hits * j <= large * d
                    sharp += hits * j == large * d
                    trials += 1
                    events += hits
    print("enlargements, meetings, sharp cases", trials, events, sharp)


def cuts():
    """Conditional essential infimum and reference comparison."""
    checks = quantiles = 0
    for shared in product(range(4), repeat=3):
        for size in (1, 2, 3):
            extra = [range(size + t) for t in range(3)]
            assert all(min(vals) == 0 for vals in extra)
            assert min(a + b for a, vals in zip(shared, extra) for b in vals) == min(
                shared
            )
            checks += 1
        for delta in (Q(1, 2), Q(1, 3), Q(1, 4)):
            for mask in product(range(2), repeat=3):
                if sum(mask) <= 3 * (1 - delta):
                    continue
                upper = max(a for a, b in zip(shared, mask) if b)
                assert Q(sum(shared), 3) <= upper + 3 * delta
                quantiles += 1
    print("conditional minima, reference cuts", checks, quantiles)


if __name__ == "__main__":
    normalize()
    copies()
    observations()
    short()
    cuts()
