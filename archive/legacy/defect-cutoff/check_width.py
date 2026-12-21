"""Exact checks for the prime-coordinate degree argument."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("run this script without -O")


def degrees(alphabet):
    # Gram matrices on the point masses, scaled by the square of the
    # size of the product space. The nonconstant kernel in coordinate i
    # is q_i times the identity matrix minus the all-ones matrix.
    k = len(alphabet)
    points = list(product(*(range(v) for v in alphabet)))
    bits = list(product(range(2), repeat=k))
    pairs = list(product(points, repeat=2))
    sums = {j: Counter() for j in bits}
    for x, y in pairs:
        table = [tuple((x, y)[c][i] for i, c in enumerate(b)) for b in bits]
        for j in bits:
            walsh = Counter()
            for b, value in zip(bits, table):
                walsh[value] += (-1) ** sum(a * c for a, c in zip(j, b))
            for i, u in walsh.items():
                for h, v in walsh.items():
                    sums[j][i, h] += u * v

    for x, y in pairs:
        diag = tuple(q * (a == b) for q, a, b in zip(alphabet, x, y))
        mass = {m: prod(d - 1 for d, active in zip(diag, m) if active) for m in bits}
        for j in bits:
            expected = sum(
                z * 2 ** (2 * k - sum(m))
                for m, z in mass.items()
                if all(a <= b for a, b in zip(j, m))
            )
            assert sums[j][x, y] == expected

        for r in [F(1, 3), F(2, 5), F(3, 4)]:
            lhs = sum(
                r ** sum(m)
                * (1 - r) ** (k - sum(m))
                * prod(d for d, active in zip(diag, m) if not active)
                for m in bits
            )
            rhs = sum((1 - r) ** sum(m) * v for m, v in mass.items())
            assert lhs == rhs
    print(
        "alphabet",
        *alphabet,
        "pairing entries",
        len(bits) * len(pairs),
        "projection entries",
        3 * len(pairs),
    )


def true_term(term, restrictions):
    return all(restrictions[i] == v for i, v in term)


def paths(terms, restrictions):
    if any(true_term(t, restrictions) for t in terms):
        return
    for t in terms:
        if not all(restrictions[i] in (-1, v) for i, v in t):
            continue
        indices = [j for j, (i, _) in enumerate(t) if restrictions[i] == -1]
        assert indices
        for answers in product(range(2), repeat=len(indices)):
            group = [(j, t[j], answer) for j, answer in zip(indices, answers)]
            child = list(restrictions)
            for _, (i, _), answer in group:
                child[i] = answer
            yield [group]
            for tail in paths(terms, child):
                yield [group] + tail
        break


def recover(terms, encoded, record):
    current = list(encoded)
    free = []
    for group in record:
        t = next(t for t in terms if true_term(t, current))
        for j, answer in group:
            i, _ = t[j]
            current[i] = answer
            free.append(i)
    for i in free:
        current[i] = -1
    return tuple(current)


def switching():
    letters = [
        tuple(zip(indices, signs))
        for length in (1, 2)
        for indices in combinations(range(3), length)
        for signs in product(range(2), repeat=length)
    ]
    n = p = 0
    for terms in combinations(letters, 3):
        for restrictions in product((-1, 0, 1), repeat=3):
            n += 1
            for path in paths(terms, restrictions):
                encoded = list(restrictions)
                record = []
                for group in path:
                    record.append([(j, answer) for j, _, answer in group])
                    for _, (i, v), _ in group:
                        assert encoded[i] == -1
                        encoded[i] = v
                assert recover(terms, encoded, record) == restrictions
                p += 1
    print("term restrictions", n, "prefix decodings", p)


def margins():
    for ell in range(1, 101):
        q = F(1, 64 * ell)
        assert 8 * ell * q / (1 - q) < F(1, 7)
    b = F(99, 100)
    beta = b - F(1, 100) + b / 5
    assert beta > F(7, 6)
    print("width checks", 100, "exponent", beta, "margin", beta - F(7, 6))


if __name__ == "__main__":
    degrees((2, 3, 5))
    degrees((2, 2, 2, 3))
    switching()
    margins()
