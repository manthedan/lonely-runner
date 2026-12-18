"""Independent elimination of all odd orders >=7 by integer determinants."""

from collections import Counter
from functools import reduce
from itertools import combinations, product
from math import gcd
from operator import xor

planes = [P for P in combinations(range(8), 4) if reduce(xor, P) == 0]
assert len(planes) == 14


def oddpart(v):
    while v and not v % 2:
        v //= 2
    return v


def simplify(e):
    """Delete powers of two. The modulus is odd."""
    a, b = e
    if a < 0 or a == 0 and b < 0:
        return simplify((-a, -b))
    while (a or b) and (a % 2 == 0 and b % 2 == 0):
        a //= 2
        b //= 2
    return (a, b)


forbidden = {(1, 0), (0, 1), (1, -1), (1, 1), (1, -2), (2, -1)}


def options(counts):
    """Coordinates represent a-c,b-c. One identity per input and desired output."""
    vals = set()
    for s, t in product(range(3), repeat=2):
        if not counts[s]:
            continue
        r = simplify(
            tuple(counts[i] - 2 * (int(i == s) + int(i == t)) for i in range(2))
        )
        if r == (0, 0):
            return None
        if r not in forbidden:
            vals.add(r)
    return tuple(sorted(vals))


def patterns():
    result = Counter()
    for coloring in product(range(3), repeat=8):
        if len(set(coloring)) < 3:
            continue
        rows = set()
        for P in planes:
            n = tuple(sum(coloring[i] == c for i in P) for c in range(3))
            if max(n) == 4:
                break
            opts = options(n)
            if opts is not None:
                rows.add(opts)
        else:
            result[tuple(sorted(rows))] += 1
    return result


def test():
    patterns_count = patterns()
    count = Counter()
    for rows in patterns_count:
        # A common multiset of colors has the same options on all its planes.
        # Having one true relation for each distinct option-set is necessary.
        for selected in product(*rows):
            determinant_gcd = 0
            for (a, b), (c, d) in combinations(selected, 2):
                determinant_gcd = gcd(determinant_gcd, a * d - b * c)
            # The two differences d1,d2 generate Z/q; each determinant times both
            # differences vanishes, so q divides this integer.
            divisor = oddpart(determinant_gcd)
            count[divisor] += 1
            assert 0 < divisor < 7, (rows, selected, divisor)
    print(
        "Surjective colorings without a monochromatic plane",
        sum(patterns_count.values()),
    )
    print("Distinct systems and selections", len(patterns_count), sum(count.values()))
    print("Odd parts of gcds of determinants", dict(sorted(count.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    test()
