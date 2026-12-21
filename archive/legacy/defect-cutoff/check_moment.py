"""Exact Boolean Fourier identities and two-step recurrence checks."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("run this script without -O")


def transform(values):
    """Unnormalized Walsh transform. The square is n times the identity."""
    out = list(values)
    step = 1
    while step < len(out):
        for i in range(0, len(out), 2 * step):
            for j in range(i, i + step):
                a, b = out[j], out[j + step]
                out[j], out[j + step] = a + b, a - b
        step *= 2
    return out


def coordinates():
    # A term is a pair (mask, word), requiring x & mask == word.
    k = 4
    size = 2**k
    restrictions = []
    for choices in product((-1, 0, 1), repeat=k):
        mask = sum(1 << i for i, b in enumerate(choices) if b != -1)
        word = sum(1 << i for i, b in enumerate(choices) if b == 1)
        restrictions.append((mask, word))
    n = entries = moments = 0
    # One width-one term and two other terms, both of width two.
    others = [(a, b) for a, b in restrictions if a.bit_count() == 2]
    for y, z in combinations(others, 2):
        terms = [(1, 0), y, z]
        f = [int(all(x & mask != word for mask, word in terms)) for x in range(size)]
        coeffs = transform(f)
        assert transform(coeffs) == [size * a for a in f]
        n += 1
        for deg in range(k + 1):
            truncation = transform(
                c if i.bit_count() <= deg else 0 for i, c in enumerate(coeffs)
            )
            m2 = sum(a**2 for a in truncation)
            assert size * sum(a**4 for a in truncation) <= 9**deg * m2**2
            assert m2 <= size**2 * sum(f)
            # A square doubles degree at most.
            for i, c in enumerate(transform(a * a for a in truncation)):
                assert i.bit_count() <= 2 * deg or c == 0
            moments += 1

        for den in (2, 64):
            observed = [0] * (k + 1)
            weight = 0
            for s, t in restrictions:
                price = 2 ** (k - s.bit_count()) * (den - 1) ** s.bit_count()
                restricted = transform(f[x & ~s | t] for x in range(size))
                for j, c in enumerate(restricted):
                    observed[j.bit_count()] += price * c * c
                for a, b in terms:
                    if (b ^ t) & a & s == 0:
                        weight += price * 2 ** ((a & ~s).bit_count())
                entries += 1

            expected = [0] * (k + 1)
            for i, c in enumerate(coeffs):
                d = i.bit_count()
                for h in range(d + 1):
                    expected[h] += (
                        2**k
                        * c
                        * c
                        * comb(d, h)
                        * (den - 1) ** (d - h)
                        * den ** (k - d)
                    )
            assert observed == expected
            assert weight == sum(
                (2 * den) ** (k - a.bit_count()) * (den + 3) ** a.bit_count()
                for a, _ in terms
            )
    print(
        "binary functions", n, "restrictions", entries, "squared truncations", moments
    )


def recurrence():
    count = prefixes = leaves = 0
    k = F(2)
    err = F(1, 100)
    price = F(1, 19)
    for jump in range(2, 6):
        for n in range(1, 13):
            mass = {i: F(i + 1, (n + 1) ** 2) for i in range(1, n + 1)}
            assert sum(mass.values()) <= 1
            seq = {i: F(1) for i in range(1 - jump, 1)}
            for j in range(1, n + 1):
                seq[j] = k * (err + mass[j] * seq[j - 1] + price * seq[j - jump])
            expansion = F()
            todo = [(n, 0, 0, F(1))]
            while todo:
                j, a, b, w = todo.pop()
                assert j == n - a - jump * b
                assert w * a**a <= k ** (a + b) * price**b
                if j <= 0:
                    assert 2 * a >= n or 2 * b * jump >= n
                    expansion += w
                    leaves += 1
                else:
                    expansion += w * k * err
                    todo.append((j - 1, a + 1, b, w * k * mass[j]))
                    todo.append((j - jump, a, b + 1, w * k * price))
                    prefixes += 1
            assert expansion == seq[n]
            count += 1
    print("recurrences", count, "prefixes", prefixes, "terminal paths", leaves)


if __name__ == "__main__":
    coordinates()
    recurrence()
