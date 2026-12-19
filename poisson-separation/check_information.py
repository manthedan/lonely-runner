"""Finite Shannon and relative entropy checks using integer products."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def entropy(symbols):
    """exp(sample_size * H), as a rational number."""
    counts = Counter(symbols)
    n = sum(counts.values())
    return Fraction(n**n, prod(c**c for c in counts.values()))


def mutual(left, right):
    return entropy(left) * entropy(right) / entropy(zip(left, right))


def words(m, length, rule):
    domain = list(product((0, 1), repeat=length))
    rows = []
    for red, green, rotation in product(domain, domain, range(m)):
        letters = []
        for i in range(m):
            j = (i + rotation) % m
            letters.append(
                tuple(
                    ((rule >> (2 * red[t] + green[t])) & 1)
                    ^ (red[(t + 1) % length] if j == 0 else 0)
                    ^ (green[(t - 1) % length] if j == 1 else 0)
                    for t in range(length)
                )
            )
        rows.append((red, green, tuple(letters)))
    reds, greens, vectors = zip(*rows)
    joint = list(zip(reds, greens))
    children = list(zip(*vectors))
    infos = [mutual(joint, child) for child in children]
    assert len(set(infos)) == 1
    # The finite-word inequalities preceding (5).
    a = [red[0] for red in reds]
    b = [(child[0], green[0]) for child, green in zip(children[0], greens)]
    first = mutual(a, b) ** length
    second = mutual(reds, list(zip(children[0], greens)))
    assert first <= second <= infos[0]
    bound = (
        entropy(joint) * prod(entropy(child) for child in children) / entropy(vectors)
    )
    assert prod(infos) <= bound
    return first < second, second < infos[0], prod(infos) < bound


def bit_rows():
    primes = (2, 3, 5, 7)
    n = prod(primes)
    flags = [tuple(i % q == 0 for q in primes) for i in range(n)]
    reference = {
        mask: prod(Fraction(1 if bit else q - 1, q) for bit, q in zip(mask, primes))
        for mask in product((False, True), repeat=len(primes))
    }
    assert all(Counter(flags)[mask] == n * weight for mask, weight in reference.items())
    cases = strict = 0
    for cells in (2, 4, 7, 9):
        for k in range(cells):
            counts = Counter(flags[k::cells])
            size = sum(counts.values())
            divergence = Fraction(1)
            for mask, count in counts.items():
                density = Fraction(count, size) / reference[mask]
                assert density <= Fraction(n, size)
                divergence *= density**count
            for test in reference:
                score = {
                    mask: sum(x and y for x, y in zip(mask, test)) for mask in reference
                }
                scaled_mean = sum(score[mask] * count for mask, count in counts.items())
                for base in (2, 3, 11):
                    moment = prod(
                        1 + Fraction(base - 1, q)
                        for q, active in zip(primes, test)
                        if active
                    )
                    assert moment == sum(
                        weight * base ** score[mask]
                        for mask, weight in reference.items()
                    )
                    lower = base**scaled_mean / Fraction(moment) ** size
                    assert divergence >= lower
                    strict += divergence > lower
                    cases += 1
    print("divisibility tests, strict", cases, strict)


for length in (2, 3):
    trials = [words(m, length, rule) for m in (2, 3, 4, 5) for rule in range(16)]
    print(
        "word length, tests, strict", length, len(trials), tuple(map(sum, zip(*trials)))
    )
bit_rows()
