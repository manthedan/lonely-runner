"""Finite incidence, walk and score checks. All probabilities are rational."""

from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import gcd, lcm, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def valuation(x, p):
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    return a


def valuation_cells(modulus, primes, extra):
    """Extra digits allow exact divisions before a further residue test."""
    laws = []
    for p in primes:
        k = valuation(modulus, p) + extra
        laws.append(
            [(p**a, Q(p - 1, p ** (a + 1))) for a in range(k)] + [(p**k, Q(1, p**k))]
        )
    cells = [
        (prod(n for n, _ in cell), prod(w for _, w in cell)) for cell in product(*laws)
    ]
    assert sum(w for _, w in cells) == 1
    return cells


def audit(labels, primes):
    modulus = lcm(*(c for c, _ in labels))
    bmod = lcm(*(b for _, b in labels))
    states = tuple(range(len(labels)))
    prior = [Q(1, c * b) for c, b in labels]
    norm = sum(prior)
    prior = [a / norm for a in prior]
    counts = [0] * 7

    @cache
    def posterior(d):
        terms = [Q(1, b) if d % c == 0 else Q(0) for c, b in labels]
        total = sum(terms)
        return total, tuple(w / total if total else Q(0) for w in terms)

    def mass(n):
        return posterior(gcd(modulus, n))[0]

    def good(n):
        return Q(1, 64) <= mass(n) <= 2

    flow = [[Q(0) for _ in states] for _ in states]
    raw = 0
    for x in range(modulus):
        s, pi = posterior(gcd(x, modulus))
        raw += s
        wins = [0] * len(labels)
        for k in range(bmod):
            for i, (c, b) in enumerate(labels):
                if x % c == k % b == 0:
                    wins[i] += 1
                    break
        g = Q(sum(wins), bmod)
        assert g <= min(s, 1)
        for i in states:
            if g:
                assert Q(wins[i], sum(wins)) <= s / g * pi[i]
            for j in states:
                flow[i][j] += pi[i] * pi[j] * s / modulus / norm
        counts[0] += 1
    assert raw / modulus == norm

    cells = valuation_cells(modulus, primes, 0)
    for i, (c, _) in enumerate(labels):
        trans = [Q(0)] * len(labels)
        for n, weight in cells:
            _, pi = posterior(gcd(c * n, modulus))
            for j in states:
                trans[j] += weight * pi[j]
        assert sum(trans) == 1
        for j in states:
            assert prior[i] * trans[j] == flow[i][j] == flow[j][i]
            counts[1] += 1
        for p in primes:
            born = sum(
                trans[j] for j in states if valuation(labels[j][0], p) > valuation(c, p)
            )
            assert born <= Q(1, p)
            counts[2] += 1

    @cache
    def allocation(i, n):
        x = labels[i][0] * n
        s = mass(x)
        # Use 1-r as the score here. Both substitutions are score-independent.
        weights = [1 - mass(x // p) / s if n % p == 0 else Q(0) for p in primes]
        total = sum(weights)
        if not good(x) or total == 0:
            return (Q(0),) * len(primes)
        return tuple(w / total for w in weights)

    positive_mixed = 0
    indices = tuple(range(len(primes)))
    pairs = tuple(permutations(indices, 2))
    cells = valuation_cells(modulus, primes, 2)
    for i, (c, _) in enumerate(labels):
        direct = [Q(0)] * len(primes)
        changed = direct.copy()
        before = {pq: Q(0) for pq in pairs}
        after = before.copy()
        for n, weight in cells:
            z = c * n
            a = allocation(i, n)
            inc = [allocation(i, n * p)[j] for j, p in enumerate(primes)]
            for j, p in enumerate(primes):
                direct[j] += weight * a[j]
                changed[j] += weight * inc[j] / p
                counts[3] += 1
            _, pi = posterior(gcd(modulus, z))
            for j, k in pairs:
                p, q = primes[j], primes[k]
                before[j, k] += weight * inc[j] * inc[k] / (p * q)
                if n % (p * q) == 0:
                    after[j, k] += (
                        weight * allocation(i, n // p)[k] * allocation(i, n // q)[j]
                    )
                    both = sum(
                        pi[label]
                        for label, (d, _) in enumerate(labels)
                        if z % (d * p * q) == 0
                    )
                    assert both == mass(z // (p * q)) / mass(z)
                    counts[4] += 1
        assert direct == changed and before == after
        positive_mixed += int(sum(before.values()) > 0)
        counts[5] += len(before)

    assert positive_mixed > 0
    # For a fixed z, test the regular-neighbor count and charge exceptions
    # to the probability of seeing both endpoints. Use exact binary thresholds.
    for z, _ in cells:
        s, pi = posterior(gcd(z, modulus))
        if not s:
            continue
        sets = [
            {p for p in primes if z % (d * p) == 0 and good(z // p)} for d, _ in labels
        ]

        def prob(*ps, pi=pi, sets=sets):
            return sum(w for w, t in zip(pi, sets, strict=True) if set(ps) <= t)

        u = {p: prob(p) for p in primes if prob(p)}
        for p, mass_p in u.items():
            assert mass_p == mass(z // p) / s
            avg = (
                sum(w * len(t) for w, t in zip(pi, sets, strict=True) if p in t)
                / mass_p
            )
            for h in range(1, 8):
                close = [r for r in u if prob(p, r) * 2**h > mass_p]
                assert len(close) <= avg * 2**h
            for q, r in permutations(set(u) - {p}, 2):
                if not prob(p, q):
                    continue
                for h in range(1, 5):
                    if prob(p, q) * 2 ** (4 * h) <= mass_p:
                        assert prob(p, q, r) <= mass_p / 2 ** (4 * h)
                        counts[6] += 1
    return counts


if __name__ == "__main__":
    data = [
        ([(1, 143), (2, 143), (3, 143), (5, 143), (6, 1), (10, 1), (15, 1)], (2, 3, 5)),
        (
            [(1, 187), (2, 11), (3, 11), (5, 11), (7, 11), (10, 11), (6, 187)],
            (2, 3, 5, 7),
        ),
        ([(1, 143), (2, 11), (3, 1), (4, 11), (6, 13), (9, 13), (5, 11)], (2, 3, 5)),
        ([(1, 13), (3, 1), (5, 2), (7, 1), (15, 1), (21, 1), (35, 2)], (3, 5, 7)),
    ]
    sums = [sum(v) for v in zip(*(audit(*row) for row in data), strict=True)]
    assert all(sums)
    for name, total in zip(
        (
            "Residue elections",
            "Reversible transitions",
            "Prime addition bounds",
            "First changes of variables",
            "Conditional two-prime probabilities",
            "Second moment identities",
            "Triple charges",
        ),
        sums,
        strict=True,
    ):
        print(name, total)
