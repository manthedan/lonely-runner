"""Finite checks for the independent sums and prefix estimates."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod


def digits(point, equations):
    return tuple((a * point[0] + b * point[1]) % p for p, a, b in equations)


def quotient_checks():
    fibers = 0
    tested = 0
    corrections = 0
    coords = tuple(product(range(30), repeat=2))
    for a, b in product(range(3), range(5)):
        equations = [(3, 1, a), (5, b, 1)]
        cells = Counter((digits(x, equations), tuple(t % 2 for t in x)) for x in coords)
        assert len(cells) == 15 * 4 and set(cells.values()) == {15}
        fibers += len(cells)
        for x in coords:
            dx = digits(x, equations)
            ker = not any(dx)
            assert (ker and all(t % 2 == 0 for t in x)) == (
                all(t % 2 == 0 for t in x)
                and not any(digits(tuple(t // 2 for t in x), equations))
            )
            tested += 1
            for carry in product(range(3), repeat=2):
                dc = digits(carry, equations)
                df = digits(tuple(x[i] - carry[i] for i in (0, 1)), equations)
                assert tuple((f + c) % p for f, c, p in zip(df, dc, (3, 5))) == dx
                corrections += 1
    print("Cells, kernel checks, real carry corrections", fibers, tested, corrections)


def likelihood_checks():
    count = 0
    strict = 0
    words = 0
    alphabet = list(product(range(2), repeat=3))
    for mask in range(1, 256):
        support = [x for i, x in enumerate(alphabet) if mask >> i & 1]
        # Two or three copies on varying prime fields.
        for n in (2, 3):
            fine = Counter()
            coarse = Counter()
            joint = []
            for xs in product(support, repeat=n):
                terms = tuple(zip(*xs))
                sums = tuple(sum(e) % p for e, p in zip(terms, (2, 3, 5)))
                joint.append((terms, sums))
                for i in range(4):
                    fine[(terms[:i],)] += 1
                    coarse[sums[:i]] += 1
                for i in range(3):
                    fine[(terms[:i], sums[i])] += 1
            total = Fraction()
            for terms, sums in joint:
                p = prod(
                    Fraction(coarse[sums[: i + 1]], coarse[sums[:i]]) for i in range(3)
                )
                q = prod(
                    Fraction(fine[(terms[:i], sums[i])], fine[(terms[:i],)])
                    for i in range(3)
                )
                assert p == Fraction(coarse[sums], len(joint)) and q > 0
                total += p / q
                words += 1
            assert total <= len(joint)
            count += 1
            strict += total < len(joint)
    assert 0 < strict < count
    print("Likelihood tests, strict gains, words", count, strict, words)


def convolve(a, b):
    p = len(a)
    assert p == len(b)
    return tuple(sum(a[i] * b[(k - i) % p] for i in range(p)) for k in range(p))


def concentration_checks():
    cases = 0
    sharp = 0
    for p in (2, 3, 5, 7):
        for m in (1, 2, 3, 4):
            k = 2 * m
            for d in (2, 3, 4):
                # Atom threshold 1-1/d. The Fourier average after Jensen
                # is the origin probability of a lazy walk after m steps.
                step = Counter({0: 2 * d - 2})
                step[1] += 1
                step[-1 % p] += 1
                kernel = tuple(step[i] for i in range(p))
                walk = (1,) + (0,) * (p - 1)
                for _ in range(m):
                    walk = convolve(walk, kernel)
                bound = Fraction(walk[0], (2 * d) ** m)
                for a, b in product(range(1, p), repeat=2):
                    counts = (1,) + (0,) * (p - 1)
                    for i in range(k):
                        direction = (a, b)[i % 2]
                        law = tuple(
                            (d - 1) * (j == 0) + (j == direction) for j in range(p)
                        )
                        counts = convolve(counts, law)
                    mass = Fraction(max(counts), d**k)
                    assert mass <= bound
                    cases += 1
                    sharp += mass == bound
    assert 0 < sharp < cases
    print("Convolution bounds, equalities", cases, sharp)


def disclosure_checks():
    rows = 0
    outcomes = 0
    for length in range(1, 8):
        for disclosed in range(length):
            counts = Counter()
            for order in permutations(range(length)):
                block = set(order[: disclosed + 1])
                for index in range(disclosed + 1):
                    p = order[index]
                    seen = frozenset(block - {p})
                    assert seen.issuperset(order[:index])
                    counts[p, seen] += 1
                    rows += 1
            assert len(set(counts.values())) == 1
            for p in range(length):
                for subset in combinations(sorted(set(range(length)) - {p}), disclosed):
                    assert counts[p, frozenset(subset)] > 0
                    outcomes += 1
    print("Permutation and target samples, disclosure outcomes", rows, outcomes)


if __name__ == "__main__":
    quotient_checks()
    likelihood_checks()
    concentration_checks()
    disclosure_checks()
