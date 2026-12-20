"""Finite checks for the conditional phase law at pairs."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd


def gram():
    """Count inner products and test the diagonal contribution."""
    kernels = variances = 0
    for modulus in (3, 5, 7, 11):
        for side in range(1, modulus):
            group = range(modulus)
            tiles = [{(z + i) % modulus for i in range(side)} for z in group]
            gram = [[len(tiles[i] & tiles[j]) for j in group] for i in group]
            for i, j in product(group, repeat=2):
                assert gram[i][j] == max(0, side - abs(i - j)) + max(
                    0, side - modulus + abs(i - j)
                )
                kernels += 1
            # At each of two times keep two independent locations or none.
            # At each time E n=E[n(n-1)]=1 and locations are uniform.
            counts = Counter()
            for a, b in product(range(2), repeat=2):
                for ys in product(group, repeat=2 * (a + b)):
                    key = tuple(sum(z in tiles[y] for y in ys) for z in group)
                    counts[key] += modulus ** (4 - len(ys))
            mass = sum(counts.values())
            assert mass == 4 * modulus**4
            first = [sum(key[j] * w for key, w in counts.items()) for j in group]
            second = sum(w * sum(v * v for v in key) for key, w in counts.items())
            assert all(v * modulus == 2 * mass * side for v in first)
            assert second * mass - sum(v * v for v in first) == 2 * side * mass**2
            variances += 1
    return kernels, variances


def random_sets():
    """Cost of testing the wrong coset on a random set omitting one place."""
    total = sharp = 0
    for n in range(2, 8):
        choices = range(1 << n)
        for bad in choices:
            for special in range(n):
                excluded = 1 << special
                if not bad & ~excluded:
                    continue
                witnesses = sum(not (a & excluded) and bool(a & bad) for a in choices)
                assert 4 * witnesses >= 1 << n
                sharp += 4 * witnesses == 1 << n
                total += 1
    return total, sharp


def prime_change():
    """Track mixed-radix changes with the first residue and the pair tilt."""
    trials = outcomes = 0
    primes = (2, 3, 5, 7, 11)
    for p, q in product(primes, repeat=2):
        if p == q:
            continue
        for d in (1, 2, 3, 4, 6, 9, 12):
            images = Counter()
            for j, a, b in product(range(p * d), range(0, p * d, p), range(q)):
                jj, both = q * (j // p) + b, q * (a // p)
                assert jj % q == b and (jj + both) % q == b
                assert (q * ((j + a) // p) + b) % (q * d) == (jj + both) % (q * d)
                images[(jj, both)] += 1
                trials += 1
            assert len(images) == q * d * d
            for multiplicity in images.values():
                assert multiplicity == p
                # Source finite measure after p tilt and uniform b.
                weight = Fraction(p * multiplicity, (p * d) ** 2 * q)
                assert weight == Fraction(q, (q * d) ** 2)
                # The displacement intervals change lengths by q/p.
                assert weight * Fraction(p, q) == Fraction(p, (q * d) ** 2)
                outcomes += 1
    return trials, outcomes


def separations():
    """Dual intersection for two distinct omitted places and a sharp failure."""
    tests = failures = 0
    for ell, k in combinations((2, 3, 5, 7, 11), 2):
        # At each prime use every kernel of a nonzero row, modulo units.
        modulus = ell * k
        for v, w in product(
            [*((i, 1) for i in range(ell)), (1, 0)],
            [*((i, 1) for i in range(k)), (1, 0)],
        ):
            dual_l = {
                (k * j * v[0] % modulus, k * j * v[1] % modulus) for j in range(ell)
            }
            dual_k = {
                (ell * j * w[0] % modulus, ell * j * w[1] % modulus) for j in range(k)
            }
            assert dual_l & dual_k == {(0, 0)}
            tests += len(dual_l) * len(dual_k)
            for x, y in dual_l - {(0, 0)}:
                assert (x * v[1] - y * v[0]) % modulus == 0
                assert x % k == y % k == 0
                assert (x % ell, y % ell) != (0, 0)
                failures += 1
    return tests, failures


def frequencies():
    """Character annihilation on n! times the integral modules."""
    trivial = nontrivial = 0
    for sizes in ((4, 9), (8, 25), (9, 49), (16, 27)):
        for n in range(1, 7):
            d = factorial(n)
            for m in sizes:
                subgroup = {j * d % m for j in range(m)}
                for row in range(m):
                    residues = Counter(row * j % m for j in subgroup)
                    assert len(set(residues.values())) == 1
                    denom = m // gcd(row, m)
                    if d % denom:
                        assert len(residues) > 1
                        nontrivial += 1
                    else:
                        assert set(residues) == {0}
                        trivial += 1
    return trivial, nontrivial


def simultaneous():
    """Posterior and conditional independence on separate finite places."""
    comparisons = 0
    moduli = (2, 3, 5, 7)
    for subset in range(1 << len(moduli)):
        for prime in moduli:
            i = moduli.index(prime)
            # Conditional label for the row x+y at the specified place.
            sample = [(x, y) for x, y in product(range(prime), repeat=2)]
            for residue in range(prime):
                visible = bool(subset & (1 << i))
                conditional = Counter(
                    (x, y) if visible else ()
                    for x, y in sample
                    if (x + y) % prime == residue
                )
                unconditional = Counter((x, y) if visible else () for x, y in sample)
                for value, count in conditional.items():
                    ratio = Fraction(count * len(sample), unconditional[value] * prime)
                    assert ratio == (prime if visible else 1)
                    comparisons += 1
    return comparisons


if __name__ == "__main__":
    print("tile overlaps and variances", *gram())
    print("tested and sharp subset bounds", *random_sets())
    print("transport inputs and outputs", *prime_change())
    print("dual pairs and same-place obstructions", *separations())
    print("annihilating and nonannihilating", *frequencies())
    print("posterior ratios", simultaneous())
